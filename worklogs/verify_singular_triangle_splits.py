"""Exhaust the matched three-edge face cuts on small Regina sphere tables."""

import argparse
from collections import Counter, defaultdict
from itertools import combinations, permutations

from regina import engine as R


def face_data(tet, facet):
    """Return the unoriented word and its unique local parameter frame."""
    vertices = [v for v in range(4) if v != facet]
    choices = []
    for order in permutations(vertices):
        word = []
        for u, v in zip(order, order[1:] + order[:1]):
            local = R.Edge3.edgeNumber[u][v]
            edge = tet.edge(local).index() + 1
            word.append(edge if tet.edgeMapping(local)[0] == u else -edge)
        if len(set(map(abs, word))) != 3:
            return None
        choices.append((tuple(word), order))
    word, order = min(choices)
    return word, R.Perm4(*order, facet)


def one_bank(emb):
    tet = emb.simplex()
    facet = emb.vertices()[3]
    word, frame = face_data(tet, facet)
    return tet.index(), facet, word, frame


def check_contracted_cactus(tri):
    parent = list(range(tri.size()))

    def root(vertex):
        while vertex != parent[vertex]:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    survivors = defaultdict(list)
    for face in tri.triangles():
        ends = [e.simplex().index() for e in face.embeddings()]
        names = Counter(face.edge(i).index() for i in range(3))
        if len(names) == 3:
            parent[root(ends[0])] = root(ends[1])
        else:
            odd, = (edge for edge, multiplicity in names.items() if multiplicity % 2)
            survivors[odd].append(ends)
    vertices = {root(i) for i in range(tri.size())}
    edges = sum(map(len, survivors.values()))
    assert len(survivors) == edges - len(vertices) + 1
    for support in survivors.values():
        neighbours = defaultdict(list)
        for a, b in support:
            x, y = root(a), root(b)
            neighbours[x].append(y)
            neighbours[y].append(x)
        assert all(len(neighbourhood) == 2 for neighbourhood in neighbours.values())
        seen = set()
        todo = [next(iter(neighbours))]
        while todo:
            v = todo.pop()
            if v not in seen:
                seen.add(v)
                todo.extend(neighbours[v])
        assert len(seen) == len(neighbours)


def check_pair(table, first, second, is_spherical):
    tri = R.Triangulation3(table)
    banks = []
    for face_id in (first, second):
        face = tri.triangle(face_id)
        banks.append([one_bank(e) for e in face.embeddings()])
    for pair in banks:
        i, f, _, _ = pair[0]
        tri.tetrahedron(i).unjoin(f)
    assert tri.countComponents() == 2
    if not is_spherical:
        pieces = tri.triangulateComponents()
        assert all(p.isValid() and p.countBoundaryComponents() == 1 and
                   p.boundaryComponent(0).eulerChar() == 0 for p in pieces)
        assert any(p.isSolidTorus() for p in pieces)
        return
    pieces = defaultdict(list)
    for pair in banks:
        for i, f, word, frame in pair:
            pieces[tri.tetrahedron(i).component().index()].append((i, f, word, frame))
    for pair in pieces.values():
        (a, fa, wa, pa), (b, fb, wb, pb) = pair
        assert wa == wb
        tri.tetrahedron(a).join(fa, tri.tetrahedron(b), pb * pa.inverse())
    assert tri.isValid() and tri.isClosed() and tri.countComponents() == 2
    assert tri.countVertices() == table.countVertices() + 3
    assert tri.countEdges() == table.countEdges() + 3
    assert all(p.isSphere() for p in tri.triangulateComponents())
    for pair in pieces.values():
        a, fa, _, _ = pair[0]
        tri.tetrahedron(a).unjoin(fa)
    for pair in banks:
        (a, fa, _, pa), (b, fb, _, pb) = pair
        tri.tetrahedron(a).join(fa, tri.tetrahedron(b), pb * pa.inverse())
    assert tri.isoSig() == table.isoSig()


def census(maximum):
    counts = Counter()
    for n in range(1, maximum + 1):
        def pairing(faces, autos):
            def gluing(perms):
                tri = perms.triangulate()
                if not tri.isSphere():
                    return
                counts['spheres'] += 1
                check_contracted_cactus(tri)
                groups = defaultdict(list)
                for face in tri.triangles():
                    emb = face.front()
                    data = face_data(emb.simplex(), emb.vertices()[3])
                    if data is not None:
                        word, _ = data
                        groups[tuple(sorted(map(abs, word)))].append((face.index(), word))
                for faces_on_edges in groups.values():
                    for (a, w), (b, v) in combinations(faces_on_edges, 2):
                        check_pair(tri, a, b, w == v)
                        kind = 'sphere_cuts' if w == v else 'torus_cuts'
                        counts[kind] += 1
                        if tri.countVertices() == 1:
                            counts['one_vertex_' + kind] += 1
            R.GluingPermSearcher3.findAllPerms(
                faces, autos, True, True, R.Flags_CensusPurge(), gluing)
        R.FacetPairing3.findAllPairings(n, R.BoolSet(False), 0, pairing)
    return counts


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--through', type=int, default=5)
    args = parser.parse_args()
    counts = census(args.through)
    if args.through == 5:
        assert counts == dict(spheres=2141, sphere_cuts=249, one_vertex_sphere_cuts=136,
                              torus_cuts=541, one_vertex_torus_cuts=464)
    print(dict(counts))
