"""Verify the forced parity, its left kernel and the four-list inverse."""

import itertools as it
from collections import Counter

from verify_bank_exchange import (
    bank_rows,
    c,
    cycles,
    inv,
    labels,
    matchings,
    mul,
    rank,
)


def prefixes(d):
    return [
        f
        for f in it.permutations(range(len(d)))
        if c(f) + c(mul(inv(f), d)) == len(d) + 1
    ]


def matching(f):
    fi = inv(f)
    return tuple(
        2 * fi[i // 2] if i % 2 else 2 * f[i // 2] + 1 for i in range(2 * len(f))
    )


def lift(f, g, x):
    h = mul(g, x, inv(f))
    return tuple(
        2 * h[i // 2] + 1 if i % 2 else 2 * x[i // 2] for i in range(2 * len(f))
    )


def canonical(rows):
    return sorted(min(row[j:] + row[:j] for j in range(len(row))) for row in rows)


def check_left(p, e, u, stats):
    n = len(p)
    m = n // 2
    v = mul(inv(p), inv(u), e)
    w = mul(v, u)
    b = mul(inv(w), u)
    f = mul(inv(u), e, u)
    if c(w) != m + 1:
        return
    a = labels(w)
    left = labels(u, mul(f, b, f))
    orbits = set(labels(u, w))
    if c(u) + c(v) != m - 1 + 2 * len(orbits) or len(set(left)) != len(orbits):
        return
    pairs = [i for i in range(n) if i < f[i]]
    matrix = [
        [
            int(a[f[i]] == j)
            - int(a[i] == j)
            - int(a[u[f[i]]] == j)
            + int(a[u[i]] == j)
            for j in set(a)
        ]
        for i in pairs
    ]
    ker = [[int(left[i] == j) - int(left[f[i]] == j) for i in pairs] for j in set(left)]
    assert all(sum(x * y for x, y in zip(s, z)) == 0 for s in ker for z in zip(*matrix))
    for prime in (2, 3):
        assert rank(ker, prime) == len(orbits) - 1
        if rank(matrix, prime) == m + 1 - len(orbits):
            assert rank(matrix, prime) + rank(ker, prime) == m
            stats["kernel", prime] += 1
    if rank(matrix, 2) == m + 1 - len(orbits):
        assert rank(ker + [[1] * m], 2) == rank(ker, 2)
        assert all(i % 2 == u[i] % 2 == v[i] % 2 for i in range(n))
        stats["parity", 2] += 1


def first_return(z, support):
    ans = {}
    for i in support:
        j = z[i]
        while j not in support:
            j = z[j]
        ans[i] = j
    return ans


def check_inverse(m):
    n = 2 * m
    d = tuple(range(1, m)) + (0,)
    p = tuple(range(1, n)) + (0,)
    nc = prefixes(d)
    certificates = {}
    count = 0
    for r, t, x in it.product(nc, nc, it.permutations(range(m))):
        f, g = inv(r), mul(inv(d), t)
        F, E, u = matching(f), matching(g), lift(f, g, x)
        v = mul(inv(p), inv(u), E)
        w = mul(v, u)
        b = mul(inv(w), u)
        assert mul(inv(u), E, u) == F
        assert c(w) == c(mul(inv(p), E)) == m + 1

        def branch(i, r=r):
            return i // 2 if i % 2 == 0 else r[i // 2]

        reduced = [tuple(branch(i) for i in row) for row in cycles(u) + cycles(b)]
        target = (
            cycles(x)
            + cycles(mul(r, x))
            + cycles(mul(t, x))
            + cycles(mul(r, inv(d), t, x))
        )
        assert canonical(reduced) == canonical(target)
        if m > 1:
            y = mul(r, inv(d), t, x)
            raw_j = first_return(u, {i for i in range(n) if w[i] != i})
            for parity, coeff, moving in ((0, r, x), (1, mul(r, inv(d)), y)):
                part = {
                    branch(i): branch(z) for i, z in raw_j.items() if i % 2 == parity
                }
                assert part == first_return(
                    moving, {i for i in range(m) if coeff[i] != i}
                )
            small = [[int(j in row) for j in range(m)] for row in target]
            if rank(small, 2) == m:
                core = set(raw_j)
                orient = tuple(
                    u[i] for i in sorted(core) if F[i] not in core or i < F[i]
                )
                key = (r, t, tuple(sorted(raw_j.items())), tuple(sorted(orient)))
                assert key not in certificates or certificates[key] == x
                certificates[key] = x
        if m <= 3:
            rowsets = bank_rows(p, E, u, v)
            raw = [
                [int(i in row) for i in range(2 * n)]
                for q in rowsets
                for row in cycles(q)
            ]
            small = [[int(j in row) for j in range(m)] for row in target]
            assert 2 * n - rank(raw, 2) == m - rank(small, 2)
        count += 1
    return count


def main():
    for m in range(1, 5):
        n = 2 * m
        p = tuple(range(1, n)) + (0,)
        stats = Counter()
        if m <= 3:
            for e in matchings(n):
                if c(mul(inv(p), e)) == m + 1:
                    for u in it.permutations(range(n)):
                        check_left(p, e, u, stats)
        print(m, dict(stats), "inverse", check_inverse(m))


if __name__ == "__main__":
    main()
