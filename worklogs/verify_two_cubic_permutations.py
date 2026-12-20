"""Verify the two-layer cube substitution and the two joined actions."""

from fractions import Fraction

from verify_five_directed_returns import parts
from verify_two_cubic_orthogonality import (
    add,
    det,
    diag,
    inverse,
    mm,
    transpose,
)
from verify_two_cubic_orthogonality import check as orthogonal
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def check(A, B, J):
    n = len(J)
    idx = range(n)
    Q = mul(inv(B), A)
    P = mul(A, B, A)
    rho = mul(inv(J), inv(A), inv(B))
    K = mul(A, J, inv(A))
    W = (*range(n, 2 * n), *rho)
    C = mul(A, inv(rho)) + tuple(n + i for i in mul(B, inv(rho)))
    D = mul(W, W, C, W)
    assert cycles(mul(C, D)) == cycles(D) == cycles(J)
    assert P == mul(inv(A), inv(Q), A)
    pj, qj = mul(P, J), mul(Q, J)
    assert C == pj + tuple(n + i for i in qj)
    assert len(parts(C, D)) == 1
    assert len(parts(P, J, mul(inv(A), J, A))) == 1
    assert cycles(C) + 2 * cycles(J) == 2 * n + 2
    assert mul(Q, inv(P)) == mul(B, inv(A)) == mul(qj, inv(pj))
    if cycles(Q) == 1:
        assert cycles(mul(Q, J)) + cycles(J) == n + 1
        assert cycles(mul(inv(Q), K)) + cycles(K) == n + 1

    a, b = len(parts(A, B)), len(parts(qj, pj))
    d = cycles(A) + cycles(B)
    g1 = n + 2 * a - d - cycles(Q)
    g2 = n + 2 * b - cycles(qj) - cycles(pj) - cycles(Q)
    rank = cycles(Q) - a - b + 1
    assert min(g1, g2, rank) >= 0 and g1 % 2 == g2 % 2 == 0
    assert 2 * cycles(J) - d == g1 + g2 + 2 * rank

    # Substitute signed letters in every ordered relator.
    z = [None] * (2 * n)
    for i in idx:
        z[rho[i]] = i + 1
        z[n + rho[B[i]]] = -n - i - 1

    def row(i):
        return z[inv(C)[i]], z[W[i]], z[W[W[i]]]

    for i in idx:
        assert row(n + i) == (-n - B[i] - 1, i + 1, -n - inv(B)[i] - 1)
        assert row(inv(A)[i]) == (A[i] + 1, -n - K[i] - 1, inv(A)[i] + 1)
    h = orthogonal(A, B, K)
    assert h
    orbits = parts(A) + [[n + i for i in c] for c in parts(B)]
    e = [[int(i in c) for c in orbits] for i in range(2 * n)]
    level = diag([3 // len(c) for c in orbits])
    f = diag([1] * (2 * n))
    for i in idx:
        f[i][n + K[i]] = f[n + i][i] = 1
    m = add(f, mm(e, level, transpose(e)), -1)
    assert det(m) == h
    o = add(diag([2] * d), mm(transpose(e), inverse(m), e, level))
    classes = {tuple(Fraction(x) % 1 for x in col) for col in transpose(o)}
    assert len(classes) <= h
    tr = sum(o[i][i] for i in range(d))
    assert g1 + g2 + 2 * rank <= tr <= 3 * h * h * (h - 1)
    if h == 3:
        assert tr == 0
    return h


def main():
    a = perm(4, (1, 2, 3))
    b = perm(4, (0, 1, 2))
    assert check(a, b, b) == 3
    assert check(a, b, perm(4, (2, 3))) == 12
    a = perm(5, (2, 3, 4))
    b = perm(5, (1, 2, 3))
    assert check(a, a, perm(5, (0, 2), (1, 3))) == 9
    assert check(a, b, perm(5, (0, 2))) == 36
    assert check(a, perm(5, (0, 1, 2)), perm(5)) == 135
    print("Positive cube words and trace bound verified, including disconnected pairs.")


if __name__ == "__main__":
    main()
