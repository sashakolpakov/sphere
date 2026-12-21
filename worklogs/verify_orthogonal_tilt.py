"""Exact determinant tilt and conditional probabilities over rational orthogonal matrices."""

from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import factorial

from verify_residue_complements import cycles, inv


def det(a):
    a = [list(w) for w in a]
    t = Q(1)
    for j in range(len(a)):
        k = next((i for i in range(j, len(a)) if a[i][j]), None)
        if k is None:
            return Q(0)
        if k != j:
            t = -t
            a[j], a[k] = a[k], a[j]
        t *= a[j][j]
        for i in range(j + 1, len(a)):
            x = Q(a[i][j], a[j][j])
            for h in range(j + 1, len(a)):
                a[i][h] -= x * a[j][h]
    return t


def minor(a, idx):
    return det([[a[i][j] for j in idx] for i in idx])


def diff(u, r):
    return [[int(i == j) - v for j, v in enumerate(u[r[i]])] for i in range(len(r))]


def pdet(u, r):
    a = diff(u, r)
    for d in reversed(range(len(r))):
        v = sum(minor(a, idx) for idx in combinations(range(len(r)), d))
        if v:
            assert v > 0
            return d, v


def s(u, g):
    return len(u) * minor(diff(u, g), range(1, len(u)))


def orth(u):
    assert all(sum(row) == 1 for row in u)
    for i, x in enumerate(u):
        for j, y in enumerate(u):
            assert sum(a * b for a, b in zip(x, y, strict=True)) == int(i == j)


def reflection(n):
    v = tuple(range(1, n)) + (-n * (n - 1) // 2,)
    h = sum(x * x for x in v)
    return [
        [int(i == j) - Q(2 * x * y, h) for j, y in enumerate(v)]
        for i, x in enumerate(v)
    ]


def check(u):
    n = len(u)
    orth(u)
    gs = list(permutations(range(n)))
    wt = {g: s(u, g) for g in gs}
    assert min(wt.values()) >= 0 and sum(wt.values()) == factorial(n)
    positive = {g: x for g, x in wt.items() if x}
    offsets = gs if n <= 4 else gs[::9]
    marg = {}
    for r in offsets:
        d, v = pdet(u, r)
        target = d + 1
        ri = inv(r)
        counts = {g: len(cycles(tuple(ri[i] for i in g))) for g in positive}
        assert max(counts.values()) == target
        hits = {g: x for g, x in positive.items() if counts[g] == target}
        assert sum(hits.values()) == factorial(n) * v / factorial(target)
        marg[r] = (target, hits, v)
    for i, h in product(range(n), repeat=2):
        alpha = 1 - u[h][i]
        matches = {g: x for g, x in positive.items() if g[i] == h}
        mass = sum(matches.values())
        assert mass == alpha * factorial(n) / (n - 1)
        if not alpha:
            continue
        w = [
            [a + row[i] * u[h][j] / alpha for j, a in enumerate(row) if j != i]
            for k, row in enumerate(u)
            if k != h
        ]
        orth(w)

        def shrink(g, i=i, h=h):
            return tuple(v - int(v > h) for j, v in enumerate(g) if j != i)

        for g, x in matches.items():
            assert x == n * alpha * s(w, shrink(g)) / (n - 1)
        for r, (t, hits, v) in marg.items():
            k = r.index(h)
            rr = list(r)
            rr[i], rr[k] = rr[k], rr[i]
            dnew, vnew = pdet(w, shrink(rr))
            cond = sum(hits.get(g, 0) for g in matches) / mass
            ratio = cond * factorial(t) / v
            if k == i:
                d = t - 1
                a = diff(u, r)
                leverage = (
                    sum(minor(a, idx) for idx in combinations(range(n), d) if i in idx)
                    / v
                )
                assert ratio == t * leverage / alpha
            else:
                assert ratio <= 2
            if cond:
                assert dnew + 1 == t - int(k == i)
                assert cond == vnew / factorial(dnew + 1)
            else:
                assert dnew + 1 < t - int(k == i)
    return len(positive)


def main():
    samples = 0
    for n in range(2, 6):
        e = tuple(range(n))
        u = reflection(n)
        for w in (u, u[1:] + u[:1], [[Q(i == j) for j in e] for i in e]):
            samples += check(w)
    print("Positive determinant completions checked", samples)


if __name__ == "__main__":
    main()
