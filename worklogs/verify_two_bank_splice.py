"""Native Regina regression for complementary two-bank splice lids.

Two noncrossing partitions of a child's q break windows have a tree as
their bipartite incidence graph. Their disjoint bank patches join across
the actual break windows to one lid disk. The second child's partitions
are the first child's complementary run partitions. A shifted endpoint
annulus then gives the directed alternating-run equator.

Both children have independent ready hemispheres and an immutable interior
star to their data sites. Output banks are disks made of ready tiles.
No whole-bank fan renewal or recursive route bound is asserted.

Run with Regina on the import path:
    python3 -B worklogs/verify_two_bank_splice.py
"""

import argparse
import itertools
import json
from collections import defaultdict

from verify_alternating_run_ball_splice import (
    child as one_bank_child,
)
from verify_alternating_run_ball_splice import (
    concatenate,
    immutable_record,
    orient_disk,
)
from verify_buffered_cap_tile import (
    boundary_faces,
    check_daughter,
    cycle_edges,
    native,
    physical_edge,
)
from verify_cap_subtree_promotion import (
    cyclic_signature,
    native_boundary_sign,
    oriented_boundary,
)
from verify_complementary_cap_sphere import assert_disk, assert_sphere, fan


def canonical_partition(partition, q):
    result = tuple(sorted(tuple(sorted(block)) for block in partition))
    assert all(result) and sorted(i for block in result for i in block) == list(
        range(q)
    )
    return result


def incidence_tree(plus, minus, q):
    plus, minus = canonical_partition(plus, q), canonical_partition(minus, q)
    assert len(plus) + len(minus) == q + 1
    adjacency = defaultdict(set)
    for i in range(q):
        a = ("+", next(j for j, block in enumerate(plus) if i in block))
        b = ("-", next(j for j, block in enumerate(minus) if i in block))
        assert b not in adjacency[a]
        adjacency[a].add(b)
        adjacency[b].add(a)
    seen, pending = set(), [next(iter(adjacency))]
    while pending:
        vertex = pending.pop()
        if vertex not in seen:
            seen.add(vertex)
            pending.extend(adjacency[vertex] - seen)
    assert len(seen) == q + 1
    return plus, minus


def unoriented_cycle_key(cycle):
    return min(cyclic_signature(cycle), cyclic_signature(cycle[::-1]))


def bank_chart(rim, windows, runs, partition, prefix):
    """Actual noncrossing chord subdivision, with a private midpoint per chord."""
    q = len(windows)
    partition = canonical_partition(partition, q)
    chord_neighbour, middle_neighbours, patch_cycles = {}, {}, []
    for number, block in enumerate(partition):
        cycle = []
        for j, at in enumerate(block):
            following = block[(j + 1) % len(block)]
            middle = f"{prefix}.mid.{number}.{j}"
            a, b = windows[at][-1], windows[following][0]
            assert a != b and a not in chord_neighbour and b not in chord_neighbour
            chord_neighbour[a] = chord_neighbour[b] = middle
            middle_neighbours[middle] = [a, b]
            cycle.extend(windows[at])
            cycle.append(middle)
        assert len(cycle) == len(set(cycle))
        patch_cycles.append(cycle)

    # The prescribed plane rotation has each chord on the interior side of
    # the original polygon. Face tracing independently finds every gap disk.
    rotations = {}
    for i, vertex in enumerate(rim):
        following, previous = rim[(i + 1) % len(rim)], rim[i - 1]
        rotations[vertex] = (
            [following, chord_neighbour[vertex], previous]
            if vertex in chord_neighbour
            else [following, previous]
        )
    rotations.update(middle_neighbours)
    unused = {(a, b) for a, neighbours in rotations.items() for b in neighbours}
    faces = []
    while unused:
        initial = min(unused)
        dart, face = initial, []
        while True:
            assert dart in unused
            unused.remove(dart)
            a, b = dart
            face.append(a)
            choices = rotations[b]
            dart = (b, choices[(choices.index(a) - 1) % len(choices)])
            if dart == initial:
                break
        assert len(face) == len(set(face))
        faces.append(face)
    outer_key = unoriented_cycle_key(rim)
    assert sum(unoriented_cycle_key(face) == outer_key for face in faces) == 1
    interiors = [face for face in faces if unoriented_cycle_key(face) != outer_key]
    assert len(interiors) == q + 1
    by_key = {unoriented_cycle_key(face): face for face in interiors}
    assert len(by_key) == len(interiors)
    patch_keys = {unoriented_cycle_key(face) for face in patch_cycles}
    assert len(patch_keys) == len(partition) and patch_keys <= by_key.keys()
    gap_cycles = [
        face for face in interiors if unoriented_cycle_key(face) not in patch_keys
    ]

    patches, gaps, charts, complementary = [], [], [], []
    for j, cycle in enumerate(patch_cycles):
        tip = f"{prefix}.patch.{j}"
        patches.extend(fan(cycle, tip))
        charts.append((tip, cycle, True))
    for j, cycle in enumerate(gap_cycles):
        tip = f"{prefix}.gap.{j}"
        gaps.extend(fan(cycle, tip))
        charts.append((tip, cycle, False))
        edges = {frozenset(e) for e in cycle_edges(cycle)}
        block = []
        for i, run in enumerate(runs):
            run_edges = {frozenset(e) for e in itertools.pairwise(run)}
            if run_edges & edges:
                assert run_edges <= edges
                block.append(i)
        assert block
        complementary.append(block)
    complementary = canonical_partition(complementary, q)
    assert len(complementary) == q + 1 - len(partition)
    triangles = patches + gaps
    assert_disk(triangles)
    assert len(triangles) == len(rim) + 4 * q
    assert unoriented_cycle_key(oriented_boundary(orient_disk(triangles))) == outer_key
    return {
        "patches": patches,
        "gaps": gaps,
        "charts": charts,
        "triangles": triangles,
        "complementary": complementary,
    }


def two_bank_child(index, window_lengths, run_lengths, partitions):
    seed = one_bank_child(index, window_lengths, run_lengths)
    q = len(window_lengths)
    partitions = incidence_tree(*partitions, q)
    charts = [
        bank_chart(
            seed["rim"],
            seed["windows"],
            seed["runs"],
            part,
            f"child.{index}.bank.{bank}",
        )
        for bank, part in enumerate(partitions)
    ]
    tips = (f"upper.tip.{index}", seed["lower_tip"])
    backings = (seed["upper_back"], seed["lower_back"])
    fixed = [row for row in seed["old"] if not any(tip in row for tip in tips)]
    cells = fixed + [
        (backings[bank],) + triangle
        for bank in range(2)
        for triangle in charts[bank]["triangles"]
    ]
    tri, faces = native(cells)
    assert tri.isBall() and len(cells) == len(seed["old"]) + 8 * q
    lid = charts[0]["patches"] + charts[1]["patches"]
    remainder = charts[0]["gaps"] + charts[1]["gaps"]
    assert_disk(lid)
    assert_disk(remainder)
    assert_sphere(lid + remainder)
    assert boundary_faces(faces) == {frozenset(t) for t in lid + remainder}
    contour = oriented_boundary(orient_disk(lid))
    assert len(contour) == 4 * q
    endpoints = {v for window in seed["windows"] for v in (window[0], window[-1])}
    assert len(endpoints) == 2 * q and endpoints <= set(contour)
    total_window_length = sum(window_lengths)
    assert len(lid) == 2 * total_window_length + 4 * q
    # The common window paths are interior to K, with one patch on each bank.
    incidence = defaultdict(int)
    for triangle in lid:
        for edge in cycle_edges(list(triangle)):
            incidence[frozenset(edge)] += 1
    for window in seed["windows"]:
        for edge in itertools.pairwise(window):
            assert incidence[frozenset(edge)] == 2
    for bank, chart in enumerate(charts):
        for tip, cycle, _ in chart["charts"]:
            check_daughter(tri, cells, tip, cycle, backings[bank])
    return {
        "seed": seed,
        "cells": cells,
        "partitions": partitions,
        "charts": charts,
        "backings": backings,
        "lid": lid,
        "remainder": remainder,
        "contour": contour,
        "endpoints": endpoints,
    }


def cyclic_path(cycle, start, finish):
    at = cycle.index(start)
    path = [start]
    while path[-1] != finish:
        at = (at + 1) % len(cycle)
        path.append(cycle[at])
        assert len(path) <= len(cycle)
    return path


def gap_components(triangles):
    by_edge = defaultdict(list)
    for i, triangle in enumerate(triangles):
        for edge in cycle_edges(list(triangle)):
            by_edge[frozenset(edge)].append(i)
    adjacency = defaultdict(list)
    for uses in by_edge.values():
        assert len(uses) in (1, 2)
        if len(uses) == 2:
            a, b = uses
            adjacency[a].append(b)
            adjacency[b].append(a)
    unseen, answer = set(range(len(triangles))), []
    while unseen:
        seen, pending = set(), [min(unseen)]
        while pending:
            at = pending.pop()
            if at not in seen:
                seen.add(at)
                pending.extend(set(adjacency[at]) - seen)
        unseen -= seen
        component = [triangles[i] for i in sorted(seen)]
        assert_disk(component)
        answer.append(component)
    return answer


def lower_interface_record(tri, cells, fixed):
    positions = {tuple(row): i for i, row in enumerate(cells)}
    fixed_keys = set(map(tuple, fixed))
    answer = []
    for row in fixed:
        i = positions[tuple(row)]
        for f in range(4):
            neighbour = tri.tetrahedron(i).adjacentTetrahedron(f)
            assert neighbour is not None
            target = cells[neighbour.index()]
            gluing = tri.tetrahedron(i).adjacentGluing(f)
            if tuple(target) in fixed_keys:
                answer.append(
                    (tuple(row), f, tuple(target), tuple(gluing[j] for j in range(4)))
                )
            else:
                face = tuple(row[j] for j in range(4) if j != f)
                assert tuple(target[gluing[j]] for j in range(4) if j != f) == face
                answer.append((tuple(row), f, "working", face))
    return answer


def multi_owner_child(index, window_lengths, run_lengths, partitions):
    """Pre-existing private-backed owners, then local carving in each owner."""
    seed = one_bank_child(index, window_lengths, run_lengths)
    rim, windows, runs = seed["rim"], seed["windows"], seed["runs"]
    q = len(windows)
    partitions = incidence_tree(*partitions, q)
    assert all(length >= 5 for length in run_lengths)
    expanded = []
    for window in windows:
        start, finish = rim.index(window[0]), rim.index(window[-1])
        expanded.append([rim[start - 1]] + window + [rim[(finish + 1) % len(rim)]])
    expanded_runs = [
        cyclic_path(rim, expanded[i][-1], expanded[(i + 1) % q][0]) for i in range(q)
    ]
    initial = [
        bank_chart(rim, expanded, expanded_runs, part, f"pre.{index}.{bank}")
        for bank, part in enumerate(partitions)
    ]
    core = [
        (seed["core"],) + triangle
        for chart in initial
        for triangle in chart["triangles"]
    ]
    fixed, old_top, new_top = list(core), [], []
    ready_backings, charts, owner_counts = {}, [], []
    for bank, pre in enumerate(initial):
        patches, gaps, ready = [], [], []
        owner_counts.append(len(pre["charts"]))
        assert owner_counts[-1] == q + 1
        for owner, (old_tip, owner_rim, selected) in enumerate(pre["charts"]):
            backing = f"owner.back.{index}.{bank}.{owner}"
            tip = f"owner.top.{index}.{bank}.{owner}"
            fixed.extend((backing,) + t for t in fan(owner_rim, old_tip))
            old_top.extend((backing,) + t for t in fan(owner_rim, tip))
            if selected:
                block = partitions[bank][owner]
                local_windows = [windows[j] for j in block]
                # Every true window has an original guard edge on both ends
                # of the rim arc assigned to this pre-existing owner.
                for j in block:
                    large = expanded[j]
                    assert all(v in owner_rim for v in large)
                    assert large[1:-1] == windows[j]
                local_runs = [
                    cyclic_path(
                        owner_rim,
                        local_windows[j][-1],
                        local_windows[(j + 1) % len(block)][0],
                    )
                    for j in range(len(block))
                ]
                local = bank_chart(
                    owner_rim,
                    local_windows,
                    local_runs,
                    [list(range(len(block)))],
                    f"local.{index}.{bank}.{owner}",
                )
                patches.extend(local["patches"])
                gaps.extend(local["gaps"])
                ready.extend(local["charts"])
                new_top.extend((backing,) + t for t in local["triangles"])
                ready_backings.update({hub: backing for hub, _, _ in local["charts"]})
            else:
                triangles = fan(owner_rim, tip)
                gaps.extend(triangles)
                ready.append((tip, owner_rim, False))
                ready_backings[tip] = backing
                new_top.extend((backing,) + t for t in triangles)
        complementary = []
        for component in gap_components(gaps):
            boundary = oriented_boundary(orient_disk(component))
            boundary_edges = {frozenset(e) for e in cycle_edges(boundary)}
            block = []
            for j, run in enumerate(runs):
                edges = {frozenset(e) for e in itertools.pairwise(run)}
                if edges & boundary_edges:
                    assert edges <= boundary_edges
                    block.append(j)
            assert block
            complementary.append(block)
        complementary = canonical_partition(complementary, q)
        assert complementary == pre["complementary"]
        charts.append(
            {
                "patches": patches,
                "gaps": gaps,
                "charts": ready,
                "complementary": complementary,
            }
        )
    old, cells = fixed + old_top, fixed + new_top
    before, _ = native(old)
    after, faces = native(cells)
    assert before.isBall() and after.isBall()
    assert len(old) == 6 * len(rim) + 24 * q
    assert len(cells) == len(old) + 8 * q
    assert lower_interface_record(before, old, fixed) == lower_interface_record(
        after, cells, fixed
    )
    for bank, pre in enumerate(initial):
        for owner, (_, owner_rim, _) in enumerate(pre["charts"]):
            check_daughter(
                before,
                old,
                f"owner.top.{index}.{bank}.{owner}",
                owner_rim,
                f"owner.back.{index}.{bank}.{owner}",
            )
    for chart in charts:
        for tip, cycle, _ in chart["charts"]:
            check_daughter(after, cells, tip, cycle, ready_backings[tip])
    lid = charts[0]["patches"] + charts[1]["patches"]
    remainder = charts[0]["gaps"] + charts[1]["gaps"]
    assert_disk(lid)
    assert_disk(remainder)
    contour = oriented_boundary(orient_disk(lid))
    assert len(contour) == 4 * q
    assert len(lid) == 2 * sum(window_lengths) + 4 * q
    assert boundary_faces(faces) == {frozenset(t) for t in lid + remainder}
    seed.update(old=old, core_cells=core)
    return {
        "seed": seed,
        "cells": cells,
        "partitions": partitions,
        "charts": charts,
        "backings": (None, None),
        "ready_backings": ready_backings,
        "lid": lid,
        "remainder": remainder,
        "contour": contour,
        "endpoints": {v for w in windows for v in (w[0], w[-1])},
        "fixed_lower": fixed,
        "owner_counts": owner_counts,
    }


def boundary_banks(triangles, equator):
    barriers = {frozenset(edge) for edge in cycle_edges(equator)}
    by_edge = defaultdict(list)
    for i, triangle in enumerate(triangles):
        for edge in cycle_edges(list(triangle)):
            by_edge[frozenset(edge)].append(i)
    assert all(len(uses) == 2 for uses in by_edge.values())
    assert barriers <= by_edge.keys()
    adjacency = defaultdict(list)
    for edge, uses in by_edge.items():
        if edge not in barriers:
            a, b = uses
            adjacency[a].append(b)
            adjacency[b].append(a)
    unseen, components = set(range(len(triangles))), []
    while unseen:
        seen, pending = set(), [min(unseen)]
        while pending:
            at = pending.pop()
            if at not in seen:
                seen.add(at)
                pending.extend(set(adjacency[at]) - seen)
        unseen -= seen
        components.append([triangles[i] for i in sorted(seen)])
    assert len(components) == 2
    return components


def check_fixture(
    name,
    window_lengths,
    a_runs,
    b_runs,
    plus,
    minus,
    other_window_lengths=None,
    multitile=False,
):
    q = len(window_lengths)
    other_window_lengths = other_window_lengths or window_lengths
    build_child = multi_owner_child if multitile else two_bank_child
    a = build_child(0, window_lengths, a_runs, (plus, minus))
    # Our run i FOLLOWS break i. The note's run i precedes break i, so its
    # map A-run i -> B-break i-1 becomes this identical zero-based index map.
    b_parts = tuple(chart["complementary"] for chart in a["charts"])
    b = build_child(1, other_window_lengths, b_runs, b_parts)
    sa, sb = a["seed"], b["seed"]
    match = {}
    for i in range(q):
        match[sa["windows"][i][0]] = sb["windows"][(i - 1) % q][-1]
        match[sa["windows"][i][-1]] = sb["windows"][i][0]
    assert set(match) == a["endpoints"] and set(match.values()) == b["endpoints"]

    cycle_a = a["contour"]
    order_a = [v for v in cycle_a if v in a["endpoints"]]
    wanted_b = [match[v] for v in order_a]
    cycle_b = b["contour"]
    order_b = [v for v in cycle_b if v in b["endpoints"]]
    if cyclic_signature(order_b) != cyclic_signature(wanted_b):
        cycle_b = cycle_b[::-1]
        order_b = [v for v in cycle_b if v in b["endpoints"]]
    assert cyclic_signature(order_b) == cyclic_signature(wanted_b), (
        name,
        a["partitions"],
        b["partitions"],
        order_a,
        wanted_b,
        order_b,
    )

    # Five edges retain a three-edge break window with outer guards. Its
    # middle edge can subsequently serve as a guarded tile-contact window.
    rung_length = 5
    rungs = {
        v: [v] + [f"rung.{j}.{k}" for k in range(rung_length - 1)] + [match[v]]
        for j, v in enumerate(order_a)
    }
    side, side_charts = [], []
    for j, start in enumerate(order_a):
        finish = order_a[(j + 1) % len(order_a)]
        path_a = cyclic_path(cycle_a, start, finish)
        path_b = cyclic_path(cycle_b, match[start], match[finish])
        assert len(path_a) == len(path_b) == 3
        rim = concatenate(
            [path_a, rungs[finish], path_b[::-1], rungs[start][::-1]], closed=True
        )
        tip = f"side.{j}"
        side.extend(fan(rim, tip))
        side_charts.append((tip, rim))
    bridge_boundary = a["lid"] + b["lid"] + side
    assert_sphere(bridge_boundary)
    bridge = [("bridge.W",) + triangle for triangle in bridge_boundary]
    bridge_tri, _ = native(bridge)
    assert bridge_tri.isBall()
    total_window_length = sum(window_lengths) + sum(other_window_lengths)
    assert len(bridge) == 2 * total_window_length + (16 + 4 * rung_length) * q

    cells = a["cells"] + b["cells"] + bridge
    result, faces = native(cells)
    assert result.isBall()
    delta = 2 * total_window_length + (32 + 4 * rung_length) * q
    original_size = len(sa["old"]) + len(sb["old"])
    assert len(cells) == original_size + delta
    outer = a["remainder"] + b["remainder"] + side
    assert_sphere(outer)
    assert boundary_faces(faces) == {frozenset(t) for t in outer}

    paths = []
    for i in range(q):
        following = (i + 1) % q
        paths.extend(
            [
                sa["runs"][i],
                rungs[sa["windows"][following][0]],
                sb["runs"][i],
                rungs[sa["windows"][following][-1]][::-1],
            ]
        )
    equator = concatenate(paths, closed=True)
    assert len(equator) == sum(a_runs) + sum(b_runs) + 2 * q * rung_length
    banks = boundary_banks(outer, equator)
    actual = []
    for bank in banks:
        assert_disk(bank)
        oriented = orient_disk(bank)
        cycle = oriented_boundary(oriented)
        assert unoriented_cycle_key(cycle) == unoriented_cycle_key(equator)
        if native_boundary_sign(result, cells, oriented) == -1:
            cycle.reverse()
        actual.append(cycle)
    assert cyclic_signature(actual[0]) == cyclic_signature(actual[1][::-1])

    all_data = set(sa["data"] + sb["data"])
    data_order = [v for v in equator if v in all_data]
    assert data_order == [
        v for i in range(q) for seed in (sa, sb) for v in seed["runs"][i][1:-1]
    ]
    assert len(data_order) == len(all_data)
    # No identifications occur between the two old stars or their sites.
    # Every affine face map incident to either original core is unchanged.
    for record in (a, b):
        seed = record["seed"]
        old_tri, _ = native(seed["old"])
        assert immutable_record(
            old_tri, seed["old"], seed["core_cells"]
        ) == immutable_record(result, cells, seed["core_cells"])
        if "fixed_lower" in record:
            assert lower_interface_record(
                old_tri, seed["old"], record["fixed_lower"]
            ) == lower_interface_record(result, cells, record["fixed_lower"])
        for site in seed["data"]:
            old = physical_edge(old_tri, seed["old"], seed["core"], site)
            new = physical_edge(result, cells, seed["core"], site)
            assert old.degree() == new.degree() and not new.isBoundary()
        for bank, chart in enumerate(record["charts"]):
            for tip, cycle, is_patch in chart["charts"]:
                if not is_patch:
                    backing = record.get("ready_backings", {}).get(
                        tip, record["backings"][bank]
                    )
                    check_daughter(result, cells, tip, cycle, backing)
    for tip, cycle in side_charts:
        check_daughter(result, cells, tip, cycle, "bridge.W")
    equator_edges = {frozenset(edge) for edge in cycle_edges(equator)}
    for rung in rungs.values():
        assert len(rung) == 6
        for edge in itertools.pairwise(rung):
            assert frozenset(edge) in equator_edges
            assert physical_edge(result, cells, *edge).isBoundary()
        middle = frozenset(rung[2:4])
        for bank in banks:
            uses = [triangle for triangle in bank if middle <= set(triangle)]
            assert len(uses) == 1 and any(v.startswith("side.") for v in uses[0])

    return {
        "name": name,
        "q": q,
        "a_partitions": a["partitions"],
        "b_complementary_partitions": b["partitions"],
        "child_perimeters": [len(sa["rim"]), len(sb["rim"])],
        "old_tetrahedra": original_size,
        "new_tetrahedra": len(cells),
        "delta": delta,
        "bridge_tetrahedra": len(bridge),
        "lid_triangles": [len(a["lid"]), len(b["lid"])],
        "equator_edges": len(equator),
        "data_sites": len(all_data),
        "endpoint_shift_is_cyclic": True,
        "lid_and_complement_disks": True,
        "output_ball": True,
        "both_output_banks_disks": True,
        "directed_alternating_runs": True,
        "literal_child_stars": True,
        "ready_complement_and_side_tiles": True,
        "guarded_longitudinal_arcs": 2 * q,
        "preexisting_owner_counts": [
            a.get("owner_counts", [1, 1]),
            b.get("owner_counts", [1, 1]),
        ],
        "protected_multitile_lower_interfaces": multitile,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    fixtures = [
        ("one_window", [2], [7], [11], [[0]], [[0]], [3]),
        ("two_windows", [1, 1], [3, 9], [7, 4], [[0, 1]], [[0], [1]]),
        ("mixed_three", [1, 1, 1], [3, 8, 5], [11, 4, 6], [[0, 1], [2]], [[0], [1, 2]]),
        (
            "transverse_four",
            [1, 1, 1, 1],
            [3, 5, 7, 9],
            [11, 4, 6, 8],
            [[0, 1], [2, 3]],
            [[0, 3], [1], [2]],
        ),
        (
            "alternating_five",
            [1] * 5,
            [3, 9, 4, 7, 5],
            [8, 3, 11, 4, 6],
            [[0, 1], [2, 3], [4]],
            [[0, 4], [1, 2], [3]],
        ),
        (
            "long_mixed_three",
            [1, 2, 1],
            [53, 7, 121],
            [5, 89, 13],
            [[0, 1], [2]],
            [[0], [1, 2]],
            [2, 1, 3],
        ),
    ]
    results = [check_fixture(*fixture) for fixture in fixtures]
    results.append(
        check_fixture(
            "four_banks_with_private_owners",
            [1, 1, 1, 1],
            [7, 13, 5, 19],
            [11, 5, 17, 7],
            [[0, 1], [2, 3]],
            [[0, 3], [1], [2]],
            multitile=True,
        )
    )
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for record in results:
            print(
                f"PASS {record['name']}: q={record['q']} "
                f"{record['old_tetrahedra']} -> {record['new_tetrahedra']} tets, "
                f"delta={record['delta']}, lid triangles={record['lid_triangles']}"
            )
        print(
            f"PASS {len(results)} complementary two-bank splices, native balls, "
            "directed rims, both disk banks and literal interior forests."
        )


if __name__ == "__main__":
    main()
