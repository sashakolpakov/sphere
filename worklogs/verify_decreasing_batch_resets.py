"""Check decreasing batches, arbitrary positions and future-dependent gauges."""

from itertools import accumulate, pairwise
from random import Random

from verify_one_walk_free_group import inverse, mul
from verify_two_order_crossing_price import random_basis, variation, witnesses


def dist(x, y):
    return len(mul(inverse(x), y))


def products(c):
    return list(accumulate(c, lambda a, b: mul(b, a), initial=[]))


def read(record):
    t, c, p = record
    assert sorted(t) == list(range(len(t)))
    u = products(c)
    s = [None] * len(t)
    q = []
    total = 0
    for i, value in enumerate(t):
        h = mul(*(c[l] for l in reversed(range(i)) if t[l] < value))
        s[value] = mul(inverse(h), p[i])
        q.append((mul(inverse(u[i]), p[i]), mul(inverse(u[i + 1]), p[i])))
        total += len(mul(inverse(p[i]), c[i], p[i]))
    assert variation([x for pair in q for x in pair]) == total + variation(p)
    return u, s, q, total + variation(p) + variation(s)


def normalized_check(record):
    t, c, p = record
    _, _, _, cost = read(record)
    h = inverse(p[0])
    cc = [mul(h, w, p[0]) for w in c]
    pp = [mul(h, w) for w in p]
    assert witnesses(t, cc, pp)[2] == cost


def strip(record, n):
    t, c, p = record
    old = ([], [], [])
    gaps, v, k, y = [], [[]], [[]], [[]]
    u = []
    for value, g, a in zip(t, c, p, strict=True):
        if value < n:
            old[0].append(value)
            old[1].append(g)
            old[2].append(a)
            u = mul(g, u)
        else:
            assert value == len(t) - 1 - len(gaps)
            gaps.append(len(old[0]))
            v.append(mul(inverse(u), g, u, v[-1]))
            k.append(mul(inverse(u), a))
            y.append(mul(inverse(v[-1]), k[-1]))
    return old, gaps, k, y, v


def insert(record, gaps, k, v):
    t, c, p = record
    n, size = len(t), len(gaps)
    assert size > 0 and sorted(gaps) == gaps and 0 <= gaps[0] <= gaps[-1] <= n
    assert len(k) == len(v) == size + 1 and k[0] == v[0] == []
    y = [mul(inverse(g), a) for g, a in zip(v, k, strict=True)]
    assert all(mul(a, inverse(b)) == g for a, b, g in zip(k, y, v, strict=True))
    u, s, q, cost = read(record)
    tt, cc, pp, qq = [], [], [], []
    j = detour = 0
    for i in range(n + 1):
        start = [q[i - 1][1]] if i else []
        end = [q[i][0]] if i < n else []
        mids = []
        while j < size and gaps[j] == i:
            j += 1
            mids.append(k[j])
            tt.append(n + size - j)
            cc.append(mul(u[i], v[j], inverse(v[j - 1]), inverse(u[i])))
            pp.append(mul(u[i], k[j]))
            qq.append((mul(inverse(v[j - 1]), k[j]), y[j]))
        detour += variation(start + mids + end) - variation(start + end)
        if i < n:
            tt.append(t[i])
            cc.append(c[i])
            pp.append(p[i])
            qq.append(tuple(mul(inverse(v[j]), a) for a in q[i]))
    result = (tt, cc, pp)
    _, ss, path, updated = read(result)
    assert qq == path and ss == s + k[:0:-1]
    assert variation(pp) == variation(p) + detour
    assert strip(result, n) == (record, gaps, k, y, v)
    x = sum(
        len(mul(inverse(y[h]), y[h - 1], inverse(k[h - 1]), k[h]))
        for h in range(1, size + 1)
    )
    e = (dist(s[-1], k[-1]) if s else 0) + variation(k[1:])
    assert updated - cost == x + e + detour
    r = e + detour + dist(k[1], y[1]) + variation(y[1:])
    assert r <= 2 * (updated - cost) <= 4 * r
    return result, r, y


def word(rng, rank):
    return mul([rng.choice((-1, 1)) * rng.randint(1, rank) for _ in range(4)])


def arbitrary(rng, sizes):
    rank = sum(sizes)
    letters = iter(random_basis(rank, rng))
    state = ([], [], [])
    for size in sizes:
        gaps = sorted(rng.randrange(len(state[0]) + 1) for _ in range(size))
        k = [[]] + [word(rng, rank) for _ in range(size)]
        v = [[]] + [next(letters) for _ in range(size)]
        state, _, _ = insert(state, gaps, k, v)
    normalized_check(state)


def base(a, p):
    u = [mul(g, inverse(h)) for g, h in zip(p, a, strict=True)]
    return (
        list(reversed(range(len(a)))),
        [mul(new, inverse(old)) for old, new in pairwise([[]] + u)],
        p,
    )


def fresh(m, gaps):
    a = [[i + 1] for i in range(m)]
    old = base(a, [[] for _ in a])
    assert read(old)[3] == 2 * m - 1
    k = [[]] + [a[i - 1] for i in gaps]
    y = [[]] + [mul(k[1], [m + j + 1]) for j in range(len(gaps))]
    v = [mul(b, inverse(c)) for b, c in zip(k, y, strict=True)]
    new, _, yy = insert(old, gaps, k, v)
    assert yy == y
    assert all(
        mul(inverse(k[1]), inverse(v[j]), k[j]) == [m + j] for j in range(1, len(k))
    )
    assert read(new)[3] - read(old)[3] <= 2 * len(gaps) + 2 * variation(k[1:]) + 1
    normalized_check(new)


def future(rng, m, batches):
    rank = sum(map(len, batches))
    # Even the first future gauge uses a letter of the final batch.
    vs = [[j + 1] for j in range(rank)]
    a = [vs[-1]] + [word(rng, rank) for _ in range(m - 1)]
    p = [list(range(rank + 1, rank + j + 2)) for j in range(m)]
    state = base(a, p)
    r = variation([[]] + a)
    assert read(state)[3] == 3 * m - 2 + r
    s = []
    for chosen in batches:
        gaps = [state[0].index(m - i) + 1 for i in chosen]
        k = [[]] + [a[i - 1] for i in chosen]
        v = [[]] + vs[: len(chosen)]
        del vs[: len(chosen)]
        state, _, y = insert(state, gaps, k, v)
        r += dist(s, k[-1]) + variation(k[1:]) + dist(k[1], y[1]) + variation(y[1:])
        s = k[1]
        for i in range(1, m + 1):
            j = sum(h < i for h in chosen)
            a[i - 1] = mul(inverse(v[j]), a[i - 1])
        _, ss, q, cost = read(state)
        assert [z[1] for t, z in zip(state[0], q, strict=True) if t < m] == a
        assert s == ss[-1] and r <= 2 * cost and cost <= 3 * m + 2 * r
    assert not vs
    normalized_check(state)
    # Recover just the selections from the resulting permutation.
    t = state[0]
    for expected in reversed(batches):
        threshold = len(t) - len(expected)
        sites = [j for j, x in enumerate(t) if x >= threshold]
        assert [sum(value < m for value in t[:j]) for j in sites] == expected
        t = [x for x in t if x < threshold]
    assert t == list(reversed(range(m)))


def main():
    rng = Random(52017)
    for sizes in ([1], [3], [1, 3, 1], [3, 2, 4, 1], [4, 4, 4], [1] * 9):
        for _ in range(5):
            arbitrary(rng, sizes)
    for m, gaps in ((1, [1]), (3, [1, 2, 3]), (7, [1, 3, 3, 5, 7])):
        fresh(m, gaps)
    future(rng, 1, [[1, 1], [1], [1, 1, 1]])
    future(rng, 5, [[2, 2, 3], [1, 3, 4], [3, 4, 5], [5]])
    future(rng, 6, [[4], [1], [2], [5], [3], [6]])
    print(
        "Decreasing batches, detours, inverses and future-dependent starting words passed."
    )


if __name__ == "__main__":
    main()
