"""Native relative check of private blue-sector owner mergers.

The red subball may be stellarly subdivided before the blue sectors are
isolated.  Four seam tetrahedra isolate each blue sector.  A 0->2 pillow
and an actual legal degree-two edge collapse merge its private owner with
the preceding owner.  Separator 2->3 moves then remove the repeated W
corners from the O--X edge link.

This checks a local relative ball operation, not a recursive cheap reset.
In particular the exposed upper boundary need not be a single fan.

Run:
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/tmp/tetra-regina-runtime:worklogs \
    /opt/homebrew/bin/python3.14 worklogs/verify_sparse_run_owner_merge.py
"""

import argparse
import json
from collections import Counter

from verify_buffered_cap_tile import R, check_daughter, cycle_edges, native
from verify_complementary_cap_sphere import (
    assert_disk,
    assert_sphere,
    boundary_cycles,
    fan,
    triangle_keys,
)


def names_to_ids(tri, rows):
    result = {}
    for i, row in enumerate(rows):
        for j, name in enumerate(row):
            index = tri.tetrahedron(i).vertex(j).index()
            assert name not in result or result[name] == index
            result[name] = index
    assert len(set(result.values())) == len(result)
    return result


def edges_named(tri, rows, a, b):
    ids = names_to_ids(tri, rows)
    return [
        edge
        for edge in tri.edges()
        if {edge.vertex(i).index() for i in (0, 1)} == {ids[a], ids[b]}
    ]


def boundary(tri, rows):
    return Counter(
        tuple(sorted(row[j] for j in range(4) if j != face))
        for i, row in enumerate(rows)
        for face in range(4)
        if tri.tetrahedron(i).adjacentTetrahedron(face) is None
    )


def edge_word(tri, rows, a, b):
    (edge,) = edges_named(tri, rows, a, b)
    assert not edge.isBoundary()
    word = [rows[em.simplex().index()][em.vertices()[2]] for em in edge.embeddings()]
    # Check that the enumerated physical corners form the actual link cycle.
    for j, em in enumerate(edge.embeddings()):
        nxt = list(edge.embeddings())[(j + 1) % edge.degree()]
        assert (
            em.simplex().vertex(em.vertices()[3]).index()
            == nxt.simplex().vertex(nxt.vertices()[2]).index()
        )
    assert all(name not in (a, b) for name in word)
    return word


def cycle_equal(a, b):
    return len(a) == len(b) and any(
        a == word[j:] + word[:j] for word in (b, b[::-1]) for j in range(len(b))
    )


def mutate_without_new_vertices(tri, rows, removed, action):
    """Track names on surviving tetrahedron objects, never by stale indices."""
    ids = names_to_ids(tri, rows)
    refs = {}
    for name, index in ids.items():
        refs[name] = next(
            (tet, j)
            for tet in tri.tetrahedra()
            if tet.index() not in removed
            for j in range(4)
            if tet.vertex(j).index() == index
        )
    assert action()
    inverse = {tet.vertex(j).index(): name for name, (tet, j) in refs.items()}
    assert len(inverse) == len(refs)
    return [
        tuple(inverse[tet.vertex(j).index()] for j in range(4))
        for tet in tri.tetrahedra()
    ]


def merge_owners(tri, rows, owner, other):
    ids = names_to_ids(tri, rows)
    choices = []
    for edge in edges_named(tri, rows, "W", "O"):
        tips = [
            em.simplex().vertex(em.vertices()[2]).index() for em in edge.embeddings()
        ]
        if ids[owner] in tips and ids[other] in tips:
            choices.append((edge, tips.index(ids[owner]), tips.index(ids[other])))
    assert choices
    edge, first, second = choices[0]
    old_size = tri.size()
    assert tri.zeroTwoMove(edge, first, second)
    inverse = {index: name for name, index in names_to_ids(tri, rows).items()}
    extended = rows + [
        tuple(inverse[tri.tetrahedron(i).vertex(j).index()] for j in range(4))
        for i in range(old_size, tri.size())
    ]
    (joining,) = edges_named(tri, extended, owner, other)
    assert joining.degree() == 2 and tri.hasCollapseEdge(joining)
    assert tri.collapseEdge(joining)
    assert tri.size() == old_size
    rows = [tuple(owner if name == other else name for name in row) for row in rows]
    names_to_ids(tri, rows)
    return rows


def separator_flips(tri, rows, count):
    for _ in range(count):
        ids = names_to_ids(tri, rows)
        faces = [
            face
            for face in tri.triangles()
            if {face.vertex(j).index() for j in range(3)}
            == {ids["O"], ids["W"], ids["X0"]}
        ]
        assert faces
        face = faces[0]
        assert face.degree() == 2 and tri.hasPachner(face)
        removed = {em.simplex().index() for em in face.embeddings()}
        old_size = tri.size()
        rows = mutate_without_new_vertices(
            tri, rows, removed, lambda face=face: tri.pachner(face)
        )
        assert tri.size() == old_size + 1
    ids = names_to_ids(tri, rows)
    assert not any(
        {face.vertex(j).index() for j in range(3)} == {ids["O"], ids["W"], ids["X0"]}
        for face in tri.triangles()
    )
    return rows


def fixture(m, arcs, opaque=False, nonfan_red=False):
    rim = [f"v{i:03}" for i in range(m)]
    assert all(0 <= a < b < m for a, b in arcs)
    assert all(arcs[i][1] < arcs[i + 1][0] for i in range(len(arcs) - 1))
    assert arcs[-1][1] < m - 1  # A private closing red gap.
    assert all(
        (arcs[(i + 1) % len(arcs)][0] - b) % m >= 2 for i, (a, b) in enumerate(arcs)
    )
    assert sum(b - a + 1 for a, b in arcs) >= 3
    starts = {a: (j, b) for j, (a, b) in enumerate(arcs)}
    central, i = [], 0
    while i < m:
        if i in starts:
            j, b = starts[i]
            central.extend((rim[i], f"k{j}"))
            i = b
        else:
            central.append(rim[i])
            i += 1
    sectors = []
    top = fan(central, "H")
    for j, (a, b) in enumerate(arcs):
        upper = fan(rim[a : b + 1] + [f"k{j}"], f"B{j}")
        sectors.append(upper + [("O", rim[k], rim[k + 1]) for k in range(a, b)])
        top.extend(upper)
    assert_disk(top)
    rows = [("W",) + face for face in fan(rim, "O") + top]
    initial_size = len(rows)
    assert initial_size == 2 * m + 4 * len(arcs)
    if nonfan_red:
        # Change the red upper disk, while keeping its actual lower W*C_R.
        old = ("W", "H", central[0], central[1])
        rows.remove(old)
        rows.extend(("W", "RedTop", a, b) for a, b in cycle_edges(list(old[1:])))
    if opaque:
        expanded = []
        for i, row in enumerate(rows):
            if "H" not in row:
                expanded.append(row)
            else:
                expanded.extend(
                    (f"R{i}",) + tuple(row[j] for j in range(4) if j != f)
                    for f in range(4)
                )
        rows = expanded
    red_rows = Counter(
        tuple(sorted(row))
        for row in rows
        if "H" in row or any(name.startswith("R") for name in row)
    )
    tri, _ = native(rows)
    assert tri.isBall()
    old_boundary = boundary(tri, rows)
    parent_upper = [face for face in old_boundary.elements() if "O" not in face]
    blue_hubs = {f"B{j}" for j in range(len(arcs))}
    red_upper = [face for face in parent_upper if not blue_hubs.intersection(face)]
    assert_disk(parent_upper)
    assert_disk(red_upper)
    red_upper_interior = len(set().union(*map(set, red_upper)) - set(central))
    parent_upper_interior = len(set().union(*map(set, parent_upper)) - set(rim))
    assert parent_upper_interior == red_upper_interior + 2 * len(arcs)
    assert len(parent_upper) == m - 2 + 2 * parent_upper_interior
    before_splits = len(rows)
    for j, sector in enumerate(sectors):
        assert_disk(sector)
        (contour,) = boundary_cycles(sector)
        assert len(contour) == 4
        keys = triangle_keys(sector)
        rows = [
            tuple(f"X{j}" if name == "W" else name for name in row)
            if "W" in row and frozenset(name for name in row if name != "W") in keys
            else row
            for row in rows
        ]
        rows.extend(("W", f"X{j}", a, b) for a, b in cycle_edges(contour))
    tri, _ = native(rows)
    assert tri.isBall() and tri.size() == before_splits + 4 * len(arcs)
    assert boundary(tri, rows) == old_boundary
    for j in range(1, len(arcs)):
        rows = merge_owners(tri, rows, "X0", f"X{j}")
        assert tri.isValid() and tri.isBall()
        assert boundary(tri, rows) == old_boundary
    expected_outer = []
    expected_inner = []
    for j, (a, b) in enumerate(arcs):
        expected_outer += rim[a : b + 1] + ["W"]
        expected_inner += ["O", rim[a], f"k{j}", rim[b]]
    assert cycle_equal(edge_word(tri, rows, "O", "X0"), expected_outer)
    assert cycle_equal(edge_word(tri, rows, "W", "X0"), expected_inner)
    rows = separator_flips(tri, rows, len(arcs))
    assert tri.isValid() and tri.isBall()
    assert boundary(tri, rows) == old_boundary
    assert (
        Counter(
            tuple(sorted(row))
            for row in rows
            if "H" in row or any(name.startswith("R") for name in row)
        )
        == red_rows
    )
    outer = [name for name in expected_outer if name != "W"]
    inner = [name for name in expected_inner if name != "O"]
    assert cycle_equal(edge_word(tri, rows, "O", "X0"), outer)
    assert cycle_equal(edge_word(tri, rows, "W", "X0"), inner)
    link = [tuple(name for name in row if name != "X0") for row in rows if "X0" in row]
    assert_sphere(link)
    lower = [face for face in link if "O" in face]
    upper = [face for face in link if "O" not in face]
    assert triangle_keys(lower) == triangle_keys(fan(outer, "O"))
    assert_disk(upper)
    star, _ = native([row for row in rows if "X0" in row])
    assert star.isBall()
    length = sum(b - a for a, b in arcs)
    assert len(lower) == length + len(arcs)
    assert len(upper) == length + 5 * len(arcs)
    assert tri.size() == before_splits + 5 * len(arcs)
    # After the separator flips, the entire named table again has no ambiguous
    # equal-name triangular faces.  Check its face maps against the native one.
    rebuilt, _ = native(rows)
    assert rebuilt.isoSig() == tri.isoSig()
    for i, tet in enumerate(tri.tetrahedra()):
        for face in range(4):
            other, new_other = (
                tet.adjacentTetrahedron(face),
                rebuilt.tetrahedron(i).adjacentTetrahedron(face),
            )
            assert (None if other is None else other.index()) == (
                None if new_other is None else new_other.index()
            )
            if other is not None:
                assert tet.adjacentGluing(face) == rebuilt.tetrahedron(
                    i
                ).adjacentGluing(face)

    # Actual arbitrary-upper blue-child insertion.  The new child has lower
    # O*C_B and a nonfan upper disk, including a private upper interior point.
    child_upper = fan(outer, "BlueHub")
    old = child_upper.pop(0)
    child_upper.extend(("BlueTop", a, b) for a, b in cycle_edges(list(old)))
    assert_disk(child_upper)
    child_rows = [("BlueInterior",) + face for face in lower + child_upper]
    child, _ = native(child_rows)
    assert child.isBall()
    bridge_rows = [("Bridge",) + face for face in upper + child_upper]
    bridge, _ = native(bridge_rows)
    assert bridge.isBall()
    replacement_rows = child_rows + bridge_rows
    replacement, _ = native(replacement_rows)
    assert replacement.isBall()
    old_star_rows = [row for row in rows if "X0" in row]
    old_star, _ = native(old_star_rows)
    assert boundary(replacement, replacement_rows) == boundary(old_star, old_star_rows)
    final_rows = [row for row in rows if "X0" not in row] + replacement_rows
    final, _ = native(final_rows)
    assert final.isBall() and boundary(final, final_rows) == old_boundary
    assert (
        Counter(
            tuple(sorted(row))
            for row in final_rows
            if "H" in row or any(name.startswith("R") for name in row)
        )
        == red_rows
    )
    interior_upper = len(set().union(*map(set, child_upper)) - set(outer))
    assert len(child_upper) == len(outer) - 2 + 2 * interior_upper
    delta = final.size() - tri.size()
    assert delta == child.size() - 2 + 2 * interior_upper
    red_child_size = sum(red_rows.values())
    assert final.size() == (
        red_child_size
        + child.size()
        + m
        + length
        + 7 * len(arcs)
        - 2
        + 2 * interior_upper
    )
    # The upper blue remainder has private-hub ready tiles.  The lower red
    # remainder is only protected edge-star stock: O is shared and the closing
    # lateral triangle abuts the opaque blue child, so no ready reset is tested.
    # Blue shield hubs are private: their entire Bridge--B_i stars are literal.
    for j, (a, b) in enumerate(arcs):
        check_daughter(
            final, final_rows, f"B{j}", rim[a : b + 1] + [f"k{j}"], backing="Bridge"
        )
    # Different red gaps have different physical WO edges with equal endpoints.
    # Check each full star independently, including every old lower triangle.
    red_edge_stars = []
    for j, (_, b) in enumerate(arcs):
        a_next = arcs[(j + 1) % len(arcs)][0]
        gap = rim[b : a_next + 1] if b < a_next else rim[b:] + rim[: a_next + 1]
        expected = Counter(frozenset(("O", "W", a, b)) for a, b in cycle_edges(gap))
        matches = []
        for edge in edges_named(final, final_rows, "O", "W"):
            actual = Counter(
                frozenset(final_rows[em.simplex().index()]) for em in edge.embeddings()
            )
            if actual == expected:
                matches.append(edge)
        (edge,) = matches
        assert not edge.isBoundary() and edge.degree() == len(gap)
        support = [final_rows[em.simplex().index()] for em in edge.embeddings()]
        edge_star, _ = native(support)
        assert edge_star.isBall()
        red_edge_stars.append(edge.degree())
    # A fixed outside cone closes the literal frontier to a native S^3.  This
    # checks the replacement in an ambient sphere without altering that cone.
    outside = [("Outside",) + names for names in old_boundary.elements()]
    closed, _ = native(final_rows + outside)
    assert closed.isClosed() and closed.isValid()
    simplified = R.Triangulation3(closed)
    simplified.simplify()
    assert simplified.isSphere()
    return {
        "rim": m,
        "blue_runs": len(arcs),
        "blue_length": length,
        "opaque_red": opaque,
        "nonfan_red": nonfan_red,
        "initial_tetrahedra": before_splits,
        "final_tetrahedra": tri.size(),
        "blue_star_tetrahedra": star.size(),
        "lower_fan": len(lower),
        "arbitrary_upper_disk": len(upper),
        "boundary_preserved": True,
        "red_cells_preserved": True,
        "arbitrary_blue_child": child.size(),
        "opaque_red_child": red_child_size,
        "blue_upper_interior_vertices": interior_upper,
        "red_upper_interior_vertices": red_upper_interior,
        "parent_upper_interior_vertices": parent_upper_interior,
        "insertion_delta": delta,
        "red_edge_star_sizes": red_edge_stars,
        "blue_ready_tiles": len(arcs),
        "closed_sphere_tetrahedra": closed.size(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", help="Optional JSON result path")
    args = parser.parse_args()
    cases = [
        (9, [(1, 5)], True, True),
        (12, [(1, 3), (7, 9)], False),
        (12, [(1, 3), (7, 9)], True),
        (24, [(1, 5), (9, 11), (16, 20)], True),
        (24, [(1, 5), (9, 11), (16, 20)], True, True),
    ]
    result = {
        "status": "PASS",
        "scope": "relative private-sector owner operation",
        "recursive_cost_bound": False,
        "fixtures": [fixture(*case) for case in cases],
    }
    text = json.dumps(result, indent=2)
    print(text)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as out:
            out.write(text + "\n")


if __name__ == "__main__":
    main()
