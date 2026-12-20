"""Exact calculations for the integral transformation on K,T."""

from fractions import Fraction
from random import Random

from verify_braid_order_three import solve
from verify_five_directed_returns import parts
from verify_two_cubic_banks import det
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def mat(k):
    return [[int(i == j) for j in k] for i in range(len(k))]


def transpose(a):
    return [list(r) for r in zip(*a, strict=True)]


def plus(a, b, t=1):
    return [
        [x + t * y for x, y in zip(r, s, strict=True)]
        for r, s in zip(a, b, strict=True)
    ]


def minus(a, b):
    return plus(a, b, -1)


def prod(a, b, *more):
    bt = transpose(b)
    c = [[sum(x * y for x, y in zip(r, s, strict=True)) for s in bt] for r in a]
    return c if not more else prod(c, *more)


def rank(a):
    rows = [[Fraction(t) for t in r] for r in a]
    i = 0
    for j in range(len(rows[0])):
        h = next((r for r in range(i, len(a)) if rows[r][j]), None)
        if h is None:
            continue
        rows[i], rows[h] = rows[h], rows[i]
        for r in range(i + 1, len(rows)):
            if rows[r][j]:
                c = rows[r][j] / rows[i][j]
                rows[r] = [x - c * y for x, y in zip(rows[r], rows[i], strict=True)]
        i += 1
    return i


def check(k, t):
    n = len(k)
    I = mat(perm(n))
    K, T = map(mat, (k, t))
    K2 = prod(K, K)
    K3 = prod(K2, K)
    N = plus(K, K2)
    A = plus(plus(I, K), transpose(K))
    M = minus(N, T)
    if not det(M):
        return
    D = solve(M, A)
    R = minus(D, transpose(N))
    assert prod(transpose(R), A, R) == A
    assert all(sum(r) == 1 for r in R)
    assert prod(T, D) == plus(I, prod(N, R))
    diffs = [minus(T, K), minus(T, K2), minus(prod(T, T), K3)]
    mats = [
        prod(transpose(K), minus(prod(K3, R), I)),
        prod(K, minus(R, I)),
        prod(M, minus(prod(R, K3, R), I)),
    ]
    gs = [mul(inv(k), t), mul(inv(k), inv(k), t), mul(inv(k), inv(k), inv(k), t, t)]
    u, v = mul(t, inv(k)), mul(k, k, inv(t))
    w = mul(t, t, inv(k), inv(k), inv(k))
    h = 2 * sum(len(o) % 3 == 0 for o in parts(k))
    assert rank(A) == n - h
    for b, right, p, g in zip(diffs, mats, (u, v, w), gs, strict=True):
        assert prod(b, D) == right
        assert n - rank(b) == cycles(p)
        basis = [[int(i in c) for c in parts(g)] for i in range(n)]
        assert not any(any(row) for row in prod(b, basis))
        extra = rank([a + x for a, x in zip(A, prod(M, basis), strict=True)]) - rank(A)
        assert n - rank(right) - h + extra == cycles(p)
    if det(M) == 1 and len(parts(k)) == 1 and n % 3:
        assert det(D) == 3 and det(A) == 3
        assert all(x.denominator == 1 for r in R for x in r)
        assert transpose(solve(transpose(D), transpose(plus(I, prod(N, R))))) == T

        for j in range(1, n):
            e = [[int(i == 0) - int(i == j)] for i in range(n)]
            z = solve(M, e)
            delta = prod(transpose(z), A, z)[0][0]
            new = mul(perm(n, (0, j)), t)
            m2 = minus(N, mat(new))
            assert det(m2) == abs(delta) / 2
            if abs(delta) == 2:
                reflection = plus(I, prod(z, transpose(z), A), -2 / delta)
                r2 = prod(reflection, R)
                assert plus(transpose(N), r2) == solve(m2, A)
                assert det(plus(transpose(N), r2)) == 3


def main():
    rng = Random(889)
    for n in (1, 2, 3, 4, 5, 6, 7, 8, 9, 11):
        k = perm(n, tuple(range(n)))
        check(k, mul(k, k))
        for _ in range(4):
            t = tuple(rng.sample(range(n), n))
            check(k, t)
            check(tuple(rng.sample(range(n), n)), t)
    print(
        "Integral inverse and all three fixed-space identities, including singular corrections, checked."
    )


if __name__ == "__main__":
    main()
