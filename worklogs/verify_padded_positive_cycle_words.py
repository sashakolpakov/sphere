"""Padding of positive presentations into the middle coefficient."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_three_letter_square_root import c, inv, mul, orbits, rank2

S3 = tuple(permutations(range(3)))
ONE = S3[0]


def clock(n):
    return tuple(range(1, n)) + (0,)


def prefix(a, v):
    return c(a) + c(mul(v, inv(a))) == len(a) + 1


def accepts(p, q, v):
    return (
        c(p) == c(q)
        and prefix(p, v)
        and prefix(mul(inv(q), p, q), v)
        and c(mul(v, inv(p), q)) == 1
    )


def index(p):
    a = [None] * len(p)
    for j, block in enumerate(orbits(p)):
        for i in block:
            a[i] = j
    return a


def integrate(t, p, d, left):
    """Integrate d_i=h_i h_(p i)^-1 or d_i=h_(p^-1 i)^-1 h_i."""
    h = [None] * len(t)
    h[0] = ONE
    steps = 0
    while None in h:
        steps += 1
        assert steps <= len(h)
        for i, v in enumerate(h):
            if v is None:
                continue
            h[t[i]] = v
            h[p[i]] = mul(inv(d[i]), v) if left else mul(v, d[p[i]])
    assert h[0] == ONE
    for i, v in enumerate(h):
        assert h[t[i]] == v
        assert h[p[i]] == (mul(inv(d[i]), v) if left else mul(v, d[p[i]]))
    return tuple(h)


def check(p, q, rng, cnt):
    m = len(p)
    n = 2 * m + 1
    v = clock(n)
    e = tuple((i + m + 1) % n for i in range(n))
    assert mul(e, e) == v and c(e) == 1
    pi = p + tuple(range(m, n))
    Q = q + tuple(range(m, n))
    T = mul(v, inv(pi))
    F = mul(Q, e)
    P = mul(inv(F), pi, F)
    R = mul(inv(Q), inv(T))
    assert c(T) + c(pi) == c(T) + c(Q) == n + 1 and c(R) == 1
    assert mul(e, e, Q, e) == mul(inv(R), e, P)
    assert c(P) + c(Q) + c(R) + c(mul(P, Q, R)) == 2 * n + 2
    assert all(index(T)[P[i]] == index(T)[i] for i in range(n))
    assert mul(F, P, inv(F)) == pi
    cnt["permutation tests"] += 1

    a = index(p)
    words = [tuple(a[i] + 1 for i in cycle) for cycle in orbits(q)]
    rows = [(i + 1, F[i] + 1, e[F[i]] + 1, -1 - P[i]) for i in range(n)]
    assert rank2(n, rows) == 1 + rank2(c(p), words)
    ai = index(pi)
    qi = inv(Q)
    generated = set()
    z_candidates = (
        product(S3, repeat=c(p))
        if c(p) <= 3
        else (tuple(rng.choices(S3, k=c(p))) for _ in range(10))
    )
    for z in z_candidates:
        if any(mul(*(z[i - 1] for i in w)) != ONE for w in words):
            continue
        z = z + (ONE,) * (m + 1)
        d = tuple(z[ai[i]] for i in range(n))
        h = integrate(T, Q, d, False)
        for b in S3:
            if mul(b, b) != ONE:
                continue
            x = tuple(mul(h[i], b, inv(h[e[i]])) for i in range(n))
            assert all(mul(x[i], x[F[i]], x[e[F[i]]]) == x[P[i]] for i in range(n))
            assert x not in generated
            generated.add(x)
            g = tuple(mul(x[i], x[e[i]]) for i in range(n))
            h2 = integrate(T, pi, g, True)
            assert h2 == h
            assert all(mul(inv(h2[i]), x[i], h2[e[i]]) == b for i in range(n))
            assert all(mul(inv(h2[qi[i]]), h2[i]) == d[i] for i in range(n))
            cnt["S3 substitutions"] += 1
            cnt["noncommuting images"] += any(
                mul(u, w) != mul(w, u) for u, w in product(x, repeat=2)
            )
    if m <= 2:
        direct = {
            x
            for x in product(S3, repeat=n)
            if all(mul(x[i], x[F[i]], x[e[F[i]]]) == x[P[i]] for i in range(n))
        }
        assert direct == generated


def main():
    rng = Random(71)
    total = Counter()
    for m in range(1, 7):
        v = clock(m)
        cnt = Counter()
        for p in permutations(range(m)):
            if not prefix(p, v):
                continue
            for q in permutations(range(m)):
                if accepts(p, q, v):
                    check(p, q, rng, cnt)
        print(m, dict(cnt))
        total.update(cnt)
    assert total["noncommuting images"]
    p = (0, 2, 3, 1)
    q = (1, 2, 0, 3)
    clocks = [v for v in permutations(range(4)) if c(v) == 1]
    assert any(prefix(p, v) and prefix(mul(inv(q), p, q), v) for v in clocks)
    assert not any(accepts(p, q, v) for v in clocks)
    assert mul(p, inv(q), inv(p), q) == (1, 0, 3, 2)


if __name__ == "__main__":
    main()
