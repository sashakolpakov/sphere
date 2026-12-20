"""Trace the two-bank square and check the integral presentation formula."""

from fractions import Fraction as Fr
from random import Random

from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def det(rows):
    a = [list(map(Fr, row)) for row in rows]
    out = Fr(1)
    for j in range(len(a)):
        k = next((k for k in range(j, len(a)) if a[k][j]), None)
        if k is None:
            return 0
        if k != j:
            a[j], a[k] = a[k], a[j]
            out = -out
        out *= a[j][j]
        for i in range(j + 1, len(a)):
            if a[i][j]:
                factor = a[i][j] / a[j][j]
                a[i] = [x - factor * y for x, y in zip(a[i], a[j])]
    return abs(out)


def difference(x, a, y):
    return [u - a * v for u, v in zip(x, y, strict=True)]


def lattice(C):
    # Unimodular column operations accumulate a basis for the integer kernel.
    n = len(C[0])
    basis = [[int(i == j) for i in range(n)] for j in range(n)]
    index = 1
    for row in C:
        v = [dot(row, b) for b in basis]
        if not any(v):
            return 0, []
        j = 0
        for k in range(1, len(v)):
            while v[k]:
                d = v[j] // v[k]
                v[j], v[k] = v[k], v[j] - d * v[k]
                basis[j], basis[k] = basis[k], difference(basis[j], d, basis[k])
        index *= abs(v[j])
        basis.pop(j)
    return index, basis


def compressed(g, h, p):
    a, b, c = parts(g), parts(h), parts(p)
    M = [[int(i in S) for S in a] + [-int(i in S) for S in b] for i in range(len(p))]
    C = [[sum(M[i][j] for i in cycle) for j in range(len(a) + len(b))] for cycle in c]
    index, L = lattice(C)
    if not index:
        return 0
    coeff = [Fr(len(X), 3) for X in a + b]
    f = coeff.count(Fr(1, 3))
    B = []
    for v in L:
        delta = [dot(r, v) for r in M]
        y = [0] * len(p)
        for cyc in c:
            for i in cyc[:-1]:
                y[p[i]] = y[i] - delta[i]
        assert all(y[i] - y[p[i]] == delta[i] for i in range(len(p)))
        out = [sum(y[i] for i in S) for S in a] + [-sum(y[p[i]] for i in S) for S in b]
        for j, t in enumerate(v):
            out[j] += (-1 if j < len(a) else 2) * coeff[j] * t
        assert 2 * dot(v, out) == sum(d * t * t for d, t in zip(coeff, v))
        B.append([dot(w, out) for w in L])
    val = det(B) * 3**f
    assert int(val) == val
    return val * index**2


def tree_blocks(g, h, p, R, A, J):
    L = mul(inv(R), J)
    O = mul(p, L)
    assert O == inv(mul(h, g)) and cycles(O) == 1
    assert mul(h, A, inv(h)) == inv(O) and mul(h, J, inv(h)) == A
    (S,) = [a for a in parts(R) if len(a) > 1]
    assert all(len(set(S).intersection(X)) == 1 for X in parts(p) + parts(L))

    def orbit(t, i):
        block = [i]
        while t[block[-1]] != i:
            block.append(t[block[-1]])
        return block

    left = [orbit(p, p[s]) for s in S]
    right = [orbit(L, s) for s in S]
    I = [[h[i] for i in block] for block in left]
    D = [[inv(h)[i] for i in block] for block in right]
    for lists in (list(reversed(I)), D):
        chain = [i for block in lists for i in block]
        assert all(O[t] == s for s, t in zip(chain, chain[1:] + chain[:1]))
    expected = {}
    for a, b, c, d in zip(left, right, I, D):
        expected.update(zip(a, c))
        assert h[c[-1]] == d[0]
    for b, d in zip(right, D):
        assert all(expected[t] == s for s, t in zip(b, d))

    reverse = inv(R)
    assert cycles(mul(p, inv(reverse))) == cycles(mul(reverse, L)) == 1


def check(g, h, p, R=None):
    n = len(p)
    assert mul(g, g, g) == mul(h, h, h) == perm(n)
    K = g + tuple(n + i for i in h)
    T = tuple(range(n, 2 * n)) + p
    U, V = mul(T, inv(K)), mul(K, K, inv(T))
    W = mul(U, V, U, inv(mul(V, U, V)))
    Y = mul(inv(W), U)
    assert W == mul(T, T)
    assert V == mul(T, Y, inv(T))
    assert mul(Y, K, U) == mul(K, K)
    counts = (cycles(p), cycles(mul(p, h, g)), cycles(mul(p, inv(h), inv(g))))
    assert counts == (cycles(W) // 2, cycles(Y), cycles(U))
    assert list(mul(T, T)[:n]) == list(p)

    # Expand the literal two successive square rows, preserving factor order.
    rhs = []
    for i in range(n):
        assert U[K[i]] == n + i
        assert U[K[n + i]] == p[i]
        w = [a for j in (K[n + i], K[K[n + i]]) for a in (K[j - n], K[K[j - n]])]
        assert w == [g[h[i]], g[g[h[i]]], g[h[h[i]]], g[g[h[h[i]]]]]
        rhs.append(w)
    if R is not None:
        A = mul(g, h)
        b = mul(inv(h), g, h)
        J = mul(b, h)
        m = (n + 1) // 2
        assert p == mul(A, R)
        assert cycles(A) == cycles(J) == 1
        assert cycles(R) == cycles(mul(inv(R), J)) == cycles(p) == m
        assert counts == (m, m, m)
        if m > 1:
            tree_blocks(g, h, p, R, A, J)
        for i, w in enumerate(rhs):
            assert [inv(A)[j] for j in w] == [i, b[i], h[i], J[i]]
    expected = det(
        [[row.count(j) - int(p[i] == j) for j in range(n)] for i, row in enumerate(rhs)]
    )
    assert expected == compressed(g, h, p)
    return int(expected)


def main():
    for n, active in (
        (3, (0, 1)),
        (5, (0, 4, 2)),
        (7, (0, 4, 5, 3)),
        (9, (0, 4, 8, 6, 3)),
    ):
        g = perm(n, *[(i, i + 1, i + 2) for i in range(0, n - 2, 4)])
        h = perm(n, *[(i, i + 1, i + 2) for i in range(2, n - 2, 4)])
        R = perm(n, active)
        print("Prefix example", n, "absolute determinant", check(g, h, mul(g, h, R), R))
    assert check((0,), (0,), (0,), (0,)) == 3
    rng = Random(271)

    def cubic(n):
        a = rng.sample(range(n), n)
        r = rng.randrange(n // 3 + 1)
        return perm(n, *[a[3 * i : 3 * i + 3] for i in range(r)])

    for n in (2, 3, 4, 5, 7, 9, 11, 12):
        for _ in range(4):
            check(cubic(n), cubic(n), tuple(rng.sample(range(n), n)))
    print(
        "Bank reconstruction, matching, free words and integral determinants verified."
    )


if __name__ == "__main__":
    main()
