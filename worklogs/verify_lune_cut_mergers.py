"""Test native lune promotion on small closed orientable tables in Regina."""

from collections import Counter
from itertools import combinations

from regina import engine as R


def cut_partitions(tri):
    incidences = [[] for _ in tri.tetrahedra()]
    for face in tri.triangles():
        a, b = (emb.simplex().index() for emb in face.embeddings())
        incidences[a].append((b, face.index()))
        incidences[b].append((a, face.index()))
    cuts = {}
    for pair in combinations(range(tri.countTriangles()), 2):
        stack, seen = [0], {0}
        while stack:
            for other, edge in incidences[stack.pop()]:
                if edge not in pair and other not in seen:
                    stack.append(other)
                    seen.add(other)
        if len(seen) < len(incidences):
            cuts[pair] = frozenset(seen)
    return cuts


def degree_donor(steps):
    tri = R.Triangulation3.fromIsoSig('eLPkbcdddacbff')
    gate = tri.triangle(0).front()
    target = tri.edge(0).front()
    for step in range(steps + 1):
        old = tri.size()
        edge = target.simplex().edge(target.face())
        assert edge.degree() == 3 + 2 * step and tri.countVertices() == 3
        port = gate.simplex().triangle(gate.face())
        assert len({port.vertex(i).index() for i in range(3)}) == 3
        assert edge in [port.edge(i) for i in range(3)] and not cut_partitions(tri)
        if step == steps:
            break
        if step == 0:
            faces, carrier = [tri.triangle(4), tri.triangle(5)], tri.edge(5)
        else:
            carrier = next(e for e in tri.edges() if e.degree() == 2 and
                           {x.simplex().index() for x in e.embeddings()} == {old-2, old-1})
            a = tri.tetrahedron(old-2)
            faces = [a.triangle(f) for f in range(4) if a.adjacentTetrahedron(f).index() == old-1]
        assert len(faces) == 2 and all(f != port for f in faces)
        assert edge != carrier and any(f.edge(i) == edge for f in faces for i in range(3))
        i, j = (next(i for i in range(3) if f.edge(i) == carrier) for f in faces)
        assert tri.move02(faces[0], i, faces[1], j)


def promote(tri):
    steps = 0
    vertices = tri.countVertices()
    partitions = cut_partitions(tri)
    while partitions:
        size = tri.size()
        f = min(min(pair) for pair in partitions)
        series = {other for pair in partitions if f in pair for other in pair}
        emb = list(tri.triangle(f).embeddings())
        u, v = (e.simplex().index() for e in emb)
        for corner in range(3):
            picks = []
            for e in emb:
                tet = e.simplex()
                other = e.vertices()[corner]
                face = tet.triangle(other)
                local = tet.triangleMapping(other).inverse()[e.face()]
                picks.append((face, local))
            (x, ix), (y, iy) = picks
            if x.index() not in series and y.index() not in series:
                break
        else:
            raise AssertionError('no carrier')
        assert x != y and x.edge(ix) == y.edge(iy)
        assert tri.move02(x, ix, y, iy)
        assert tri.isValid() and tri.countVertices() == vertices
        after = cut_partitions(tri)
        for shore in after.values():
            assert (u in shore) == (v in shore) == (size in shore) == (size+1 in shore)
            assert frozenset(i for i in shore if i < size) in partitions.values()
        partitions = after
        steps += 1
    return steps


def census(maximum):
    totals = Counter()
    for size in range(1, maximum + 1):
        def pairing(facets, automorphisms):
            def gluing(perms):
                tri = perms.triangulate()
                steps = promote(tri)
                assert steps <= size - 1
                totals['manifolds'] += 1
                totals['nonempty_promotions'] += bool(steps)
                totals['mergers'] += steps
            R.GluingPermSearcher3.findAllPerms(facets, automorphisms, True, True,
                                              R.Flags_CensusPurge(), gluing)
        R.FacetPairing3.findAllPairings(size, R.BoolSet(False), 0, pairing)
    return totals


if __name__ == '__main__':
    degree_donor(10)
    blocked = R.Triangulation3.fromIsoSig('cMcabbgdv')
    assert blocked.isSphere() and blocked.countVertices() == 1
    assert (0, 1) in cut_partitions(blocked)
    assert all(blocked.triangle(f).edge(i).index() == 0 for f in (0, 1) for i in range(3))
    totals = census(4)
    assert totals == dict(manifolds=628, nonempty_promotions=556, mergers=1195)
    print(dict(totals))
