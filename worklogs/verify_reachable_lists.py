"""Check the transition formula on group labels and the multiplicity example."""

from itertools import product
from random import Random

from verify_double_coset_paths import (
    ONE,
    S3,
    count,
    cycles,
    inv,
    mixed,
    mul,
    orbits,
    perm,
    valid,
)


def tree_complement(a, b):
    n = len(a)

    def ids(p, offset):
        return {i: c[0] + offset for c in cycles(p) for i in c}

    left, right = ids(a, 0), ids(b, n)
    parents = list(range(2 * n))

    def root(i):
        while i != parents[i]:
            i = parents[i]
        return i

    result = []
    for i in range(n):
        j, k = root(left[i]), root(right[i])
        if j == k:
            result.append(i)
        else:
            parents[j] = k
    return result


def check(a, b, u, rng):
    n = len(a)
    h = mul(b, inv(a))
    r = count(h) - 1
    c, d = mul(a, u), mul(b, u)
    for left, right in [(a, b), (c, d)]:
        assert len(list(orbits(left, right))) == 1
        assert count(left) + count(right) == n + 1 - r
    J = tree_complement(a, b)
    assert len(J) == r
    m = n + r
    P = perm(m, *[(i, n + j) for j, i in enumerate(J)])

    def ext(p):
        return p + tuple(range(n, m))

    A, D = mul(ext(a), P), mul(P, ext(b))
    H = mul(D, inv(A))
    B = mul(A, ext(u))
    L, R = mul(A, ext(inv(a))), mul(A, P)
    assert count(H) == 1
    for k, g in [(L, 0), (A, r), (B, r), (R, 0)]:
        assert m + 1 - count(k) - count(mul(H, k)) == 2 * g

    def sample():
        w = [ONE] * n
        for cycle in cycles(h):
            z = ONE if 0 in cycle else rng.choice(S3)
            for i in cycle:
                w[i] = z
        return w

    def differences(s, p):
        return tuple(mul(inv(s[i]), s[p[i]]) for i in range(n)) + (ONE,) * r

    unit = (ONE,) * m
    for j in range(12):
        s = sample()
        t = s if j == 0 else sample()
        x, y = differences(s, a), differences(t, c)
        assert valid(A, x) and valid(D, x) and valid(B, y) and valid(mul(H, B), y)
        assert mixed(mul(inv(A), L), unit, x)
        assert mixed(mul(inv(R), A), x, unit) == (x == unit)
        v = [mul(t[i], inv(s[i])) for i in range(n)]
        ok = valid(u, [mul(v[a[i]], inv(v[i])) for i in range(n)])
        assert ok == mixed(mul(inv(B), A), x, y) == mixed(mul(inv(A), B), y, x)
        assert ok == valid(u, differences(v, c))
        if t == s:
            assert ok
    return A, D, B, mul(H, B), ext(u)


def barbell(rng):
    a = perm(6, [0, 1, 2], [3, 4, 5])
    b = perm(6, [0, 1], [2, 3], [4, 5])
    u = perm(6, [0, 3], [1, 5], [2, 4])
    A, D, B, E, T = check(a, b, u, rng)
    assert A == perm(8, [0, 1, 6, 2], [3, 4, 5, 7])
    assert D == perm(8, [0, 6, 1], [2, 3], [4, 7, 5])
    for x1, x2 in product(S3, repeat=2):
        x = (x1, inv(x1), ONE, ONE, x2, inv(x2), ONE, ONE)
        y = (ONE, inv(x1), x2, x1, ONE, inv(x2), ONE, ONE)
        assert (
            valid(A, x)
            and valid(D, x)
            and valid(B, y)
            and valid(E, y)
            and mixed(T, x, y)
        )

    for m in [3, 5, 7, 9, 11, 13]:
        unit = perm(m)
        f = tuple(2 * i % m for i in range(m))
        x = (unit, inv(f), unit, unit, unit, inv(f), f, f)

        def ok(p, labels, unit=unit):
            return all(mul(*(labels[i] for i in C)) == unit for C in cycles(p))

        assert ok(A, x) and ok(D, x)
        for shift in range(m):
            d = tuple((i + shift) % m for i in range(m))
            y = (d, mul(d, inv(f)), d, inv(d), inv(d), mul(inv(d), inv(f)), f, f)
            assert ok(B, y) and ok(E, y)
            assert ok(T, [mul(inv(v), u) for u, v in zip(x, y)])


if __name__ == "__main__":
    rng = Random(88563)
    barbell(rng)
    for n in range(1, 20):
        a = perm(n, list(range(n)))
        # Conjugate a connected plane pair by a permutation commuting with h.
        for i in range(n):
            h = perm(n, list(reversed(range(i + 1))))
            b = mul(h, a)
            v = perm(n, rng.sample(range(i + 1, n), n - i - 1))
            u = mul(inv(a), v, a, inv(v))
            check(a, b, u, rng)
        check(a, a, mul(inv(a), perm(n, rng.sample(range(n), n))), rng)
    print("Checked both endpoints, noncommuting transitions and doubling fibres.")
