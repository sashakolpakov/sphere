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
    central = ("back L", "back R", chain[0])
    inside = [(chain[0], a, b) for a, b in pairwise([*chain[1:], "back R"])]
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
    if old_parallel:
        assert any(len(endpoints(e)) == 1 and e.degree() == 3 for e in tri.edges())


if __name__ == "__main__":
    for length in (1, 3, 5):
        check(length, False)
    check(1, True)
    print(
        "Both physical collapses verified in four balls, including a surviving pole loop"
    )
