"""Check the order-three response and both determinant leading terms exactly."""

from fractions import Fraction as Fr
from math import prod

from verify_five_directed_returns import parts
from verify_two_cubic_banks import det
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def solve(M, rhs):
    n = len(M)
    a = [list(map(Fr, r + s)) for r, s in zip(M, rhs, strict=True)]
    for j in range(n):
        k = next(k for k in range(j, n) if a[k][j])
        a[k], a[j] = a[j], a[k]
        a[j] = [x / a[j][j] for x in a[j]]
        for i in range(n):
            if i != j:
                a[i] = [x - a[i][j] * y for x, y in zip(a[i], a[j], strict=True)]
    return [r[n:] for r in a]


def check(K, T, expected, plane):
    n = len(K)
    assert mul(K, K, K) == perm(n)
    U = mul(T, inv(K))
    V = mul(inv(K), inv(T))
    W = mul(U, V, U, inv(mul(V, U, V)))
    assert W == mul(T, T) and K == mul(V, U)
    N = mul(T, K)
    assert mul(inv(N), U) == K
    assert cycles(N) == cycles(V)
    assert cycles(W) == sum(1 + int(len(X) % 2 == 0) for X in parts(T))
    orbits = parts(K)
    w = [3 // len(C) for C in orbits]
    owner = {i: j for j, C in enumerate(orbits) for i in C}
    M = [
        [int(K[i] == j) + int(K[K[i]] == j) - int(T[i] == j) for j in range(n)]
        for i in range(n)
    ]
    m = det(M)
    assert m % 2
    rhs = [[w[j] * int(i in C) for j, C in enumerate(orbits)] for i in range(n)]
    X = solve(M, rhs)
    cols = [
        [sum(X[i][j] for i in C) - 2 * int(k == j) for k, C in enumerate(orbits)]
        for j in range(len(orbits))
    ]
    alpha = tuple(col.index(1) for col in cols)
    assert all(sum(abs(x) for x in col) == 1 for col in cols)
    assert alpha == expected and all(w[j] == w[t] for j, t in enumerate(alpha))

    ev = [a for a in parts(alpha) if len(a) % 2 == 0]
    J = []
    for C in parts(T):
        if len(C) % 2:
            continue
        row = [0] * len(orbits)
        for k, i in enumerate(C):
            row[owner[i]] += (-1) ** k
        J.append(row)
    assert len(ev) == len(J)
    assert all(row[i] == -row[alpha[i]] for row in J for i in alpha)
    d = det([[row[C[0]] for C in ev] for row in J])
    b = sum(w[C[0]] == 3 for C in ev)
    oT, oa = cycles(T) - len(J), cycles(alpha) - len(ev)
    assert d and (2**oT) * d * d * (3**b) == m * (2**oa)
    lhs = 2**oT * det(
        [[sum(u * v * c for u, v, c in zip(s, r, w)) for s in J] for r in J]
    )
    rhs = m * 2**oa * prod(map(len, ev))
    assert lhs == rhs
    # Direct evaluations of the determinant polynomial, away from its zero.
    for t in (-2, -1, 1, 2):
        first = [
            [
                int(i == j)
                + int(T[i] == j)
                + t * w[owner[j]] * int(owner[i] == owner[j])
                for j in range(n)
            ]
            for i in range(n)
        ]
        second = [
            [
                int(i == j) - (1 + t) * (2 * int(i == j) + int(i == alpha[j]))
                for j in range(len(alpha))
            ]
            for i in range(len(alpha))
        ]
        assert det(first) == m * det(second)
    diff = oa - oT + sum(len(C) - 2 + len(C) % 2 for C in parts(alpha))
    assert cycles(K) - cycles(W) == diff >= 0
    assert transitive(K, T) == transitive(inv(N), U)
    assert (transitive(K, T) and cycles(U) + cycles(V) + cycles(W) == n + 2) == plane
    if plane:
        assert diff == 0 and cycles(inv(N)) + cycles(U) + cycles(K) == n + 2
        assert mul(alpha, alpha) == perm(len(alpha))


def main():
    # Redirect one arrow per K triple by any permutation. Two rows of M
    # remain singleton pivots, and the response is the inverse permutation.
    for sig in ((0,), (1, 0), (1, 2, 0), (1, 2, 3, 0), (1, 0, 3, 4, 5, 2, 6)):
        n = 3 * len(sig)
        K = perm(n, *[(i, i + 1, i + 2) for i in range(0, n, 3)])
        T = list(K)
        for i, j in enumerate(sig):
            T[3 * i + 2] = 3 * j
        check(K, tuple(T), inv(sig), len(sig) <= 2)
    # Weight-three fixed coordinates, including a pair with determinant 3.
    check((0,), (0,), (0,), True)
    check((0, 1), (1, 0), (1, 0), True)
    print(
        "Order-three response, odd and even factors, exact determinant and plane recovery verified."
    )


if __name__ == "__main__":
    main()
