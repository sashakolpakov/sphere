"""Compare compact cell incidences and close three printed paths in the selected quadrilateral fixture."""
import gzip
import json
from collections import defaultdict
from itertools import combinations, pairwise
from pathlib import Path

from regina import engine as R
from verify_native_permutation_path_fillings import cap


def vertex(table, flag):
    cell, corner = flag
    return table.tetrahedron(cell).vertex(corner).index()


def read_fixture():
    path = Path(__file__).with_name('fixtures') / 'selected-quadrilateral-endpoint-identifications.json.gz'
    with gzip.open(path, 'rt') as file:
        return json.load(file)


def match_packet(old, new, mapping, source, target):
    """Continue the common tetrahedron labels from each previously identified boundary facet."""
    source, target = set(source), set(target)
    inverse = {j: i for i, (j, _) in mapping.items()}
    pending = []
    for i in source:
        tet = old.tetrahedron(i)
        for f in range(4):
            k = tet.adjacentTetrahedron(f).index()
            if k not in mapping:
                continue
            neighbour, corner_map = mapping[k]
            permutation = tet.adjacentGluing(f)
            incoming = corner_map[permutation[f]]
            other = new.tetrahedron(neighbour)
            j = other.adjacentTetrahedron(incoming).index()
            if j in target:
                gluing = other.adjacentGluing(incoming)
                pending.append((i, j, tuple(gluing[corner_map[permutation[x]]] for x in range(4))))
    while pending:
        i, j, corners = pending.pop()
        if i in mapping:
            assert mapping[i] == (j, corners)
            continue
        assert j not in inverse
        mapping[i] = j, corners
        inverse[j] = i
        a, b = old.tetrahedron(i), new.tetrahedron(j)
        for f in range(4):
            k = a.adjacentTetrahedron(f).index()
            other = b.adjacentTetrahedron(corners[f]).index()
            if k in source and other in target:
                left = a.adjacentGluing(f).inverse()
                right = b.adjacentGluing(corners[f])
                pending.append((k, other, tuple(right[corners[left[x]]] for x in range(4))))
    assert all(i in mapping for i in source)
    assert {mapping[i][0] for i in source} == target


def free_triangle(table, pole, cell, a, b, c):
    """Check the no-pole triangle [a,b,c] and its sole free edge [a,b]."""
    tet = table.tetrahedron(cell)
    edge = tet.edge(a, b)
    face = tet.triangle(next(x for x in range(4) if x not in (a, b, c)))
    cofaces = set()
    for em in edge.embeddings():
        simplex, vertices = em.simplex(), em.vertices()
        for x in (2, 3):
            f = simplex.triangle(vertices[x])
            if all(f.vertex(j).index() != pole for j in range(3)):
                cofaces.add(f.index())
    assert cofaces == {face.index()}
    assert all(any(em.simplex().vertex(j).index() == pole for j in range(4)) for em in face)
    return edge.index(), face.index()


def simplices(table, pole):
    return [{s.index() for s in (table.tetrahedra() if d == 3 else table.faces(d)) if all(
        (s.index() if d == 0 else s.vertex(i).index()) != pole for i in range(d+1))}
        for d in range(4)]


def compare_cells(data, old, new):
    old_pole, new_pole = vertex(old, data['qa']), vertex(new, data['qb'])
    for table, pole in ((old, old_pole), (new, new_pole)):
        assert all(sum(t.vertex(j).index() == pole for j in range(4)) <= 1 for t in table.tetrahedra())
    old_cells, new_cells = simplices(old, old_pole), simplices(new, new_pole)
    mapping = {i: (i, (0, 1, 2, 3)) for i in range(data['initial'])}
    old_starts = [a for _, _, a in data['old']] + [old.size()]
    new_starts = [a for _, _, a in data['new']] + [new.size()]
    for n, ((kind, job, i), (kind2, job2, j)) in enumerate(zip(data['old'], data['new'])):
        assert (kind, job) == (kind2, job2)
        a, b = old_starts[n+1], new_starts[n+1]
        if kind == 'f' and job % 2 == 0:
            assert a-i == 28 and b-j == 30
            e, f = free_triangle(new, new_pole, j, 2, 3, 0)
            assert new.tetrahedron(j).triangle(1) == new.tetrahedron(j+1).triangle(1)
            new_cells[1].remove(e)
            new_cells[2].remove(f)
            for offset in (12, 26):
                sot, snt = i + offset, j + 2 + offset
                assert old.tetrahedron(sot).triangle(0) == old.tetrahedron(sot+1).triangle(0)
                assert new.tetrahedron(snt).triangle(1) == new.tetrahedron(snt+1).triangle(1)
                e, f = free_triangle(old, old_pole, sot, 1, 2, 3)
                old_cells[1].remove(e)
                old_cells[2].remove(f)
                leaf = old.tetrahedron(sot).vertex(2)
                stem = old.tetrahedron(sot).edge(2, 3)
                incident = {edge.index() for edge in old.edges() if edge.index() in old_cells[1]
                            and leaf in (edge.vertex(0), edge.vertex(1))}
                assert incident == {stem.index()} and stem.vertex(0) != stem.vertex(1)
                old_cells[0].remove(leaf.index())
                old_cells[1].remove(stem.index())
                e, f = free_triangle(new, new_pole, snt, 0, 2, 3)
                new_cells[1].remove(e)
                new_cells[2].remove(f)
            olds = [k for k in range(i, a) if (k-i) % 14 < 12]
            news = [k for k in range(j+2, b) if (k-j-2) % 14 < 12]
        else:
            olds, news = range(i, a), range(j, b)
        match_packet(old, new, mapping, olds, news)

    def face(tet, local):
        d = len(local) - 1
        if d == 0:
            return tet.vertex(local[0]).index(), (local[0],)
        if d == 1:
            number = R.Edge3.edgeNumber[local[0]][local[1]]
        elif d == 2:
            number, = set(range(4)) - set(local)
        else:
            return tet.index(), (0, 1, 2, 3)
        p = tet.faceMapping(d, number)
        return tet.face(d, number).index(), tuple(p[x] for x in range(d+1))

    lifts = {}
    for d in range(4):
        forward, backward = {}, defaultdict(set)
        for i, (j, perm) in mapping.items():
            ta, tb = old.tetrahedron(i), new.tetrahedron(j)
            for corners in combinations(range(4), d+1):
                s, left = face(ta, corners)
                dest, right = face(tb, tuple(perm[x] for x in corners))
                assert (s in old_cells[d]) == (dest in new_cells[d])
                if s not in old_cells[d]:
                    continue
                corner_map = tuple(right.index(perm[x]) for x in left)
                assert forward.setdefault(s, (dest, corner_map)) == (dest, corner_map)
                backward[dest].add(s)
                if d == 1:
                    for x in corners:
                        old_end = ta.vertex(x).index()
                        new_end = tb.vertex(perm[x]).index()
                        lifts.setdefault((dest, new_end), set()).add(old_end)
        assert set(forward) == old_cells[d] and set(backward) == new_cells[d]
        if d:
            assert all(len(v) == 1 for v in backward.values())
        else:
            merged = [frozenset(v) for v in backward.values() if len(v) > 1]
    assert len(merged) == 3 and all(len(fibre) == 2 for fibre in merged)
    return merged, lifts, [len(a) for a in new_cells]


def verify():
    data = read_fixture()
    old, new = (R.Triangulation3.tightDecoding(data[k]) for k in ('ordinary', 'quad'))
    assert old.isValid() and old.isClosed() and old.isOrientable()
    sphere = R.Triangulation3(old)
    sphere.simplify()
    assert sphere.isSphere()
    pole = vertex(new, data['qb'])
    assert new.isValid() and new.isOrientable() and new.isConnected()
    assert [(v.index(), v.linkEulerChar()) for v in new.vertices() if v.isIdeal()] == [(pole, -4)]
    fibres, lifts, counts = compare_cells(data, old, new)

    words = []
    for cycle, (_, job, start) in zip(data['slopes'], (e for e in data['new'] if e[0] == 'f' and e[1] % 2 == 0)):
        base = new.tetrahedron(start)
        print_end = base.vertex(0).index()
        (c1, _, (q1, u1, h1)), (cm, _, (qm, hm, km)), (c2, _, (q2, k2, u2)) = cycle
        first, middle, last = (new.tetrahedron(k) for k in (c1, cm, c2))
        assert [t.vertex(q).index() for t, q in ((first, q1), (middle, qm), (last, q2))] == [pole]*3
        assert first.vertex(u1) == last.vertex(u2)
        hs = [middle.vertex(hm).index(), middle.vertex(km).index()]
        assert [first.vertex(h1).index(), last.vertex(k2).index()] == hs
        assert middle.edge(hm, km) == base.edge(2, 3)
        endpoints = [next(x for x in (2, 3) if base.vertex(x).index() == h) for h in hs]
        rays = [(first.edge(u1, h1), first.vertex(u1).index()),
                (base.edge(0, endpoints[0]), print_end), (base.edge(0, endpoints[1]), print_end),
                (last.edge(k2, u2), last.vertex(u2).index())]
        sectors = []
        for edge, u in rays:
            sector, = lifts[edge.index(), u]
            sectors.append(sector)
        assert sectors[0] == sectors[-1]
        words.append(frozenset(sectors[1:3]))
    assert sorted(map(sorted, words)) == sorted(map(sorted, fibres))

    # Sequential true-ray tests in cap() check that each remaining slope is available.
    for number, cycle in enumerate(data['slopes'], 1):
        cap(new, cycle, False, False)
        assert vertex(new, data['qb']) == new.tetrahedron(cycle[0][0]).vertex(cycle[0][2][0]).index()
        assert new.vertex(vertex(new, data['qb'])).linkEulerChar() == -4 + 2*number
        assert new.isValid() and new.isOrientable() and new.isConnected()
    assert new.isClosed()
    check = R.Triangulation3(new)
    check.simplify()
    assert check.isSphere()

    remote = [vertex(new, k) for k in data['remote']]
    paths = [(remote[2*i], vertex(new, left), vertex(new, right), remote[2*i+1])
             for i, (left, right) in enumerate(data['h_edge'])]
    all_nodes = {x for path in paths for x in path}
    assert len(all_nodes) == 4*len(paths)
    edges = {frozenset(e.vertex(i).index() for i in (0, 1)) for e in new.edges()}
    assert all(frozenset(pair) in edges for path in paths for pair in pairwise(path))
    rails = [new.tetrahedron(c).edge(0, 1) for c, _ in data['remote']]
    assert all(edge == rails[0] for edge in rails)
    labelled = {c: k for k, (c, _) in enumerate(data['remote'])}
    word = [labelled[e.simplex().index()] for e in rails[0] if e.simplex().index() in labelled]
    expected = sorted(range(len(remote)), key=data['order'].__getitem__)
    assert any(expected == w[i:] + w[:i] for w in (word, word[::-1]) for i in range(len(w)))
    print(f'Reduced cell counts {counts}. Identified vertex pairs {sorted(map(sorted, fibres))}.')
    print(f'All three tree generators killed; {new.size()} tetrahedra, sphere, three marked paths.')


if __name__ == '__main__':
    verify()
