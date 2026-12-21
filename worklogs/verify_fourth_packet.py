"""Check packet preimages and traversal without naming the new transports."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product

from verify_integral_packet_comparison import actions, inv, refine, start


def omit(t, i):
    return tuple(x if h != i else None for h, x in enumerate(t))


def check(bank):
    ps, rows = bank
    (a, u, _), (_, up, _), _ = actions(bank)
    names = sorted({x[:2] for x in u})
    maps = [
        {(t, r): (t, p[i][r]) for t, p in enumerate(ps) for r in range(3)}
        for i in range(4)
    ]
    tr = {}
    for (p, l), (q, m), f, d, e in rows:
        for s, r in enumerate(d):
            tr[(p, s), l] = (f, (q, r))
            tr[(q, r), m] = (tuple(f.index(i) for i in range(4)), (p, s))
    labels = tuple(range(4))
    tuples = [
        {w: (w,) * 4 for w in names},
        {w: tuple(inv(g)[w] for g in maps) for w in names},
    ]
    raw = Counter(t for system in tuples for t in system.values())
    grouped = defaultdict(list)
    for t in raw:
        for j in labels:
            grouped[omit(t, j)].append(t)

    def cross(t, l):
        h = next(i for i in labels if i != l)
        f = tr[t[h], l][0]
        q = [None] * 4
        for i in labels:
            if i != l:
                phi, q[f[i]] = tr[t[i], l]
                assert phi == f
        return tuple(q)

    for t in raw:
        for i in labels:
            r = omit(t, i)
            q = cross(t, i)
            assert cross(q, q.index(None)) == r
            assert sum(raw[x] for x in grouped[r]) == sum(raw[x] for x in grouped[q])
    counts = Counter()
    for table, actual in zip(tuples, (u, up), strict=True):
        for root in names:
            seen = {root: table[root]}
            queue = [seen[root]]
            price = Fraction(1, len(names) ** 3)
            for t in queue:
                for i in labels:
                    q = cross(t, i)
                    h = q.index(None)
                    j = (h + 1) % 4
                    old = next((v for v in queue if v[j] == q[j]), None)
                    if old:
                        assert q == omit(old, h)
                        continue
                    choices = sorted(grouped[q])
                    goal = next(v for v in choices if table[v[0]] == v)
                    price *= Fraction(raw[goal], sum(raw[v] for v in choices))
                    queue.append(goal)
                    assert goal[0] not in seen
                    seen[goal[0]] = goal
                    counts[len(choices)] += 1
            assert table == seen
            assert price <= Fraction(1, 2)
            replay = {}
            for t in queue:
                for i, j, k, l in permutations(labels):
                    x = (*t[i], i, j, k, l)
                    if x in a:
                        replay[x] = (*t[j], j, i, l, k)
            assert replay == actual
    print(len(names), "packets, triple completion counts by traversal", counts)


def latin(n):
    old = {v for v in product(range(n), repeat=4) if sum(v) % n == 0}
    maps = defaultdict(set)
    for target in product(range(n), repeat=4):
        row = []
        for i in range(4):
            x = list(target)
            x[i] = (x[i] - sum(x)) % n
            assert tuple(x) in old
            row.append(tuple(x))
        for i in range(4):
            maps[omit(row, i)].add(row[i])
    assert all(len(v) == 1 for v in maps.values())
    print(len(old), "reference entries,", len(maps), "triple projections, all unique")


if __name__ == "__main__":
    check(start())
    check(refine(2, refine(0, refine(0, start()))))
    latin(7)
