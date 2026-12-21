"""Finite action identities for two hub rotations. Python standard library only."""

from fractions import Fraction
from random import Random


def mul(p, *pp):
    for q in pp:
        p = tuple(p[j] for j in q)
    return p


def inv(p):
    x = list(p)
    for i, j in enumerate(p):
        x[j] = i
    return tuple(x)


def orbs(p, *pp):
    parts = []
    seen = set()
    for i in range(len(p)):
        if i in seen:
            continue
        new = [i]
        seen.add(i)
        for j in new:
            for q in (p, *pp):
                t = q[j]
                if t not in seen:
                    seen.add(t)
                    new.append(t)
        parts.append(tuple(new))
    return parts


def o(*pp):
    return len(orbs(*pp))


def c(p):
    return o(p)


def plane(p, q):
    return c(p) + c(q) + c(mul(p, inv(q))) == len(p) + 2 * o(p, q)


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def cyc(n, *cs):
    x = list(range(n))
    for b in cs:
        for i, j in zip(b, b[1:] + b[:1]):
            x[i] = j
    return tuple(x)


def invert(A):
    n = len(A)
    L = [row + z for row, z in zip(A, eye(n))]
    for c0 in range(n):
        i = next((i for i in range(c0, n) if L[i][c0]), -1)
        if i == -1:
            return None
        L[c0], L[i] = L[i], L[c0]
        L[c0] = [Fraction(x, L[c0][c0]) for x in L[c0]]
        for i in range(n):
            if i != c0 and L[i][c0]:
                L[i] = [a - L[i][c0] * b for a, b in zip(L[i], L[c0])]
    B = [row[n:] for row in L]
    if any(val.denominator != 1 for row in B for val in row):
        return None
    return [[int(val) for val in row] for row in B]


def check_general(F, G, t, h):
    n = len(F)
    P, Q, R = (list(range(6 * n)) for _ in range(3))
    for i in range(n):
        d, e, p, f, r, b = range(6 * i, 6 * i + 6)
        Q[d], Q[e] = 6 * F[i], 6 * inv(G)[i] + 1
        Q[p], Q[f], Q[r], Q[b] = f, r, b, p
        P[d], P[p] = p, d
        P[e], P[r] = r, e
        a, s = 6 * t[i] + 5, 6 * h[i] + 3
        R[p], R[a] = a, p
        R[r], R[s] = s, r
    P, Q, R = map(tuple, (P, Q, R))
    N = 6 * n
    U = P + tuple(N + i for i in inv(Q))
    X = tuple((i + N) % (2 * N) for i in range(2 * N))
    Y = tuple(N + i for i in mul(Q, R)) + inv(mul(Q, R))
    L = mul(inv(h), t)
    H = mul(inv(L), G, L)
    k = c(mul(inv(G), h)) + c(mul(t, F)) + c(mul(t, h))
    assert (c(U), c(mul(U, X)), c(mul(U, Y)), c(mul(U, Y, X))) == (
        5 * n + c(F) + c(G),
        c(mul(inv(G), F)),
        c(mul(inv(H), F)),
        4 * n + k,
    )
    assert mul(inv(G), h, inv(mul(t, h)), t, F) == mul(inv(G), F)
    for orb in orbs(mul(inv(G), h), mul(t, F), mul(t, h), mul(inv(G), F)):
        x = [int(i in orb) for i in range(n)]
        y = [x[i] for i in inv(F)]
        assert all(y[i] == x[inv(G)[i]] == x[t[i]] == x[inv(h)[i]] for i in range(n))
        dep = [0] * (2 * n)
        for i in range(n):
            for a, b, r, z in [(G[i], i, h, x[i]), (n + i, n + inv(F)[i], t, -y[i])]:
                dep[a] += z
                dep[b] -= z
                dep[r[i]] -= z
                dep[n + r[i]] += z
        assert not any(dep)
    # Read back after a random relabelling, using only the role colours.
    sh = Random((F[0] + 20) * n + t[0])
    labels = list(range(2 * N))
    sh.shuffle(labels)
    col = {labels[j]: (j // N, j % 6) for j in range(2 * N)}
    uu, xx, yy = (mul(labels, z, inv(labels)) for z in (U, X, Y))
    rhs = {j: uu[j] for j in col if col[j][0]}
    qq = {xx[b]: xx[a] for a, b in rhs.items()}
    rr = {xx[a]: xx[uu[yy[xx[a]]]] for a in rhs}
    ps = sorted(j for j in col if col[j] == (0, 2))
    fs = [qq[j] for j in ps]
    rs = [qq[j] for j in fs]
    hs = [qq[j] for j in rs]
    ds = [uu[j] for j in ps]
    es = [uu[j] for j in rs]
    naming = [labels.index(j) // 6 for j in ps]
    for i, j in enumerate(naming):
        assert naming[ds.index(qq[ds[i]])] == F[j]
        assert naming[es.index(qq[es[i]])] == inv(G)[j]
        assert naming[hs.index(rr[ps[i]])] == t[j]
        assert naming[fs.index(rr[rs[i]])] == h[j]

    # Verify each original square after elimination in the free group on A,B.
    # B names use 1..n and A names n+1..2n.
    T = []
    for i in range(n):
        T.extend([i + 1, n + i + 1, inv(F)[i] + 1, i + 1, n + G[i] + 1, n + i + 1])
    for j in range(N):
        # T[P Rj] T[Rj]^-1 T[Cj] T[Pj]^-1
        start = R[j]

        def label(i):
            return T[P[i % N]]

        row = (label(start), -label(U[start]), label(Y[start]), -label(U[Y[start]]))
        assert row == (T[P[R[j]]], -T[R[j]], T[P[Q[j]]], -T[P[j]])
        if j % 6 == 3:
            i = inv(h)[j // 6]
            assert row == (n + i + 1, -n - G[i] - 1, n + h[i] + 1, -h[i] - 1)
        elif j % 6 == 5:
            i = inv(t)[j // 6]
            assert row == (i + 1, -inv(F)[i] - 1, t[i] + 1, -n - t[i] - 1)
        else:
            stack = []
            for a in row:
                if stack and stack[-1] == -a:
                    stack.pop()
                else:
                    stack.append(a)
            assert not stack


def main():
    rng = Random(11)
    count = 0
    for n in range(1, 17):
        identity = tuple(range(n))
        s = cyc(n, list(range(n)))
        # An actual pass for every n, G and gamma identity.
        # D=1 forces A=B, and B_i=B_{F^-1 i}.
        check_general(s, identity, inv(s), identity)
        for _ in range(25):
            check_general(*(tuple(rng.sample(range(n), n)) for _ in range(4)))
            count += 1
    print(f"Checked 16 hub passes and {count} arbitrary quadruples.")


if __name__ == "__main__":
    main()
