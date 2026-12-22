"""Check the determinant and its parity identity against the original two-layer equations."""

from itertools import combinations, permutations, product
from math import prod
from random import Random

from verify_local_pair_slopes import (
    INV,
    cycles,
    det,
    eliminate,
    mul,
    permutation,
    plane,
    power,
    word,
)


def parts(n, lo=1):
    if n == 0:
        yield ()
    for i in range(lo, n + 1):
        for tail in parts(n - i, i):
            yield (i,) + tail


def pairs(n):
    for shape in parts(n):
        start = 0
        rows = []
        for t in shape:
            rows.append(list(range(start, start + t)))
            start += t
        p = permutation(rows)
        h = mul(p, p)
        for u in permutations(range(n)):
            if plane(h, u):
                yield p, u


def jacobian(p, k, cs, ab):
    n = len(p)
    rows = []
    for cycle, (a, b) in zip(cs, ab, strict=True):
        for i in cycle[1:]:
            row = [0] * n
            row[i] += 1
            row[p[i]] += 1
            row[k[i]] -= 1
            row[p[k[i]]] -= 1
            rows.append(row)
        row = [0] * n
        for i in cycle:
            row[i] += a
        i = cycle[0]
        row[i] += b
        row[p[i]] += b
        rows.append(row)
    return det(rows)


def check(p, u, rng):
    k = mul(p, u)
    cs = cycles(k)
    even, odd = ([c for c in cycles(p) if len(c) % 2 == par] for par in (0, 1))
    rows = len(cs)
    r = len(even)
    t = len(odd)
    l = [
        [sum((-1) ** i for i, x in enumerate(orbit) if x in c) for orbit in even]
        for c in cs
    ]
    o = [[len(set(orbit) & set(c)) for orbit in odd] for c in cs]
    aug = [row + [int(i == j) for j in range(rows)] for i, row in enumerate(l)]
    echelon, _, rank = eliminate(aug, r)
    h = [row[r:] for row in echelon[rank:]]
    assert 1 <= len(h) <= min(len(cycles(u)), len(cycles(mul(mul(p, p), u))))
    parity = [[sum(o[i][j] * x[i] for i in range(rows)) for j in range(t)] for x in h]
    for x, xo in zip(h, parity, strict=True):
        for y, yo in zip(h, parity, strict=True):
            assert (
                sum(len(c) * a * b for c, a, b in zip(cs, x, y, strict=True))
                - sum(a * b for a, b in zip(xo, yo, strict=True))
            ) % 2 == 0
    bases = [(s, det([l[i] for i in s]) ** 2) for s in combinations(range(rows), r)]
    full = min(len(cycles(u)), len(cycles(mul(mul(p, p), u)))) == 1
    if full:
        assert rows <= r + 1
        if rows == r + 1 and t <= 1:
            assert all(w == 1 for _, w in bases)
            take = [(1, 0)] * (rows - 1) + [(1, (2 ** (1 - t) - len(p)) // 2)]
            assert abs(jacobian(p, k, cs, take)) == 1
    for ab in [
        [(1, 0)] * rows,
        [(1, -1)] * rows,
        [rng.choice([(1, 2), (3, -1), (1, -1), (0, 1), (-1, 2), (2, 1)]) for _ in cs],
    ]:
        actual = abs(jacobian(p, k, cs, ab))
        val = sum(
            weight
            * prod(
                a if j in s else len(cs[j]) * a + 2 * b for j, (a, b) in enumerate(ab)
            )
            for s, weight in bases
        )
        assert actual * 2 ** max(0, rows - r) == abs(val) * 2**t, (
            p,
            u,
            l,
            o,
            ab,
            val,
            actual,
        )
        if full and rows == r + 1 and t <= 1:
            val = len(p) * prod(a for a, _ in ab) + sum(
                2 * b * prod(x for x, _ in ab[:i] + ab[i + 1 :])
                for i, (_, b) in enumerate(ab)
            )
            assert 2 * actual == 2**t * abs(val)
        if actual:
            index = prod(abs(echelon[i][i]) for i in range(r))
            assert rank == r and actual % (index**2) == 0
            assert actual % 2 == 0 or (
                rows >= r + t and sum(len(c) % 2 for c in cs) >= t
            )


def compare_s3(p, u):
    """Map-to-S3 counts from actual D=1 letters and the product-of-powers presentation."""
    k = mul(p, u)
    cs = cycles(k)
    cp = cycles(p)
    o = sum(len(c) % 2 for c in cp)
    if o > 1 or len(cs) != len(cp) - o + 1:
        return 0
    for a in [(1,) * len(cs), (0,) * len(cs), tuple(2 + i % 2 for i in range(len(cs)))]:
        count = 0
        for zs in product(range(6), repeat=len(cp)):
            if any(len(c) % 2 and INV[z] != z for c, z in zip(cp, zs, strict=True)):
                continue
            es = [None] * len(p)
            for c, z in zip(cp, zs, strict=True):
                for i, j in enumerate(c):
                    es[j] = INV[z] if i % 2 else z
            if all(
                not power(word(*(es[i] for i in c[::-1])), s)
                for c, s in zip(cs, a, strict=True)
            ):
                count += 1
        exps = a + (2,) * o
        expected = sum(
            not word(*ys)
            and all(not power(y, s) for y, s in zip(ys, exps, strict=True))
            for ys in product(range(6), repeat=len(exps))
        )
        assert count == expected
    return 3


def main():
    rng = Random(5638)
    ct = 0
    group = 0
    for n in range(1, 8):
        for p, u in pairs(n):
            check(p, u, rng)
            if n <= 6 and min(len(cycles(u)), len(cycles(mul(mul(p, p), u)))) == 1:
                group += compare_s3(p, u)
            ct += 1
    print(group, "group checks")
    print(ct, "orbit patterns passed,", 3 * ct, "direct determinants")


if __name__ == "__main__":
    main()
