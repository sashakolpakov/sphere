"""Realize and check four-visit permutation charts with several clock circles."""

from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from regina import engine as regina
from verify_idle_seam_compression import compress, native_table, read_trace


def exits(order, gaps):
    events = []
    for slot in order:
        events.append((slot, 0, 1 if slot < 2 else 2))
        for gate in gaps[slot]:
            events.append((None, 2 if gate == 'r' else 1, 3))
    result = [None] * 4
    for start, (slot, _, _) in enumerate(events):
        if slot is None:
            continue
        token = 0
        for turn in range(4*len(events)):
            dest, a, b = events[(start+turn) % len(events)]
            if token == a:
                token = b
            elif token == b:
                token = a
            if token == 0:
                assert dest is not None
                result[slot] = dest
                break
    assert sorted(result) == list(range(4))
    return tuple(result)


@lru_cache(None)
def catalogue(order):
    plans = {}
    for red, blue in product((1, 2), repeat=2):
        for word in sorted(set(permutations('r'*red + 'b'*blue))):
            for cuts in combinations_with_replacement(range(4), len(word)):
                gaps = [[] for _ in order]
                for time, gate in zip(cuts, word):
                    gaps[order[time]].append(gate)
                gaps = tuple(tuple(row) for row in gaps)
                plans.setdefault(exits(order, gaps), gaps)
    return plans


def schedule(clocks, transfers):
    visits = [slot for clock in clocks for slot in clock]
    location = {v: j for j, clock in enumerate(clocks) for v in clock}
    size = len(clocks) + 3*len(transfers)
    plans = []
    for i, desired in enumerate(transfers):
        order = tuple(v % 4 for v in visits if v // 4 == i)
        start = order.index(0)
        order = order[start:] + order[:start]
        plans.append(catalogue(order)[desired])
    ops = []
    for v in visits:
        packet, slot = divmod(v, 4)
        a = len(clocks) + 3*packet
        b, j = a+1, a+2
        ops.append((0, location[v], a) if slot < 2 else (1, location[v], b))
        for gate in plans[packet][slot]:
            ops.append((0, b, j) if gate == 'r' else (1, a, j))
    phases = []
    identity = tuple(range(size))
    for bank, x, y in ops:
        if len(phases) % 2 != bank:
            phases.append(identity)
        move = list(identity)
        move[x], move[y] = y, x
        phases.append(tuple(move))
    if len(phases) % 2:
        phases.append(identity)
    assert 2*len(ops) <= 16*len(transfers)
    return phases


def native(clocks, transfers):
    table = native_table(schedule(clocks, transfers))
    before = read_trace(table)
    compress(table)
    assert before == read_trace(table) and len(table) <= 32*len(transfers)
    tri = regina.Triangulation3()
    tets = {v: tri.newTetrahedron() for v in table}
    for v, neighbours in table.items():
        for c, w in enumerate(neighbours):
            if v < w:
                tets[v].join(c, tets[w], regina.Perm4())
    return tri


def central_clocks(s):
    n = len(s)
    def x(i, slot):
        return 4*i+slot
    def a(i, slot):
        return 4*(n+i)+slot
    main = []
    for i in reversed(range(n)):
        main.extend((a(i,1), x(i,0), x(s[i],2), x(i,1), a(i,0)))
    satellite = [(x(s[i],3), a(i,2)) for i in range(n)]
    return [main, *satellite, [a(i,3) for i in range(n)]]


if __name__ == '__main__':
    all_exits = set(permutations(range(4)))
    missing = {(0,1,2,3), (2,3,0,1), (3,2,1,0)}
    for tail in permutations((1,2,3)):
        assert set(catalogue((0,)+tail)) == all_exits - missing
    print('21 exits in each of the six rooted visit orders')
    for t in ((2,3,1,0), (3,2,0,1)):
        tri = native([[0,1,2,3]], [t])
        assert tri.isSphere()
        print('nonalternating one-packet sphere', t, tri.size())
    for s in ((1,0), (2,3,0,1)):
        n = len(s)
        result = native(central_clocks(s), [(2,3,1,0)]*(2*n))
        assert result.isOrientable() and result.isConnected()
        assert result.homology().rank() == n//2+1
        print('paired controls', n, result.size(), result.homology())
