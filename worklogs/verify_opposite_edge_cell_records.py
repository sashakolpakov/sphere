"""Decode independent reads at opposite edges without construction labels."""
from collections import defaultdict
import json
import random

from measure_multipole_permutation_slits import Complex
from verify_interleaved_two_hub_reset import R


def subdivided_join(q, chosen):
    model = Complex.__new__(Complex)
    model.cells = []
    for i in range(q):
        for j in range(q):
            tet = (i, (i+1) % q, q+j, q+(j+1) % q)
            if (i, j) in chosen:
                centre = 2*q+i*q+j
                for f in range(4):
                    model.cells.append(tuple(v for k, v in enumerate(tet) if k != f)+(centre,))
            else:
                model.cells.append(tet)
    bank = defaultdict(list)
    model.mates = [[None]*4 for _ in model.cells]
    refs = {}
    for i, tet in enumerate(model.cells):
        for f, v in enumerate(tet):
            refs[v] = (i, f)
            bank[tuple(sorted(tet[:f]+tet[f+1:]))].append((i, f))
    for pair in bank.values():
        assert len(pair) == 2
        model.attach(*pair)
    return model.regina(), refs


def pillow(t, ids, axis, x, y):
    ends = {ids[s] for s in axis}
    for edge in t.edges():
        if {edge.vertex(i).index() for i in (0, 1)} != ends:
            continue
        circle = [em.simplex().vertex(em.vertices()[2]).index() for em in edge.embeddings()]
        if ids[x] in circle and ids[y] in circle:
            assert t.zeroTwoMove(edge, circle.index(ids[x]), circle.index(ids[y]))
            return
    raise ValueError((axis, x, y))


def cycle_order(graph, vertices):
    v = min(vertices)
    order = [v, min(graph[v] & vertices)]
    while len(order) < len(vertices):
        nxt, = (graph[order[-1]] & vertices) - {order[-2]}
        assert nxt not in order
        order.append(nxt)
    assert v in graph[order[-1]]
    return order


def decode(t):
    graph = defaultdict(set)
    for edge in t.edges():
        a, b = (edge.vertex(i).index() for i in (0, 1))
        graph[a].add(b)
        graph[b].add(a)
    old = {v for v in graph if len(graph[v]) > 6}
    start = min(old)
    one = {start}
    todo = [start]
    while todo:
        new = (old-graph[todo.pop()])-one
        one.update(new)
        todo.extend(new)
    two = old-one
    cycles = [cycle_order(graph, part) for part in (one, two)]
    records = set()
    for v in set(graph)-old:
        data = []
        for order in cycles:
            neighbours = [i for i, z in enumerate(order) if z in graph[v]]
            assert len(neighbours) == 3
            p, = (i for i in neighbours if (i+1) % len(order) in neighbours)
            target, = set(neighbours)-{p, (p+1) % len(order)}
            data += [p, target]
        records.add(tuple(data))
    assert len(records) == len(graph)-len(old)
    return cycles, records


def canonical(records, q):
    def frames(p, target):
        for direction in (1, -1):
            for base in range(q):
                yield ((direction*p+base-(direction == -1)) % q,
                       (direction*target+base) % q)
    def compose(swapped):
        n = 2*q
        variants = []
        for a, x, b, y in records:
            aa, bb = list(frames(a, x)), list(frames(b, y))
            variants.append((bb, aa) if swapped else (aa, bb))
        return min(tuple(sorted((*u[i], *v[j]) for u, v in variants))
                   for i in range(n) for j in range(n))
    return min(compose(False), compose(True))


def trial(q, seed):
    rng = random.Random(seed)
    live = [i for i in range(q) if i % 12 in (0, 1)]
    cells = [(i, j) for i in live for j in live]
    t, refs = subdivided_join(q, set(cells))
    assert t.size() == q*q+3*len(cells)
    initial_ids = {s: t.tetrahedron(ref[0]).vertex(ref[1]).index() for s, ref in refs.items()}
    moves = []
    records = set()
    for i, j in cells:
        a = i-i%12+(8 if i%12 == 0 else 5)+rng.randrange(2)
        b = j-j%12+(8 if j%12 == 0 else 5)+rng.randrange(2)
        tip = 2*q+i*q+j
        moves += [((i, (i+1)%q), tip, q+b), ((q+j, q+(j+1)%q), tip, a)]
        records.add((i, a, j, b))
    rng.shuffle(moves)
    for axis, x, y in moves:
        assert all(t.tetrahedron(refs[s][0]).vertex(refs[s][1]).index() == initial_ids[s]
                   for s in (*axis, x, y))
        pillow(t, initial_ids, axis, x, y)
    assert t.size() == q*q+7*len(cells) and t.isSphere()
    anon = R.Triangulation3.fromIsoSig(t.isoSig())
    cycles, read = decode(anon)
    assert all(len(cycle) == q for cycle in cycles)
    assert canonical(read, q) == canonical(records, q)
    return dict(cycle_size=q, occupied_cells=len(cells), tetrahedra=t.size(),
                sphere=True, both_records_recovered_from_isosig=True)


if __name__ == '__main__':
    print(json.dumps([trial(12, 711), trial(24, 921)], indent=2))
