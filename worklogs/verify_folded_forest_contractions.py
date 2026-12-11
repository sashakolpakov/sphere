"""Resolve both incidence-graph cycles and collapse full material trees in S^3."""

from collections import defaultdict
from itertools import combinations

from verify_local_meridian_fan_edits import R, join


def folded_sphere(length, height):
    # The boundary of C*P folds across its equator by reflection of C onto a path.
    width = 2 * length
    tri = R.Triangulation3()
    row = [[tri.newTetrahedron() for _ in range(width)] for _ in range(height)]
    for j in range(height):
        for i in range(width):
            row[j][i].join(2, row[j][(i + 1) % width], R.Perm4(2, 3))
            if j:
                row[j][i].join(1, row[j - 1][i], R.Perm4(0, 1))
    for j, facet in [(0, 1), (height - 1, 0)]:
        for i in range(length):
            row[j][i].join(facet, row[j][width - i - 1], R.Perm4(2, 3))
    assert tri.isValid() and tri.isSphere()
    red = {t.vertex(i).index() for t in tri.tetrahedra() for i in (2, 3)}
    forest = {t.edge(5).index() for t in tri.tetrahedra()}
    assert len(red) == length + 1 and len(forest) == length
    return tri, red, forest


def cycle_breakers(arcs):
    parent = {}

    def root(a):
        parent.setdefault(a, a)
        while a != parent[a]:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    omitted = set()
    for label, a, b in arcs:
        x, y = root(a), root(b)
        if x == y:
            omitted.add(label)
        else:
            parent[x] = y
    return omitted


def defects(tri, forest):
    bigons = []
    pillows = []
    for face in tri.triangles():
        edges = [face.edge(i).index() for i in range(3)]
        if forest.intersection(edges):
            a, b = [e for e in edges if e not in forest]
            bigons.append((face.index(), a, b))
    for tet in tri.tetrahedra():
        for i, j in combinations(range(4), 2):
            if tet.edge(R.Edge3.edgeNumber[i][j]).index() in forest:
                pillows.append((tet.index(), tet.triangle(i).index(), tet.triangle(j).index()))
    return cycle_breakers(bigons), cycle_breakers(pillows)


def refine(tri, red, forest, face_cuts, tet_cuts, *, edge_map=None, records=None):
    """Cone selected chambers and stellarly split selected original faces."""
    result = R.Triangulation3()
    outer = {}
    next_red = set()
    next_forest = set()
    witnesses = []
    for tet in tri.tetrahedra():
        cuts = {i for i in range(4) if tet.triangle(i).index() in face_cuts}
        if cuts or tet.index() in tet_cuts:
            cells = []
            for i in range(4):
                a, b, c = [j for j in range(4) if j != i]
                if i in cuts:
                    cells.extend((4, 5 + i, u, v) for u, v in [(a, b), (b, c), (c, a)])
                else:
                    cells.append((4, a, b, c))
        else:
            cells = [(0, 1, 2, 3)]
        sides = defaultdict(list)
        for cell in cells:
            t = result.newTetrahedron()
            witnesses.append((tet, t, cell))
            for f in range(4):
                sides[frozenset(cell[:f] + cell[f + 1 :])].append((t, cell, f))
        for vertices, faces in sides.items():
            if len(faces) == 2:
                join(*faces)
            else:
                assert len(faces) == 1 and 4 not in vertices
                (i,) = [j for j in range(4) if j not in vertices and all(
                    x < 4 or x == 5 + j for x in vertices
                )]
                outer[tet.index(), i, vertices] = faces[0]
    for (t, i, vertices), side in outer.items():
        old = tri.tetrahedron(t)
        g = old.adjacentGluing(i)
        other = old.adjacentTetrahedron(i).index()
        if (t, i) > (other, g[i]):
            continue
        transported_face = {x: g[x] if x < 4 else 5 + g[i] for x in vertices}
        mate = outer[other, g[i], frozenset(transported_face.values())]
        chamber, cell, f = side
        transported = [transported_face[x] if j != f else -1 for j, x in enumerate(cell)]
        join((chamber, transported, f), mate)
    assert result.isValid() and result.isSphere()
    for tet, t, cell in witnesses:
        for i, v in enumerate(cell):
            if v < 4 and tet.vertex(v).index() in red:
                next_red.add(t.vertex(i).index())
        for i, j in combinations(range(4), 2):
            a, b = cell[i], cell[j]
            if max(a, b) < 4:
                old = tet.edge(R.Edge3.edgeNumber[a][b]).index()
                new = t.edge(R.Edge3.edgeNumber[i][j]).index()
                if old in forest:
                    next_forest.add(new)
                if edge_map is not None:
                    assert edge_map.setdefault(old, new) == new
    assert len(next_forest) == len(forest) and len(next_red) == len(red)
    if records is not None:
        records.extend(witnesses)
    return result, next_red, next_forest


def check(length, height):
    initial, red, forest = folded_sphere(length, height)
    bigons, pillows = defects(initial, forest)
    assert (len(bigons), len(pillows)) == (height - 1, height)
    tri, red, forest = refine(initial, red, forest, bigons, set())
    b_after, p_after = defects(tri, forest)
    assert not b_after
    tri, red, forest = refine(tri, red, forest, set(), p_after)
    assert defects(tri, forest) == (set(), set())
    for t in tri.tetrahedra():
        t.setDescription(str(t.index()))
    to_collapse = []
    for e in sorted(forest):
        emb = tri.edge(e).embedding(0)
        to_collapse.append((emb.tetrahedron().description(), emb.edge()))
    count = tri.size()
    for label, corner in reversed(to_collapse):
        t = next(t for t in tri.tetrahedra() if t.description() == label)
        e = t.edge(corner)
        count -= e.degree()
        assert tri.collapseEdge(e) and tri.size() == count
    assert tri.isValid() and tri.isSphere() and tri.size() <= 12 * height
    print(f"{length} edges, height {height}: {initial.size()} -> {tri.size()}, "
          f"initial cycle ranks {len(bigons)}, {len(pillows)}")


if __name__ == "__main__":
    for span, depth in ((2, 1), (3, 2), (7, 5), (18, 9), (41, 7)):
        check(span, depth)
