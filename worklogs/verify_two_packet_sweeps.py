"""Verify the unequal packet sweeps and compare both programmed word families to the mother."""

from random import Random

from verify_pure_packet_ports import (
    block_pair, cycles, first_betti_mod_two, from_cycles, inverse, noncrossing,
    orbit_count, product, rank, stack, triple_roles,
)


def make(w0, w1, order):
    m = len(w0)
    n = 2*(sum(w0)+sum(w1))
    q, p = [], []
    names = []
    phase = [[], []]
    offset = 0
    for i, (left, right) in enumerate(zip(w0, w1)):
        count = left+right
        for j in range(count):
            q.append([offset+2*j, offset+2*j+1])
            p.append([offset+2*((j-1) % count)+1, offset+2*j])
        phase[0].append(list(range(offset, offset+2*left, 2)))
        phase[1].append(list(range(offset+2*left, offset+2*count, 2)))
        names.extend([i]*(2*count))
        offset += 2*count
    q, p = from_cycles(n, q), from_cycles(n, p)
    clocks, sweeps = [], []
    for seq, matching, is_first in ((list(range(m)), q, True), (order, p, False)):
        lists = [[x for i in (seq if a == 0 else reversed(seq)) for x in phase[a][i]]
                 for a in range(2)]
        raw = [y for sweep in lists for x in sweep
               for y in ((x, matching[x]) if is_first else (matching[x], x))]
        clock = from_cycles(n, [raw])
        exposed = product(clock, q) if is_first else product(p, clock)
        assert exposed == from_cycles(n, [lists[0]+lists[1]])
        for matching in (p, q):
            assert len(cycles(product(inverse(clock), matching))) == n//2+1
        clocks.append(clock)
        sweeps.append(lists)
    return n, p, q, clocks, sweeps, names


def check(w0, w1, order, rng=None, forced=None):
    n, p, q, (t, u), sweeps, packet = make(w0, w1, order)
    if forced is None:
        ls, ms = [[noncrossing(n, seq, rng) for seq in chart] for chart in sweeps]
    else:
        ls = []
        for a, pairs in enumerate(forced):
            ids = {packet[i]: i for i in sweeps[0][a]}
            ls.append(from_cycles(n, [[ids[i], ids[j]] for i, j in pairs]))
        ms = ls
    ordinary = (tuple(range(3*n)), triple_roles(n),
                stack((t, q, product(*ls))), stack((p, u, product(*ms))))
    rows = []
    for a in range(2):
        for orbit in cycles(product(inverse(ms[a]), ls[a])):
            row = 0
            for i in orbit:
                row ^= (1 << packet[i]) ^ (1 << packet[ls[a][i]])
            rows.append(row)
    beta = len(w0)-1-rank(rows)
    assert first_betti_mod_two(ordinary) == beta
    ident, k, s, r = ordinary
    for col in (s, r):
        assert orbit_count(k, col) == 1
        assert sum(len(cycles(x)) for x in (k, col, product(inverse(k), col))) == 3*n+2
    flip = tuple(range(3*n, 6*n)) + ident
    a = product(flip, block_pair(s, inverse(r)))
    b = product(flip, block_pair(k, inverse(k)))
    assert orbit_count(product(inverse(a), flip), product(flip, b)) == 2
    assert first_betti_mod_two((tuple(range(6*n)), a, b, flip)) == beta
    encoded = cycles(product(p, u))
    orbit = next(seq for seq in encoded if sweeps[0][0][0] in seq)
    start = orbit.index(sweeps[0][0][0])
    selected = set(sweeps[0][0])
    rec = [packet[i] for i in (orbit[start:]+orbit[:start]) if i in selected]
    assert [name for j, name in enumerate(rec) if j == 0 or name != rec[j-1]] == order
    return beta


def matchings(sites):
    if not sites:
        yield []
        return
    for j in range(1, len(sites), 2):
        for inside in matchings(sites[1:j]):
            for rest in matchings(sites[j+1:]):
                yield [(sites[0], sites[j]), *inside, *rest]


def edited_matchings(d, rng):
    f = list(range(d))
    leaves = rng.sample(range(1, d), d-1)
    for x, y in zip(leaves[::2], leaves[1::2]):
        f[x], f[y] = y, x
    full = from_cycles(2*d, [[2*i, 2*f[i]+1] for i in range(d)])
    shift = tuple(range(1, 2*d)) + (0,)
    moved = product(inverse(shift), product(full, shift))
    assert orbit_count(full, moved) == 1
    edited = list(full)
    edited[0], edited[1] = 0, 1
    moved = product(inverse(shift), product(edited, shift))
    fixed = {i for i in range(2*d) if i in (moved[i], edited[i])}
    seen = set(fixed)
    todo = list(seen)
    for i in todo:
        for j in (edited[i], moved[i]):
            if j not in seen:
                seen.add(j)
                todo.append(j)
    assert len(seen) == 2*d


def main():
    tested = 0
    for m in (2, 4, 6, 8):
        orders = set()
        for p in matchings(list(range(m))):
            for q in matchings(list(range(m))):
                rows = [from_cycles(m, pairs) for pairs in (p, q)]
                if orbit_count(*rows) != 1:
                    continue
                order = [0]
                for j in range(m-1):
                    order.append(rows[j % 2][order[-1]])
                assert tuple(order) not in orders
                orders.add(tuple(order))
                assert check([1]*m, [1]*m, order, forced=(p, q)) == 0
                tested += 1
    rng = Random(34628)
    for d in range(3, 64, 2):\n        edited_matchings(d, rng)\n    for _ in range(32):
        m = rng.randrange(2, 9)
        widths = [[rng.randint(1, 4) for _ in range(m)] for phase in range(2)]
        order = [0, *rng.sample(range(1, m), m-1)]
        check(*widths, order, rng)
    print(f"Verified {tested} distinct connected meander orders and 32 unequal two-sweep assignments.")


if __name__ == '__main__':
    main()
