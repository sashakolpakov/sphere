"""Recover a paired action from its two contact permutations and one return."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_gap_assembly import restrict
from verify_registration_blocks import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def check(U, stats):
    m = len(U) // 2
    A, B = range(m), range(m, 2 * m)
    J = cyc(2 * m, *((i, m + i) for i in A))

    def extend(p):
        return p + tuple(B)

    if any(min(C) >= m or max(C) < m for C in orbs(U)):
        return
    x, y = restrict(U, A), restrict(U, B)
    a = restrict(mul(J, U), A)
    k = c(mul(J, U)) - c(a)
    r = mul(x, y, inv(a))
    D = mul(U, extend(inv(x)))
    R = mul(D, extend(r))
    h = restrict(mul(J, D), A)
    w = mul(r, h)
    assert restrict(R, A) == r
    assert mul(R, extend(inv(r))) == D
    assert mul(h, x) == a
    assert mul(x, y, inv(x)) == w
    assert c(R) == c(r) and c(mul(J, R)) == k + c(U)
    L = []
    for i in B:
        j = U[i]
        while j >= m:
            j = U[j]
        L.append(j)
    big = [
        (1 << i) ^ (1 << U[i]) ^ (0 if i < m else 1 << (i - m)) for i in range(2 * m)
    ]
    small = [(1 << i) ^ (1 << x[i]) ^ (1 << L[i]) for i in A]
    assert rank(big) == m + rank(small)
    assert o(R, J) >= o(U, J)
    stats["transpose"] += 1
    if rank(small) < m or o(U, J) > 1:
        return
    assert o(R, J) == 1
    stats["connected"] += 1
    if c(r) + k + c(U) != m + 2:
        return
    assert c(R) + c(mul(J, R)) == m + 2
    stats["plane"] += 1
    ans = {}
    for i in A:
        j = D[i]
        if j < m:
            continue
        t = x[j - m]
        while j >= m:
            ans[j - m] = t
            t = w[t]
            j = D[j]
    assert tuple(ans[i] for i in A) == x
    T = tuple(range(2 * m))
    for i in A:
        if all(i not in C or i + m not in C for C in orbs(mul(R, T))):
            T = mul(T, cyc(2 * m, (i, i + m)))
    full = mul(R, T)
    assert c(full) == 1
    for M in (T, mul(T, J)):
        assert c(mul(full, M)) == 1 + 2 * m - c(M)


def main():
    stats = Counter()
    for m in range(1, 5):
        for U in permutations(range(2 * m)):
            check(U, stats)
    rng = Random(831)
    for m in range(5, 14):
        for _ in range(120):
            check(tuple(rng.sample(range(2 * m), 2 * m)), stats)
            P = tuple(rng.sample(range(m), m))
            Q = tuple(rng.sample(range(m), m))
            check(tuple(m + i for i in P) + Q, stats)
    print(stats)


if __name__ == "__main__":
    main()
