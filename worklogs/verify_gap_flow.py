"""Check the linear flow map including gaps without a root."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_registration_blocks import rank
from verify_two_hub_rotations import c, cyc, inv, mul, orbs


def check(r, stats):
    n = len(r)
    m = n // 3
    J = cyc(n, *[(i, i + m) for i in range(m)])
    U = list(r)
    for part in orbs(r):
        C = [i for i in part if i >= 2 * m]
        for i in C:
            j = i
            while r[j] < 2 * m:
                j = r[j]
            U[j] = i
    U = tuple(U)
    L = orbs(U)
    UA = cyc(n, *[tuple(i for i in part if not m <= i < 2 * m) for part in L])
    UB = cyc(n, *[tuple(i for i in part if i >= m) for part in L])
    D = mul(inv(U), J, UA, J, UB, J)
    M = [
        (1 << i) ^ (1 << U[i] if U[i] < 2 * m else 0) ^ (1 << (i - m) if i >= m else 0)
        for i in range(2 * m)
    ]
    if rank(M) < 2 * m:
        return
    f = [None] * n
    for j, part in enumerate(orbs(D)):
        for i in part:
            f[i] = 1 << j
    a = [f[i + m] for i in range(m)]
    b = f[:m]
    v, w = inv(U), inv(UB)
    cc = [f[v[i + m]] for i in range(m)]
    d = [f[J[w[i + m]]] for i in range(m)]
    eta = [a[i] ^ b[i] ^ cc[i] ^ d[i] for i in range(m)]
    V = mul(UA, UB)
    for i in range(m):
        assert f[v[i]] == a[i]
    labels = d + b + f[2 * m :]
    for i in range(m):
        assert labels[inv(V)[i]] == cc[i]
        assert labels[inv(V)[m + i]] == d[i]
        assert labels[inv(V)[2 * m + i]] == f[v[2 * m + i]]

    for part in L:
        flow = 0
        for i in part:
            if i < 2 * m:
                flow ^= eta[i % m]
        assert not flow
    groups = orbs(U, J)
    for G in groups:
        variables = sum(i < m for i in G)
        gaps = sum(part[0] in G for part in L)
        dimension = len({f[i] for i in G})
        assert rank(eta[i] for i in G if i < m) == dimension - 1
        assert dimension <= variables - gaps + 2
    g = len(L) - m
    assert c(D) <= 2 * len(groups) - g
    stats["full rank"] += 1
    stats["internal"] += int(g > 0)
    stats["saturated"] += int(c(D) == 2 * len(groups) - g)
    stats["strict"] += int(c(D) < 2 * len(groups) - g)


def main():
    stats = Counter()
    for r in permutations(range(6)):
        check(r, stats)
    rng = Random(209)
    for m in range(3, 13):
        for _ in range(210):
            check(tuple(rng.sample(range(3 * m), 3 * m)), stats)
    assert min(stats.values()) > 0
    print(stats)


if __name__ == "__main__":
    main()
