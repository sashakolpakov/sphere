"""Perform both physical collapses of a backed meridian-bank merge in Regina."""

from collections import defaultdict
from itertools import pairwise

from verify_local_meridian_fan_edits import R, join


def ball(cells):
    tri = R.Triangulation3()
    sides = defaultdict(list)
    corner = {}
    for cell in cells:
        tetra = tri.newTetrahedron()
        tetra.setDescription(str(cell))
        for i, vertex in enumerate(cell):
            corner[vertex] = tetra, i
            sides[frozenset(cell[:i] + cell[i + 1 :])].append((tetra, cell, i))
    for ports in sides.values():
        if len(ports) == 2:
            join(*ports)
        else:
            assert len(ports) == 1
    assert tri.isValid() and tri.isOrientable() and tri.isBall()
    return tri, {a: tetra.vertex(i).index() for a, (tetra, i) in corner.items()}


def endpoints(edge):
    return {edge.vertex(i).index() for i in range(2)}


def check(count, old_parallel):
    chain = list(range(count))
    rim = ["front L", "back L", *chain, "back R", "front R"]
    outside = [(c, a, b, "outside") for c in ("c", "d") for a, b in pairwise(rim)]
    original = [("c", "d", a, b) for a, b in pairwise(rim)]
    ball(original + outside)
    ball([*original, ("c", "d", "front L", "front R"), *outside])

    front = ("front L", "front R", "back L")
    middle = ("front R", "back R", "back L")
    pivot = count // 2
    anchor = chain[pivot]
    central = ("back L", "back R", anchor)
    inside = [
        (anchor, a, b)
        for path in (["back L", *chain[:pivot]], [*chain[pivot + 1 :], "back R"])
        for a, b in pairwise(path)
    ]
    cells = [(c, *f) for c in ("c", "d") for f in [front, middle, central, *inside]]
    tri, vertex = ball(cells + outside)
    poles = {vertex["back L"], vertex["back R"]}
    assert all(not tri.vertex(v).isBoundary() for v in poles)
    if old_parallel:
        assert count == 1
        side = {vertex["c"], vertex[chain[0]], vertex["outside"]}
        (face,) = (
            f
            for f in tri.triangles()
            if {f.vertex(i).index() for i in range(3)} == side
        )
        assert tri.pachner(face)
    parallel = [e for e in tri.edges() if endpoints(e) == poles]
    assert sorted(e.degree() for e in parallel) == ([3, 4] if old_parallel else [4])
    (fold,) = (e for e in parallel if e.degree() == 4)
    front_pair = {vertex["front L"], vertex["front R"]}
    (seam,) = (e for e in tri.edges() if endpoints(e) == front_pair)
    port = seam.embedding(0)
    port.tetrahedron().setDescription("surviving front")
    local_edge = port.edge()
    assert tri.collapseEdge(fold) and tri.isBall()
    (survivor,) = (c for c in tri.tetrahedra() if c.description() == "surviving front")
    seam = survivor.edge(local_edge)
    assert seam.isBoundary() and seam.degree() == 2
    assert tri.collapseEdge(seam) and tri.isBall()
    if count >= 3:
        parents = [("back L", chain[0]), (chain[-1], "back R")]
        same = []
        for a, b in parents:
            cell = ("c", anchor, a, b)
            (tetra,) = (
                tet for tet in tri.tetrahedra() if tet.description() == str(cell)
            )
            pole = a if a == "back L" else b
            i = cell.index(pole)
            e = R.Edge3.edgeNumber[i][cell.index(anchor)]
            same.append(tetra.edge(e).index())
        assert same[0] == same[1]
    if old_parallel:
        assert any(len(endpoints(e)) == 1 and e.degree() == 3 for e in tri.edges())


if __name__ == "__main__":
    for length in (1, 3, 5):
        check(length, False)
    check(1, True)
    print(
        "Both physical collapses verified in four balls, including a surviving pole loop"
    )
