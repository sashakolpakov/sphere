"""Native regression for exposing and promoting a cap subtree.

Every shielding chord has a private middle vertex. Each central patch
and each peripheral polygon has its own fan. Old tile backings and the
entire passive core are retained. Each old shared seam has three edges.
Only its middle one-edge window belongs to the central patches.

For r touched tiles, t marked windows counting tree windows twice, and
L their total lengths, the exact net tetrahedron increase is
    8*t + 2*L - 2*(r-1).

No additional future-window guard subdivisions are included in that
formula. This checks one actual promotion, not an amortized routing bound.

Run with Regina on the import path:
    python3 -B worklogs/verify_cap_subtree_promotion.py
"""

import argparse
import json
from collections import defaultdict

from verify_buffered_cap_tile import (
    boundary_faces,
    check_daughter,
    cycle_edges,
    fan_ball,
    native,
    physical_edge,
)
from verify_complementary_cap_sphere import assert_disk, fan


def polygon(index, lengths, gaps):
    assert lengths and len(lengths) == len(gaps)
    assert all(length >= 1 for length in lengths)
    assert all(gap >= 2 for gap in gaps)
    size = sum(lengths) + sum(gaps)
    rim = [f"v{index}.{j}" for j in range(size)]
    windows, at = [], 0
    for length, gap in zip(lengths, gaps):
        windows.append(rim[at : at + length + 1])
        at += length + gap
    assert at == size
    return rim, windows


def central_and_shields(rim, windows, index):
    """Same-backing replacement with a private midpoint in every chord."""
    starts = [rim.index(window[0]) for window in windows]
    assert starts == sorted(starts)
    central, peripherals = [], []
    for j, window in enumerate(windows):
        assert all(
            rim[(rim.index(window[0]) + k) % len(rim)] == value
            for k, value in enumerate(window)
        )
        following = windows[(j + 1) % len(windows)][0]
        middle = f"M{index}.{j}"
        central.extend(window)
        central.append(middle)
        gap = [window[-1]]
        at = rim.index(window[-1])
        while gap[-1] != following:
            at = (at + 1) % len(rim)
            gap.append(rim[at])
        assert len(gap) >= 3
        peripherals.append((f"P{index}.{j}", gap + [middle]))
    assert len(central) == len(set(central))
    triangles = fan(central, f"C{index}")
    for tip, cycle in peripherals:
        triangles.extend(fan(cycle, tip))
    assert_disk(triangles)
    assert len(triangles) == len(rim) + 4 * len(windows)
    return central, peripherals, triangles


def passive_record(cells, passive_count):
    """Record every native face map in or out of the unchanged core."""
    tri, _ = native(cells)
    record = []
    for i in range(passive_count):
        row = cells[i]
        for f in range(4):
            other = tri.tetrahedron(i).adjacentTetrahedron(f)
            if other is None:
                record.append((i, f, "boundary"))
                continue
            perm = tuple(tri.tetrahedron(i).adjacentGluing(f)[k] for k in range(4))
            for k in range(4):
                if k != f:
                    assert cells[other.index()][perm[k]] == row[k]
            if other.index() < passive_count:
                record.append((i, f, "core", other.index(), perm))
            else:
                # The exact lower triangle and its affine map are retained.
                assert f == 0
                record.append(
                    (
                        i,
                        f,
                        "tile",
                        tuple(sorted(row[k] for k in range(4) if k != f)),
                        perm,
                    )
                )
    return record


def oriented_boundary(triangles):
    """Use the supplied coherent triangle orientation, not sorted edges."""
    uses = defaultdict(list)
    for a, b, c in triangles:
        for edge in ((a, b), (b, c), (c, a)):
            uses[frozenset(edge)].append(edge)
    successor = {}
    for occurrences in uses.values():
        assert len(occurrences) in (1, 2)
        if len(occurrences) == 2:
            assert occurrences[0] == occurrences[1][::-1]
        else:
            a, b = occurrences[0]
            assert a not in successor
            successor[a] = b
    assert successor and set(successor) == set(successor.values())
    start = min(successor)
    cycle, at = [], start
    while at not in cycle:
        cycle.append(at)
        at = successor[at]
    assert at == start and len(cycle) == len(successor)
    return cycle


def native_boundary_sign(tri, cells, triangles):
    """Check the oriented disks against actual native tetrahedron gluings."""
    signs, queue = {0: 1}, [0]
    while queue:
        i = queue.pop()
        for f in range(4):
            other = tri.tetrahedron(i).adjacentTetrahedron(f)
            if other is None:
                continue
            j = other.index()
            sign = -signs[i] * tri.tetrahedron(i).adjacentGluing(f).sign()
            if j in signs:
                assert signs[j] == sign
            else:
                signs[j] = sign
                queue.append(j)
    assert len(signs) == len(cells)
    boundary = {}
    for i, row in enumerate(cells):
        for f in range(4):
            if tri.tetrahedron(i).adjacentTetrahedron(f) is None:
                order = tuple(row[k] for k in range(4) if k != f)
                boundary[frozenset(order)] = (order, signs[i] * (-1) ** f)
    disk_signs = set()
    for triangle in triangles:
        order, sign = boundary[frozenset(triangle)]
        permutation = [order.index(v) for v in triangle]
        parity = (-1) ** sum(
            permutation[i] > permutation[j] for i in range(3) for j in range(i + 1, 3)
        )
        disk_signs.add(sign * parity)
    assert len(disk_signs) == 1
    return disk_signs.pop()


def cyclic_signature(word):
    assert word
    return min(tuple(word[j:] + word[:j]) for j in range(len(word)))


def oriented_dihedral_signature(word):
    # A common reversal reverses the edge list AND every edge orientation.
    reverse = [(*item[:-1], -item[-1]) for item in reversed(word)]
    return min(cyclic_signature(word), cyclic_signature(reverse))


def check_fixture(name, edges, external_lengths, gap_sizes):
    r = len(external_lengths)
    assert r >= 1 and len(edges) == r - 1 and len(gap_sizes) == r
    adjacency = defaultdict(list)
    for number, (a, b) in enumerate(edges):
        adjacency[a].append((number, b))
        adjacency[b].append((number, a))
    seen, queue = {0}, [0]
    while queue:
        for _, other in adjacency[queue.pop()]:
            if other not in seen:
                seen.add(other)
                queue.append(other)
    assert len(seen) == r

    rims, windows, tree_window, external_window = [], [], {}, []
    for i in range(r):
        local_edges = sorted(adjacency[i])
        lengths = [1] * len(local_edges) + list(external_lengths[i])
        assert lengths
        gaps = gap_sizes[i]
        assert len(gaps) == len(lengths)
        rim, local_windows = polygon(i, lengths, gaps)
        rims.append(rim)
        windows.append(local_windows)
        for j, (number, _) in enumerate(local_edges):
            tree_window[number, i] = j
        external_window.extend((i, j) for j in range(len(local_edges), len(lengths)))

    # Glue a guard edge before and after the selected middle window too.
    # The window endpoints are then interior points of the original cap.
    parent = {v: v for rim in rims for v in rim}

    def root(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    def join(a, b):
        a, b = root(a), root(b)
        if a != b:
            parent[b] = a

    for number, (a, b) in enumerate(edges):
        one = windows[a][tree_window[number, a]]
        two = windows[b][tree_window[number, b]]
        assert len(one) == len(two) == 2
        at_a, at_b = rims[a].index(one[0]), rims[b].index(two[0])
        seam_a = [rims[a][(at_a + j) % len(rims[a])] for j in (-1, 0, 1, 2)]
        seam_b = [rims[b][(at_b + j) % len(rims[b])] for j in (-1, 0, 1, 2)]
        for x, y in zip(seam_a, reversed(seam_b)):
            join(x, y)
    rims = [[root(v) for v in rim] for rim in rims]
    windows = [[[root(v) for v in window] for window in local] for local in windows]
    assert all(len(rim) == len(set(rim)) for rim in rims)

    t = sum(map(len, windows))
    total_length = sum(len(window) - 1 for local in windows for window in local)
    total_perimeter = sum(map(len, rims))
    old_top = [triangle for i, rim in enumerate(rims) for triangle in fan(rim, f"H{i}")]
    assert_disk(old_top)
    outer = oriented_boundary(old_top)
    assert len(outer) == total_perimeter - 6 * (r - 1)
    for number, (a, _) in enumerate(edges):
        assert set(windows[a][tree_window[number, a]]).isdisjoint(outer)

    # A fixed cone under the lower fan of every tile fills all old seams.
    passive = [
        cell
        for i, rim in enumerate(rims)
        for cell in fan_ball(rim, f"W{i}", backing="Z")
    ]
    old = passive + [
        cell
        for i, rim in enumerate(rims)
        for cell in fan_ball(rim, f"H{i}", backing=f"W{i}")
    ]
    old_tri, old_faces = native(old)
    assert old_tri.isBall()
    old_orientation = native_boundary_sign(old_tri, old, old_top)
    assert len(old) == 2 * total_perimeter
    old_record = passive_record(old, len(passive))
    lower = {frozenset(("Z", a, b)) for a, b in cycle_edges(outer)}
    assert {face for face in boundary_faces(old_faces) if "Z" in face} == lower

    central_cycles, peripheral, new_top = [], [], []
    replacement = []
    for i, (rim, local) in enumerate(zip(rims, windows)):
        central, daughters, triangles = central_and_shields(rim, local, i)
        central_cycles.append(central)
        new_top.extend(triangles)
        replacement.extend((f"W{i}",) + triangle for triangle in triangles)
        peripheral.extend((tip, cycle, f"W{i}") for tip, cycle in daughters)
    exposed = passive + replacement
    exposed_tri, exposed_faces = native(exposed)
    assert exposed_tri.isBall()
    assert len(exposed) - len(old) == 4 * t
    assert passive_record(exposed, len(passive)) == old_record
    assert {face for face in boundary_faces(exposed_faces) if "Z" in face} == lower
    assert_disk(new_top)

    for tip, cycle, backing in peripheral:
        check_daughter(exposed_tri, exposed, tip, cycle, backing)
    for i, cycle in enumerate(central_cycles):
        check_daughter(exposed_tri, exposed, f"C{i}", cycle, f"W{i}")

    central_top = [
        triangle
        for i, cycle in enumerate(central_cycles)
        for triangle in fan(cycle, f"C{i}")
    ]
    assert_disk(central_top)
    central_boundary = oriented_boundary(central_top)
    assert native_boundary_sign(exposed_tri, exposed, central_top) == old_orientation
    assert len(central_top) == total_length + 2 * t
    assert len(central_boundary) == total_length + 2 * t - 2 * (r - 1)
    central_boundary_edges = {frozenset(pair) for pair in cycle_edges(central_boundary)}
    for i, j in external_window:
        for a, b in zip(windows[i][j], windows[i][j][1:]):
            assert frozenset((a, b)) in central_boundary_edges
    for number, (i, _) in enumerate(edges):
        assert (
            frozenset(windows[i][tree_window[number, i]]) not in central_boundary_edges
        )

    external_edges = {}
    for i, j in external_window:
        for k, (a, b) in enumerate(zip(windows[i][j], windows[i][j][1:])):
            key = frozenset((a, b))
            assert key not in external_edges
            external_edges[key] = (i, j, k, a, b)

    def window_word(boundary):
        word = []
        for a, b in cycle_edges(boundary):
            record = external_edges.get(frozenset((a, b)))
            if record is not None:
                i, j, k, first, second = record
                orientation = 1 if (a, b) == (first, second) else -1
                word.append((i, j, k, orientation))
        assert len(word) == len(external_edges)
        return word

    original_window_word = window_word(outer)
    promoted_window_word = window_word(central_boundary)
    assert cyclic_signature(original_window_word) == cyclic_signature(
        promoted_window_word
    )
    assert oriented_dihedral_signature(
        original_window_word
    ) == oriented_dihedral_signature(promoted_window_word)
    assert all(item[-1] == 1 for item in original_window_word)
    if name == "branching_tree":
        assert len(external_window) >= 4

    # The lower half retains K literally. The upper half is one ready tile.
    promotion = [("R",) + triangle for triangle in central_top]
    promotion += fan_ball(central_boundary, "F", backing="R")
    promotion_tri, promotion_faces = native(promotion)
    assert promotion_tri.isBall()
    expected_boundary = {frozenset(triangle) for triangle in central_top}
    expected_boundary |= {
        frozenset(triangle) for triangle in fan(central_boundary, "F")
    }
    assert boundary_faces(promotion_faces) == expected_boundary

    final = exposed + promotion
    final_tri, final_faces = native(final)
    assert final_tri.isBall()
    assert passive_record(final, len(passive)) == old_record
    assert {face for face in boundary_faces(final_faces) if "Z" in face} == lower
    expected_delta = 8 * t + 2 * total_length - 2 * (r - 1)
    assert len(final) - len(old) == expected_delta
    for tip, cycle, backing in peripheral:
        check_daughter(final_tri, final, tip, cycle, backing)
    check_daughter(final_tri, final, "F", central_boundary, "R")
    peripheral_top = [
        triangle for tip, cycle, _ in peripheral for triangle in fan(cycle, tip)
    ]
    final_top = peripheral_top + fan(central_boundary, "F")
    assert_disk(final_top)
    assert cyclic_signature(oriented_boundary(final_top)) == cyclic_signature(outer)
    assert native_boundary_sign(final_tri, final, final_top) == old_orientation
    # The old central cones are retained, with their exact physical axes.
    for i, cycle in enumerate(central_cycles):
        axis = physical_edge(final_tri, final, f"W{i}", f"C{i}")
        assert axis.degree() == len(cycle) and not axis.isBoundary()
    for i, j in external_window:
        for a, b in zip(windows[i][j], windows[i][j][1:]):
            assert physical_edge(final_tri, final, a, b).isBoundary()

    return {
        "name": name,
        "tiles": r,
        "marked_windows": t,
        "marked_window_length": total_length,
        "exterior_windows": len(external_window),
        "tile_perimeters": list(map(len, rims)),
        "old_tetrahedra": len(old),
        "final_tetrahedra": len(final),
        "delta": expected_delta,
        "promoted_rim_edges": len(central_boundary),
        "ready_peripheral_balls": len(peripheral),
        "old_seam_edges": 3,
        "central_seam_edges": 1,
        "tree_window_endpoints_in_cap_interior": True,
        "external_windows_in_same_oriented_cyclic_order": True,
        "literal_passive_interfaces": True,
        "old_exposed_final_and_promotion_are_balls": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    fixtures = [
        ("one_window_singleton", [], [[1]], [[97]]),
        ("three_windows_singleton", [], [[1, 3, 2]], [[2, 101, 5]]),
        (
            "uneven_chain",
            [(0, 1), (1, 2)],
            [[2], [], [1, 4]],
            [[3, 73], [2, 59], [101, 2, 5]],
        ),
        (
            "branching_tree",
            [(0, 1), (0, 2), (0, 3), (2, 4), (2, 5)],
            [[2], [], [1], [1, 3], [2], []],
            [[2, 47, 3, 11], [83], [5, 2, 37, 9], [2, 61, 3], [97, 4], [113]],
        ),
    ]
    results = [check_fixture(*fixture) for fixture in fixtures]
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for result in results:
            print(
                f"PASS {result['name']}: r={result['tiles']} "
                f"t={result['marked_windows']} "
                f"L={result['marked_window_length']} "
                f"{result['old_tetrahedra']} -> "
                f"{result['final_tetrahedra']} tets, "
                f"delta={result['delta']}",
                flush=True,
            )
    print(
        f"PASS {len(results)} subtree promotions, exact counts, "
        "guarded seams, oriented window orders, literal interfaces "
        "and native ready balls."
    )


if __name__ == "__main__":
    main()
