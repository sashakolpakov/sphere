"""Check a single action on paired letters against the ordinary mother."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_gap_assembly import restrict
from verify_register_first_return import hom
from verify_registration_blocks import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def check(U, stats):
    m = len(U) // 2
    J = cyc(2 * m, *[(i, i + m) for i in range(m)])
    if o(U, J) > 1:
        return
    if any(all(i < m for i in C) or all(i >= m for i in C) for C in orbs(U)):
        return
    A = restrict(U, range(m))
    B = restrict(U, range(m, 2 * m))
    a = restrict(mul(J, U), range(m))
    k = c(mul(J, U)) - c(a)
    q = mul(inv(a), A, B)
    ell = sum(U[i] < m for i in range(m, 2 * m))
    assert m - c(mul(inv(a), B, A)) + k <= 2 * ell - c(U)
    stats["distances"] += 1
    if c(q) + k + c(U) != m + 2:
        return
    assert m - c(mul(inv(A), inv(B), A, B)) <= 2 * ell - 2
    if o(a, q) > 1:
        return
    r = inv(a)
    y = q
    while c(r) > 1:
        i, j = next(
            (i, j)
            for L in orbs(y)
            for i in L
            for j in L
            if i < j and all(i not in X or j not in X for X in orbs(r))
        )
        z = cyc(m, (i, j))
        r = mul(z, r)
        y = mul(z, y)
        assert o(r, y) == 1
    assert c(mul(r, a)) + c(mul(r, a, q)) == m + c(q)
    L = cyc(4 * m, *[(i, i + m, i + 2 * m) for i in range(m)])
    t = list(range(4 * m))
    for i in range(m):
        t[3 * m + i], t[i], t[m + i], t[2 * m + i] = i, i + m, i + 2 * m, 3 * m + r[i]
    H = mul(L, tuple(U) + tuple(2 * m + i for i in r) + tuple(range(3 * m, 4 * m)))
    v = inv(t)
    p = mul(v, H)
    assert c(t) == 1 and c(p) == m + c(U)
    assert c(H) == m + k + c(mul(r, a))
    assert c(mul(t, H, v, v, H)) == c(mul(r, a, q))
    assert mul(inv(L), t, p)[: 2 * m] == U

    rows = [
        (i + 1,) + ((i - m + 1,) if i >= m else ()) + (-U[i] - 1,) for i in range(2 * m)
    ]
    new = [(i + 1, v[i] + 1, -p[i] - 1) for i in range(4 * m)]

    def nullity(n, words):
        return n - rank(mask(w) for w in words)

    def mask(w):
        ans = 0
        for i in w:
            ans ^= 1 << abs(i)
        return ans

    assert nullity(2 * m, rows) == nullity(4 * m, new)
    if m <= 3:
        assert hom(2 * m, rows, {}) == hom(4 * m, new, {})
    stats["converses"] += 1


def ordinary(P, Q):
    m = len(P)
    U = tuple(m + i for i in P) + Q
    J = cyc(2 * m, *[(i, i + m) for i in range(m)])
    assert mul(J, U) == P + tuple(m + i for i in Q)
    assert c(U) == c(mul(P, Q))
    assert restrict(U, range(m)) == mul(Q, P)
    assert restrict(U, range(m, 2 * m)) == mul(P, Q)
    return U


def main():
    rng = Random(219)
    stats = Counter()
    for m in range(1, 4):
        for u in permutations(range(2 * m)):
            check(u, stats)
    for m in range(4, 13):
        p = cyc(m, tuple(range(m)))
        for _ in range(160):
            check(ordinary(p, tuple(rng.sample(range(m), m))), stats)
            check(tuple(rng.sample(range(2 * m), 2 * m)), stats)
    print(stats)


if __name__ == "__main__":
    main()
