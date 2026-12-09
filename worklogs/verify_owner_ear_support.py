"""Trace the two source banks across the retained support of one extended ear."""
from verify_buffered_ear_front import add_front
from verify_extended_owner_ear_fold import extended_page
from verify_forced_switch_port_order import actual
from verify_forced_switch_port_order import switch_at
from verify_inherited_paired_toggles import temporal_chart
from verify_open_pair_bridge import physical_edge


def component(tri, seeds, allowed):
    reached = set(seeds)
    pending = list(seeds)
    while pending:
        tet = tri.tetrahedron(pending.pop())
        for f in range(4):
            adjacent = tet.adjacentTetrahedron(f).index()
            if adjacent in allowed and adjacent not in reached:
                reached.add(adjacent)
                pending.append(adjacent)
    return reached


def check():
    tri, rows, paths, _ = temporal_chart((True, False, True, False), opposite=True)
    for k in (1, 3):
        tri, rows = switch_at(tri, rows, paths, k, marked=True)
    tri, rows, banks, ears = extended_page(tri, rows, paths, 2)
    pivots = set((paths[2][0], paths[2][-1]))
    endpoints = set(ears)
    owners = {z for row in rows if endpoints.intersection(row)
              for z in row if z.startswith('D')}
    candidates = []
    for e in tri.edges():
        emb = e.embedding(0)
        labels = {rows[emb.simplex().index()][emb.vertices()[k]] for k in (0, 1)}
        if 'V+' in labels and labels.intersection(endpoints):
            cells = [u.simplex().index() for u in e.embeddings()]
            sizes = [physical_edge(tri, rows, i, 'A', 'C').degree() for i in cells]
            candidates.append((min(sizes), e.index(), cells))
    assert len(candidates) == 2
    degree, index, removed = max(candidates)
    assert degree == 13 and len(removed) == 2
    # Both A,C sides are separate actual edges, but their two triangles to Z
    # share BOTH AZ,CZ. The complementary pair to V+ likewise shares AV+,CV+.
    assert len({physical_edge(tri, rows, i, 'A', 'C').index() for i in removed}) == 2
    for endpoint in ('A', 'C'):
        for tip in ('V+', 'ear'):
            indices = set()
            for i in removed:
                label = tip if tip == 'V+' else next(z for z in rows[i] if z in endpoints)
                indices.add(physical_edge(tri, rows, i, endpoint, label).index())
            assert len(indices) == 1
    assert tri.twoZeroMove(tri.edge(index)) and tri.isSphere()
    kept = [i for i in range(len(rows)) if i not in removed]
    remap = {old: new for new, old in enumerate(kept)}
    banks = {remap[i]: sign for i, sign in banks.items() if i in remap}
    rows = [rows[i] for i in kept]
    labels = endpoints | owners | pivots | {'H'+z for z in pivots}
    allowed = set(banks) | {i for i, row in enumerate(rows) if labels.intersection(row)}
    caps = [{i for i, bank in banks.items() if bank == sign and pivots <= set(rows[i])}
            for sign in (-1, 1)]
    assert [len(x) for x in caps] == [1, 1]
    sides = [component(tri, group, allowed) for group in caps]
    assert sides[0].isdisjoint(sides[1])
    edges = [{tri.tetrahedron(i).edge(k).index() for i in side for k in range(6)}
             for side in sides]
    shared = []
    for ix in edges[0] & edges[1]:
        e = tri.edge(ix)
        emb = e.embedding(0)
        names = {rows[emb.simplex().index()][emb.vertices()[k]] for k in (0, 1)}
        shared.append((tuple(sorted(names)), e.degree()))
    assert sorted(shared) == [(('A', 'C'), 24), (('A', 'V+'), 24), (('C', 'V-'), 18)]
    large = [i for i in banks if {'V+', 'A', 'C'} <= set(rows[i])
             and physical_edge(tri, rows, i, 'A', 'C').degree() == 24]
    small = [i for i in banks if 'V+' in rows[i] and endpoints.intersection(rows[i])]
    assert len(large) == len(small) == 2
    left, right = paths[1][-3:-1], paths[3][1:3]
    numbers = actual(tri)

    def flank(p, q, slots):
        i, = [i for i, row in enumerate(rows) if set(row) == {p, q, *slots}]
        return dict(zip(rows[i], numbers[i]))

    rep = {**flank('A', 'V+', left), **flank('B', 'V+', left),
           **flank('C', 'V-', left), **flank('A', 'V+', right)}
    frame = [rep[z] for z in ('A', 'V+', 'B', 'V-', 'C')]
    dome = add_front(tri, numbers, frame, (rep[left[1]], rep[right[0]]),
                     (rep[left[0]], rep[right[1]]), -1, [[]], return_cells=True)
    big, little = [tri.tetrahedron(strip[0]).vertex(1).index() for strip in dome]
    assert big != little
    for group, expected in ((large, big), (small, little)):
        assert {tri.tetrahedron(i).vertex(rows[i].index('V+')).index()
                for i in group} == {expected}
    return dict(distinct_shield_daughters=True, retained_filler=len(banks), tested_support=len(allowed),
                component_sizes=list(map(len, sides)), shared_rails=sorted(shared))


if __name__ == '__main__':
    print(check())
