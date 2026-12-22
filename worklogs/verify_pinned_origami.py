"""Check the positive quotient, integral cokernel, and five-block obstruction."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_cross_cycle_label_exchanges import smith
from verify_diagonal_bridge_paths import det
from verify_register_first_return import hom
from verify_restored_targets import reduce_word
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def reduced(s, r):
    t = len(s)
    lap = [[0] * t for _ in range(t)]
    for coeff, w in ((1, s), (1, r), (-1, mul(inv(s), r))):
        for i, j in enumerate(w):
            lap[i][i] += 2 * coeff
            lap[i][j] -= coeff
            lap[j][i] -= coeff
    return [row[1:] for row in lap[1:]]


def positive(s, r):
    labels = {i: j + 1 for j, w in enumerate(orbs(s)) for i in w}
    return [tuple(labels[i] for i in w) for w in orbs(r)]


def extension(s, r, i):
    n = len(s)
    a, b = n, n + 1
    k = s[i]

    def ext(z):
        return tuple(z) + (a, b)

    s1 = mul(cyc(n + 2, (a, k)), ext(s))
    r1 = mul(cyc(n + 2, (a, b)), ext(r))
    t = mul(inv(s), r)
    t1 = mul(inv(s1), r1)
    assert t1 == mul(cyc(n + 2, (i, a, b)), ext(t))
    f = mul(s, r, inv(s), inv(r))
    f1 = mul(s1, r1, inv(s1), inv(r1))
    assert f1 == mul(cyc(n + 2, (a, k)), ext(f), cyc(n + 2, (b, r[k])))
    assert c(f1) == c(f) and s1[b] == b
    for z, z1 in ((s, s1), (r, r1)):
        assert c(z1) == c(z) + 1
        assert o(z, mul(t, z, inv(t))) == o(z1, mul(t1, z1, inv(t1)))

    def rows(p, q):
        h = mul(inv(p), q)
        for j in range(len(p)):
            yield (v[j], u[h[j]], v[h[j]], -v[q[j]])
            yield (u[j], v[j], u[h[j]], -u[inv(p)[j]])

    u = list(range(1, n + 1))
    v = list(range(n + 1, 2 * n + 1))
    u.extend((u[i], -v[i]))
    v.extend((v[i], -u[i]))
    assert [reduce_word(row) for row in rows(s1, r1)] == [
        reduce_word(row) for row in rows(s, r)
    ] + [()] * 4


def check(s, stats):
    t = len(s)
    T = cyc(t, tuple(range(t)))
    r = mul(s, T)
    for i in range(t):
        extension(s, r, i)
        stats["bridges"] += 1
    rows = [(1,)]
    extras = []
    for i in range(t):
        j, k = s[i], inv(s)[i]
        rows.extend(
            [
                ((i - 1) % t + 1 + t, i + 1, i + 1 + t, -j - 1 - t),
                (i + 1, i + 1 + t, T[i] + 1, -k - 1),
            ]
        )
        extras.append((i + 1, i + 1 + t, -j - 1 - t, -j - 1))
    m = [[0] * (2 * t) for _ in rows]
    for row, values in zip(rows, m):
        for x in row:
            values[abs(x) - 1] += 1 if x > 0 else -1
    assert smith(m) == [1] * (t + 1) + smith(reduced(s, r))
    stats["integral"] += 1
    w = mul(T, r, inv(T))
    if o(r, w) == 1 and 2 * c(r) + c(mul(r, inv(w))) == t + 2:
        a = hom(2 * t, rows + extras, {})
        assert a == hom(c(s), positive(s, r), {})
        stats["quotients"] += 1
        stats["nonunique"] += int(a > 1)


def lifted(p, q, stats):
    d = len(p)
    n = 5 * d
    a, b, c0, d0, e = [list(range(i * d, (i + 1) * d)) for i in range(5)]
    X = mul(q, p)
    Y = mul(p, q, inv(p))
    j = next(i for i in range(d) if q[i] == i)
    s = cyc(
        n,
        *[(a[i], b[inv(p)[i]], d0[i]) for i in range(d)],
        *[(c0[i], e[X[i]]) for i in range(d)],
    )
    r = cyc(n, *[(a[i], c0[i], b[i]) for i in range(d)], *zip(d0, e))
    t = mul(inv(s), r)
    v = mul(t, s, inv(t))
    w = mul(t, r, inv(t))
    C = mul(s, inv(v))
    f = mul(s, C, inv(s))
    assert C == mul(r, inv(w))
    assert c(t) == c(mul(q, Y))
    assert c(C) == c(q) + c(X) + c(mul(Y, X))
    assert any(d0[j] in z and s[d0[j]] in z for z in orbs(C))
    for i in range(d):
        assert f[a[i]] == e[X[p[i]]]
        assert f[e[i]] == b[inv(p)[inv(p)[i]]]
        assert f[b[i]] == a[X[i]]
        assert f[d0[i]] == d0[q[i]]
        assert f[c0[i]] == c0[inv(X)[i]]
        assert mul(t, t, t, t, t)[i] == q[inv(p)[q[p[i]]]]
    val = abs(det(reduced(s, r)))
    assert val % 3 == 0
    if d == 1:
        assert val == 3 and o(s, v) == o(r, w) == 1
    if d <= 5:
        old = [(i + 1, p[i] + 1, -X[i] - 1) for i in range(d)]
        assert hom(d, old, {}) == hom(2 * d, positive(s, r), {})
        if c(t) == 1 and hom(d, old, {}) == 1:
            assert o(s, v) == o(r, w) == 1
            if 2 * c(s) + c(C) == n + 2:
                stats["lifts with both planes"] += 1
    stats["lifts"] += 1


def main():
    stats = Counter()
    rng = Random(286423)
    for t in (3, 5):
        for s in permutations(range(t)):
            check(s, stats)
    for d in (1, 3, 5, 7, 9):
        q = cyc(d, *[(i, i + 1) for i in range(1, d, 2)])
        for _ in range(20):
            p = tuple(rng.sample(range(d), d))
            lifted(p, q, stats)
    lifted((1, 3, 0, 4, 2), cyc(5, (1, 2), (3, 4)), stats)
    assert stats["nonunique"]
    print(stats)


if __name__ == "__main__":
    main()
