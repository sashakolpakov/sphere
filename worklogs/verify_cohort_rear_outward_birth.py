"""Simultaneous outward data edge and cohort core; AC rails unregistered."""
from verify_split_connector_temporal_graft import (
    initial, install_pages, switch_at, actual, physical_edge, exact, mark,
    two_lip_graft,
)
from verify_cohort_rear_replacement import new_rear
from verify_doubled_fan_pair_merger import replace_patch


def images(tri, rows, name):
    return {num[row.index(name)] for num, row in zip(actual(tri), rows) if name in row}


def put_rear(tri, rows, lr):
    l, r = lr
    n = actual(tri)
    coords = {}
    for key, name in (('B', 'land.work'),
                      ('b', 'land.spent'), ('l', l), ('r', r)):
        coords[key], = images(tri, rows, name)
    for key, name in (('u', 'U+'), ('v', 'U-')):
        candidates = [i for i, row in enumerate(rows) if name in row
                      and {coords['b'], coords['l'], coords['r']} <= set(n[i])]
        i, = candidates
        coords[key] = n[i][rows[i].index(name)]
    for key, side in (('A', 'u'), ('C', 'v')):
        i, = [i for i, row in enumerate(rows) if key in row
              and {coords[side], coords['l'], coords['r']} <= set(n[i])]
        coords[key] = n[i][rows[i].index(key)]
    assert len(set(coords.values())) == 8
    expected = [{coords[x] for x in (a, b, 'l', 'r')}
                for a, b in zip('Aubv', 'ubvC')]
    expected.append({coords[x] for x in ('B', 'b', 'l', 'r')})
    removed = {i for i, row in enumerate(n) if set(row) in expected}
    assert len(removed) == 6
    oldflags = {}
    for i in removed:
        if set(n[i]) != expected[-1]:
            continue
        f = n[i].index(coords['b'])
        outside = tri.tetrahedron(i).adjacentTetrahedron(f).index()
        assert outside not in removed
        sign, = [s for s in ('+', '-') if 'U' + s in rows[outside]]
        oldflags[i, f] = sign
    block, blockrows = new_rear()
    newflags = {(8, blockrows[8].index('A')): '+',
                (9, blockrows[9].index('C')): '-'}
    values = [[coords[x] for x in row] for row in blockrows]
    out, _, keep = two_lip_graft(tri, n, removed, block, values, oldflags, newflags)
    labels = dict(A='A', C='C', B='land.work', b='land.spent',
                  u='U+', v='U-', l=l, r=r)
    outrows = [rows[i] for i in keep] + [[labels[x] for x in row] for row in blockrows]
    assert out.isSphere() and out.size() == tri.size() + 6
    return out, outrows


def refit(tri, rows, inds, newcells, labels):
    out, _, repl = replace_patch(tri, actual(tri), inds, newcells)
    outrows = [row for i, row in enumerate(rows) if i not in inds]
    outrows += [[labels[x] for x in row] for row in newcells]
    assert out.isSphere()
    return out, outrows, repl


def outward(tri, rows, p, lr):
    l, r = lr
    s, w = p[1][-1], p[2][2]
    n = actual(tri)
    q, = images(tri, rows, 'event1.Q0')
    rc, = images(tri, rows, r)
    bc, = images(tri, rows, 'land.spent')
    sc, = {n[i][row.index(s)] for i, row in enumerate(rows)
           if {'B2', s, 'event1.Q1'} <= set(row)}
    candidates = {}
    for i, row in enumerate(n):
        if {bc, sc} <= set(row):
            e = physical_edge(tri, n, i, bc, sc)
            candidates[e.index()] = e
    edge, = [e for e in candidates.values() if e.degree() == 3]
    patch = [em.simplex().index() for em in edge.embeddings()]
    up, = {n[i][rows[i].index('U+')] for i in patch if 'U+' in rows[i]}
    cycle = {frozenset(n[em.simplex().index()][em.vertices()[j]] for j in (2, 3))
             for em in edge.embeddings()}
    assert cycle == {frozenset((up, q)), frozenset((up, rc)), frozenset((q, rc))}
    labels = {q: 'event1.Q1', rc: r, bc: 'B2', up: 'U+', sc: s}
    tri, rows, repl = refit(tri, rows, patch, [[q, rc, up, bc], [q, rc, up, sc]], labels)
    i = repl[0]
    other = tri.tetrahedron(i).adjacentTetrahedron(rows[i].index('event1.Q1')).index()
    assert 'A' in rows[other]
    n = actual(tri)
    q, rc, up, bc = n[i]
    a = n[other][rows[other].index('A')]
    labels = {q: 'event1.Q1', rc: r, bc: 'B2', up: 'U+', a: 'A'}
    tri, rows, repl = refit(tri, rows, [i, other],
        [[q, a, up, bc], [q, a, bc, rc], [q, a, rc, up]], labels)
    i = repl[-1]
    front = exact(rows, ('A', 'U+', r, w))
    axis = physical_edge(tri, rows, i, 'A', r)
    assert axis == physical_edge(tri, rows, front, 'A', r)
    ports = []
    for j in (i, front):
        face = tri.tetrahedron(j).triangle(rows[j].index('U+'))
        k, = [k for k, em in enumerate(axis.embeddings())
              if em.simplex().triangle(em.vertices()[3]) == face]
        ports.append(k)
    n = actual(tri)
    names = {n[j][rows[j].index(x)]: x for j, x in
             ((i, 'event1.Q1'), (i, 'A'), (i, r), (front, w))}
    size = tri.size()
    assert tri.zeroTwoMove(axis, *ports) and tri.isSphere()
    for j in range(size, tri.size()):
        rows.append([names[tri.tetrahedron(j).vertex(k).index()] for k in range(4)])
    return tri, rows, w


def birth():
    tri, rows, p = initial((6, 7, 8, 9, 10, 11))
    tri, rows = install_pages(tri, rows, p)
    tri, rows = switch_at(tri, rows, p, 1, marked=True, guard_at_right=True)
    lr = mark(tri, rows, p)
    original = tri.size()
    tri, rows = put_rear(tri, rows, lr)
    tri, rows, w = outward(tri, rows, p, lr)
    return tri, rows, p, lr, w, original


def check():
    tri, rows, p, lr, w, original = birth()
    n = actual(tri)
    chain = []
    for name in (w, 'event1.Q0', 'land.spent', 'land.work'):
        vertex, = images(tri, rows, name)
        chain.append(vertex)
    assert len(set(chain)) == 4
    edges = []
    for a, b in zip(chain, chain[1:]):
        eid, = {physical_edge(tri, n, i, a, b).index()
                for i, row in enumerate(n) if {a, b} <= set(row)}
        edges.append(eid)
    assert len(set(edges)) == 3 and tri.edge(edges[-1]).degree() == 2
    rails = []
    for end in lr:
        rail, = {physical_edge(tri, rows, i, 'A', 'C').index()
                 for i, row in enumerate(rows) if {'A', 'C', end} <= set(row)}
        rails.append(rail)
    assert rails[0] != rails[1]
    assert tri.isSphere()
    return dict(before=original, cells=tri.size(), sphere=True,
                distinct_path_vertices=chain, data_and_cohort_edges=edges,
                source_rails=rails, global_registration=False)


if __name__ == '__main__':
    print(check(), flush=True)
