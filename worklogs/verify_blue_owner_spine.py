"""Recover the pure blue join and its extra owner cells from the native face table."""
from collections import defaultdict
import json

import regina as R

from iterated_owner_resets import Carrier, vertex
from one_sided_hub_refunds import write


def audit_blue(carrier):
    tri = carrier.tri
    red = {vertex(carrier.v)} | {vertex(corner) for corner in carrier.hubs}
    n = len(carrier.owners)
    native = {}
    for tet in tri.tetrahedra():
        fields = tet.description().split('|')
        if fields[0] == 'native':
            for i, name in enumerate(fields[1:]):
                native[name] = tet.vertex(i).index()
    a, h, b = (native[x] for x in 'aHb')
    pure = []
    for d, faces in enumerate((tri.vertices(), tri.edges(), tri.triangles(), tri.tetrahedra())):
        def names(f):
            return {f.vertex(i).index() for i in range(d+1)} if d else {f.index()}
        pure.append({f.index(): f for f in faces if f.component().size() > 2 and not names(f) & red})
    tets = pure[3]
    join_edges = {tet.edge(i).index() for tet in tets.values() for i in range(6)}
    join_faces = {tet.triangle(i).index() for tet in tets.values() for i in range(4)}
    m = 3*n + 1
    assert (len(tets), len(join_faces), len(join_edges)) == (2*m, 5*m, 4*m+2)
    rim = {a: defaultdict(set), b: defaultdict(set)}
    tips = {}
    for tet in tets.values():
        verts = [tet.vertex(i).index() for i in range(4)]
        tip, = {a, b} & set(verts)
        assert verts.count(h) == verts.count(tip) == 1
        i = verts.index(h)
        directions = []
        for j, v in enumerate(verts):
            if j != i and v != tip:
                direction = tet.edge(R.Edge3.edgeNumber[i][j]).index()
                tips[direction] = v
                directions.append(direction)
        x, y = directions
        rim[tip][x].add(y)
        rim[tip][y].add(x)
    assert rim[a] == rim[b] and len(rim[a]) == m and all(len(s) == 2 for s in rim[a].values())
    # g0,g1 always retain their original H-side tetrahedron, even for
    # adjacent identified owners. Its distinct radial edges orient the cycle.
    g01 = next(t for t in tets.values() if t.description() == 'native|a|H|g0|g1')
    walk = [g01.edge(R.Edge3.edgeNumber[1][j]).index() for j in (2, 3)]
    while len(walk) < m:
        nxt, = rim[a][walk[-1]] - {walk[-2]}
        assert nxt not in walk
        walk.append(nxt)
    assert walk[0] in rim[a][walk[-1]]
    for i in range(n):
        assert tips[walk[i]] == vertex(carrier.owners[i])
    target = {}
    spent = {i: vertex(c) for i, j, c in carrier.records}
    for i in range(n):
        actual = tips[walk[n+1+2*(n-i-1)]]
        assert actual == (spent[i] if i in spent else native['w'+str(i)])
        target[i] = actual

    triangles = {f for f in pure[2] if f not in join_faces}
    extras = set(pure[1]) - join_edges
    by_vertices = defaultdict(list)
    for idx in triangles:
        f = pure[2][idx]
        by_vertices[frozenset(f.vertex(i).index() for i in range(3))].append(f)
    # Follow the relative elementary collapses prescribed by the chart. Only
    # the extra triangles have to be searched for a free edge at this point.
    def remove(names, wanted):
        candidates = by_vertices[frozenset(names)]
        eligible = []
        for f in candidates:
            if f.index() not in triangles:
                continue
            for i in range(3):
                e = f.edge(i)
                if e.index() in extras and {e.vertex(j).index() for j in range(2)} == set(wanted):
                    count = sum(sum(pure[2][c].edge(j).index() == e.index() for j in range(3))
                                for c in triangles)
                    if count == 1:
                        eligible.append((f.index(), e.index()))
        assert eligible
        face, edge = min(eligible)
        triangles.remove(face)
        extras.remove(edge)
    expected = []
    for i, (cells, labels) in carrier.seeds.items():
        g = vertex(carrier.owners[i])
        x = cells['R'].vertex(labels['R'].index('X')).index()
        remove((b,x,target[i]), (x,target[i]))
        expected.extend([(g,x),(x,b)])
    for i, j, c in carrier.records:
        center, g, w = vertex(c), vertex(carrier.owners[i]), target[j]
        pair = by_vertices[frozenset((center,a,g))]
        assert len(pair) == 2
        assert sorted(sum(f.edge(z).index() in join_edges for z in range(3)) for f in pair) == [1,2]
        for _ in range(2):
            remove((center,a,g),(center,g))
        remove((center,a,w),(center,a))
        remove((center,b,w),(center,b))
        expected.append((center,w))
    # The two blue edges in each native red-edge link are exactly the
    # first and second M-g sides. Only the second is on the transverse band.
    pole = vertex(carrier.v)
    fixed = {}
    expected_tips = {frozenset((vertex(c), vertex(carrier.owners[i]))) for i,j,c in carrier.records}
    for e in tri.edges():
        if e.vertex(0).index() != pole or e.vertex(1).index() != pole:
            continue
        opposite, tips_at_loop = set(), set()
        for emb in e.embeddings():
            tet, frame = emb.simplex(), emb.vertices()
            opposite.add(tet.edge(R.Edge3.edgeNumber[frame[2]][frame[3]]).index())
            tips_at_loop.update(tet.vertex(j).index() for j in (frame[2],frame[3]))
        if frozenset(tips_at_loop) in expected_tips:
            assert e.degree() == len(opposite) == len(tips_at_loop) == 2
            assert frozenset(tips_at_loop) not in fixed
            fixed[frozenset(tips_at_loop)] = opposite
    for i,j,c in carrier.records:
        center, g = vertex(c), vertex(carrier.owners[i])
        pair = by_vertices[frozenset((center,a,g))]
        mg = {f.edge(z).index() for f in pair for z in range(3)
              if {f.edge(z).vertex(h).index() for h in range(2)} == {center,g}}
        assert mg == fixed[frozenset((center,g))]
    assert not triangles
    actual = [sorted(pure[1][idx].vertex(j).index() for j in range(2)) for idx in extras]
    assert sorted(actual) == sorted(sorted(v) for v in expected)
    rank = 1 - len(pure[0]) + (m+2) + len(extras)
    assert rank == n
    return dict(f_vector=[len(q) for q in pure], rank=rank)


def check(order=(0,3,1,2,4)):
    k = len(order)
    carrier = Carrier.initial(2*k)
    tree = set()
    report = [audit_blue(carrier)]
    targets = [k + x for x in order]
    for i, target in enumerate(targets):
        carrier, tree, *_ = write(carrier, tree, i, target, list(range(i+1,k)), targets[i+1:])
        report.append(audit_blue(carrier))
    return report


if __name__ == '__main__':
    print(json.dumps(check(), indent=2))
