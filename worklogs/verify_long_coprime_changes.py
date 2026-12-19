"""Verify the independent switches and long comparison cycles in the cubic mother."""

from itertools import combinations, groupby, product

from verify_three_moved_letters import (
    check,
    cycles,
    inverse,
    mul,
    orbit_labels,
    word_group,
)
from verify_universal_symmetric_extensions import check_lift, check_signs

Y0 = (2, 5, 0, 6, 1, 4, 14, 3, 10, 13, 8, 15, 9, 12, 7, 11)
Z0 = (1, 4, 7, 3, 0, 15, 6, 2, 9, 12, 5, 11, 8, 13, 14, 10)
TABLE = (
    (0, 2, 5, 4, 1, 6, 15, 3, 10, 13, 12, 9, 14, 7, 8, 11),
    (2, 5, 4, 1, 6, 14, 0, 3, 8, 10, 13, 12, 9, 7, 15, 11),
)


def disjoint(perms):
    return tuple(i * 16 + j for i, perm in enumerate(perms) for j in perm)


def validate(k, y, z):
    n = len(k)
    assert sorted(k) == list(range(n))
    assert mul(k, k) == mul(y, mul(k, z))
    assert orbit_labels(y, z)[1] == 1
    assert sum(len(cycles(a)) for a in (y, z, mul(inverse(y), z))) == n + 2
    assert word_group(n, k, z).countGenerators() == 0


def pure(bits):
    m = len(bits)
    y = disjoint([Y0] * m)
    z = disjoint([Z0] * m)
    k = disjoint(TABLE[i] for i in bits)
    r = list(range(len(k)))
    for i in range(m - 1):
        a = 16 * i + 5
        b = 16 * (i + 1) + 7
        r[a], r[b] = b, a
    u = mul(k, mul(r, inverse(k)))
    k1, z1 = mul(k, u), mul(z, r)
    validate(k1, y, z1)
    return k1, y, z1


def marker(b, y, z, i, j, count):
    assert b[i] == j
    n = len(b)
    x, t, f = n, n + 1, n + 2
    extra = list(range(n + 3, n + 3 + count))
    b = b + (t, x, f, *extra)
    y = y + (x, f, t, *extra)
    z = list(z) + [x, f, t, *extra]
    z[i], z[x] = z[x], z[i]
    z[j], z[t] = z[t], z[j]
    if extra:
        z[f] = extra[0]
        for a, c in zip(extra, extra[1:] + [t]):
            z[a] = c
    return b, y, tuple(z)


def make(bits):
    k, y0, z0 = pure(bits)
    n = len(k)
    y = tuple(range(n, 2 * n)) + tuple(range(n))
    z = inverse(z0) + tuple(n + i for i in y0)
    b = tuple(n + i for i in k) + inverse(k)
    b, y, z = marker(b, y, z, n + 3, 7, 3)
    b, y, z = marker(b, y, z, n + 16 + 7, 16 + 13, 1)
    assert len(z) == 2 * n + 10
    assert (len(z) - len(cycles(y))) % 2 == 0
    assert len(cycles(z)) == 14 * len(bits) + 1
    assert [len(c) for c in cycles(z) if len(c) > 5] == [7]
    k1 = mul(b, z)
    validate(k1, y, z)
    check_lift(y, z, k1)

    def power(p, r):
        out = tuple(range(len(p)))
        for _ in range(r):
            out = mul(out, p)
        return out

    a = power(z, 120)
    f = mul(y, mul(a, y))
    triple = power(mul(power(a, 3), f), 2)
    v = 2 * n + 2
    assert triple[v] == y[7] and triple[y[7]] == y[2] and triple[y[2]] == v
    assert sum(i != j for i, j in enumerate(triple)) == 3
    return b, y, z


def verify(m):
    charts = {bits: make(bits) for bits in product(range(2), repeat=m)}
    assert len({c[1:] for c in charts.values()}) == 1
    assert len({c[0] for c in charts.values()}) == 2**m
    for p, q in combinations(charts, 2):
        b, y, z = charts[p]
        c = charts[q][0]
        runs = [
            len(list(g)) for moved, g in groupby(a != v for a, v in zip(p, q)) if moved
        ]
        d, r = sum(runs), len(runs)
        assert sorted(len(f) for f in cycles(mul(b, c)) if len(f) > 1) == sorted(
            [12 * j + 1 for j in runs] * 2
        )
        assert check(b, c, y, z)[:3] == (10 * d - r, r, 10 * d - 2 * r)
    print(f"{m} blocks, {2**m} extensions, all comparisons verified")


if __name__ == "__main__":
    check_signs()
    for k in TABLE:
        validate(k, Y0, Z0)
    for m in range(2, 6):
        verify(m)
