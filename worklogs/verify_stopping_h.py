"""Check hitting all simultaneous bridgeless sets and the two families."""

from collections import Counter

from verify_residue_complements import cycles, from_cycles, inv
from verify_simultaneous_forest import comp, orbits, plane


def wheel(k):
    p = from_cycles(
        [(4 * i, 4 * i + 1) for i in range(k)]
        + [tuple(x for i in reversed(range(k)) for x in (4 * i + 2, 4 * i + 3))]
    )
    r = from_cycles(
        [(4 * i, 4 * i + 1, 4 * ((i - 1) % k) + 3) for i in range(k)]
        + [tuple(4 * i + 2 for i in reversed(range(k)))]
    )
    q = from_cycles([(4 * i + j, 4 * i + j + 2) for i in range(k) for j in (0, 1)])
    d = from_cycles(
        [(4 * i,) for i in range(k)]
        + [(4 * i + 1, 4 * ((i - 1) % k) + 2, 4 * ((i - 1) % k) + 3) for i in range(k)]
    )
    assert comp(inv(p), r) == d
    return p, r, q


def linear(k):
    p = from_cycles(
        [
            tuple(10 * i + x for x in z)
            for i in range(k)
            for z in ((0, 5, 2), (3, 4, 8, 7))
        ]
        + [tuple(10 * i + x for i in reversed(range(k)) for x in (1, 6, 9))]
    )
    r = from_cycles(
        [(10 * i, 10 * ((i - 1) % k) + 1, 10 * i + 2) for i in range(k)]
        + [tuple(10 * i + x for x in z) for i in range(k) for z in ((3, 4, 7), (5, 9))]
        + [tuple(10 * i + x for i in reversed(range(k)) for x in (6, 8))]
    )
    q = tuple(i ^ 1 for i in range(10 * k))
    d = from_cycles(
        [
            tuple(10 * i + x for x in z)
            for i in range(k)
            for z in ((2,), (3,), (7,), (0, 9))
        ]
        + [
            (10 * ((i - 1) % k) + 1, 10 * i + 5, 10 * i + 6, 10 * i + 4, 10 * i + 8)
            for i in range(k)
        ]
    )
    assert comp(inv(p), r) == d
    return p, r, q


def graph(p, edges):
    ids = orbits(p)
    return [(ids[i], ids[j]) for i, j in edges]


def graphic_rank(g, mask):
    ids = list(range(2 * len(g)))
    score = 0
    for a, b in g:
        if mask & 1:
            x, y = ids[a], ids[b]
            if x != y:
                for i, t in enumerate(ids):
                    if t == y:
                        ids[i] = x
                score += 1
        mask >>= 1
    return score


def check(p, r, q, stats):
    assert all(
        plane(x, y) and len(set(orbits(x, y))) == 1 for x, y in ((p, r), (p, q), (r, q))
    )
    edges = cycles(q)
    m = len(edges)
    full = (1 << m) - 1
    tables = []
    for s in p, r, comp(p, q), comp(r, q):
        g = graph(s, edges)
        tables.append([graphic_rank(g, i) for i in range(full + 1)])
    a, b, u, v = tables
    assert a[-1] + b[-1] == m
    assert all(a[i] + b[i] > i.bit_count() for i in range(1, full))
    family = [i for i in range(full + 1) if a[i] + b[i ^ full] == m]
    minima = []
    costs = [0]
    for mask in range(1, full + 1):
        best = m + 1
        stop = True
        for i in range(m):
            if mask >> i & 1:
                less = mask ^ (1 << i)
                paid = (
                    a[full ^ mask] < a[full ^ less] and b[full ^ mask] < b[full ^ less]
                )
                assert paid == (u[mask] == u[less] and v[mask] == v[less])
                best = min(best, costs[less] + paid)
                stop &= paid
        costs.append(best)
        if stop and not any(t & mask == t for t in minima):
            minima.append(mask)
    h = min(i.bit_count() for i in range(full + 1) if all(t & i for t in minima))
    assert h == costs[-1] and 2**h <= len(family)
    for t in minima:
        # Every member has another member with the same outside colours.
        counts = Counter(i & (full ^ t) for i in family)
        assert min(counts.values()) >= 2
    stats["subsets"] += 1 << m
    return h, len(family), set(minima)


def local():
    for mask in range(32):
        a = graphic_rank([(1, 0), (1, 2), (2, 1), (0, 2), (2, 0)], mask)
        b = graphic_rank([(0, 0), (1, 2), (2, 3), (0, 2), (0, 3)], mask)
        assert a + b >= mask.bit_count()
        assert (a + b == mask.bit_count()) == (mask in (0, 1, 29, 31))


if __name__ == "__main__":
    local()
    stats = Counter()
    for k in range(3, 7):
        h, t, sets = check(*wheel(k), stats)
        assert (h, t, sets) == (1, 2**k - 1, {(1 << (2 * k)) - 1})
    k = 3
    h, t, sets = check(*linear(k), stats)
    assert (h, t) == (k, 3**k * (2**k - 1))
    assert {30 << (5 * i) for i in range(k)} <= sets
    for k in range(4, 21):
        p, r, q = linear(k)
        assert all(
            plane(x, y) and len(set(orbits(x, y))) == 1
            for x, y in ((p, r), (p, q), (r, q))
        )
    print(dict(stats))
