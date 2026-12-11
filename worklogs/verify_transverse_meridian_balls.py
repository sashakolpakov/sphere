"""Reassemble both solid tori from meridian sectors, keeping a specified cut curve."""

from collections import defaultdict
from itertools import pairwise

from verify_interleaved_two_hub_reset import R


def repeat_curve(w, h, start, step):
    points = [start]
    while True:
        x, y = points[-1]
        following = ((x + step[0]) % w, (y + step[1]) % h)
        if following == start:
            return points
        points.append(following)


def edges(points):
    return list(pairwise([*points, points[0]]))


def assemble(w, h, systems, cut, opened=False, meridians=False):
    """Each global ball carries the old surface triangles and two meridian fans."""
    triangulation = R.Triangulation3()
    mates = defaultdict(list)
    cut_vertices = set(cut) if opened else set()
    cut_edges = {frozenset(e) for e in edges(cut)} if opened else set()

    def tetrahedron(labels):
        return triangulation.newTetrahedron(), labels

    def face(key, tetra, opposite):
        mates[key].append((*tetra, opposite))

    def grid_vertex(x, y):
        return x % w, y % h

    for side, system in enumerate(systems):
        meridian = {frozenset(e): e for e in edges(system)}
        hits = sorted(i for i, v in enumerate(system) if v in cut_vertices)
        if opened:
            assert hits
        slit = set()
        if meridians:
            # Take one actual arc between consecutive hits; annular cuffs merge.
            finish = hits[1] if len(hits) > 1 else hits[0] + len(system)
            for i in range(hits[0], finish):
                slit.add(frozenset((system[i], system[(i + 1) % len(system)])))
        apex = ("apex", side)
        centre = ("midpoint", side)
        for x in range(w):
            for y in range(h):
                a, b, c, d = (
                    grid_vertex(x + dx, y + dy)
                    for dx, dy in ((0, 0), (1, 0), (1, 1), (0, 1))
                )
                for tri in ((a, b, c), (a, c, d)):
                    cell = tetrahedron([*tri, apex])
                    if len(systems) == 2:
                        face(("middle", tri), cell, 3)
                    for k in range(3):
                        u, v = tri[(k + 1) % 3], tri[(k + 2) % 3]
                        edge = frozenset((u, v))
                        if edge not in meridian:
                            if edge not in cut_edges:
                                face(("wall", side, edge), cell, k)
                            continue
                        bank = 1 if (u, v) == meridian[edge] else -1
                        cap = tetrahedron([u, v, centre, apex])
                        key = ("rim", side, edge, bank)
                        face(key, cell, k)
                        face(key, cap, 2)
                        for j, vertex in ((0, v), (1, u)):
                            if vertex not in cut_vertices:
                                face(("radial", side, bank, vertex), cap, j)
                        if edge not in slit:
                            face(("sector", side, edge), cap, 3)
    for pair in mates.values():
        (a, aa, f), (b, bb, g) = pair
        perm = [g if i == f else bb.index(v) for i, v in enumerate(aa)]
        a.join(f, b, R.Perm4(*perm))
    assert triangulation.isValid() and triangulation.isOrientable()
    return triangulation


def verify(w, h, red, blue, cut, torsion):
    assert not (set(red) & set(blue) & set(cut))
    for curve in (red, blue):
        assert assemble(w, h, [curve], cut).isSolidTorus()
        assert assemble(w, h, [curve], cut, opened=True).isSolidTorus()
        assert assemble(w, h, [curve], cut, opened=True, meridians=True).isBall()
    result = assemble(w, h, [red, blue], cut)
    assert result.isClosed() and result.isSphere() == (torsion == 1)
    homology = result.homology()
    assert homology.rank() == 0
    if torsion > 1:
        assert homology.countInvariantFactors() == 1
        assert homology.invariantFactor(0).longValue() == torsion
    else:
        assert homology.countInvariantFactors() == 0
    print(
        f"cut hits {len(set(red) & set(cut))} and {len(set(blue) & set(cut))}, "
        f"closed homology {homology}, sphere {result.isSphere()}"
    )


if __name__ == "__main__":
    w, h = 8, 6
    horizontal = repeat_curve(w, h, (0, 0), (1, 0))
    vertical = repeat_curve(w, h, (0, 0), (0, 1))
    diagonal = repeat_curve(w, h, (0, 1), (1, 1))
    verify(w, h, horizontal, vertical, diagonal, 1)
    verify(w, h, horizontal, diagonal, vertical, 4)
