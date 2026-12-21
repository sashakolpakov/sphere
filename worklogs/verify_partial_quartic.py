"""Check the arbitrary-path quartic specialization and short-path decoder."""

import itertools
from random import Random

from verify_two_hub_rotations import c, cyc, inv, mul, orbs


def close(m, p):
    x = tuple(range(m))
    paths = []
    cycles = []
    used = set()
    for i in sorted(set(x) - set(p.values())):
        h = [i]
        while h[-1] in p:
            h.append(p[h[-1]])
        used.update(h)
        paths.append(h)
    for i in x:
        if i in used:
            continue
        h = [i]
        while p[h[-1]] != i:
            h.append(p[h[-1]])
        used.update(h)
        cycles.append(h)
    return paths, cycles, cyc(m, *(paths + cycles))


def nullity(n, rows):
    B = {}
    for row in rows:
        u = 0
        for i in row:
            u ^= 1 << i
        while u:
            s = u.bit_length()
            if s in B:
                u ^= B[s]
            else:
                B[s] = u
                break
    return n - len(B)


def word(*args):
    result = []
    for arg in args:
        for x in arg:
            if result and result[-1] == -x:
                result.pop()
            else:
                result.append(x)
    return tuple(result)


def neg(u):
    return tuple(-i for i in reversed(u))


def test_words(P, T, b, paths, cycles, p, q, F, G, Q):
    """Free words after local eliminations, before imposing the other rows."""
    m = len(p) - len(b)
    d = [(j + 1,) for j in range(m)]
    for h in paths:
        if len(h) == 1:
            d[h[0]] = ()
        else:
            d[h[1]] = ()
            if len(h) >= 3:
                d[h[2]] = neg(d[h[0]])
    z, goal = {}, {}
    for h in paths:
        k = len(h) - 1
        if not k:
            continue
        z[h[0]] = neg(d[h[0]])
        goal[h[k - 1]] = word(d[T[h[k - 1]]], d[h[k]])
        for j in range(k - 1):
            z[h[j]] = d[h[j + 2]]
        if k >= 2:
            z[h[k - 1]] = word(neg(d[T[h[k - 2]]]), neg(d[h[k - 1]]), neg(z[h[k - 2]]))
            goal[h[k - 2]] = ()
        for j in range(k - 2):
            goal[h[j]] = word(d[T[h[j]]], d[h[j + 3]], d[h[j + 2]], d[h[j + 1]])
    for h in cycles:
        for i in h:
            j = P[i]
            z[i] = d[P[j]]
            goal[i] = word(d[T[i]], d[P[P[j]]], d[P[j]], d[j])

    Z = [()] * len(p)
    for i, j in b.items():
        Z[j], Z[G[j]] = neg(z[i]), z[i]
    D = [Z[p[G[i]]] for i in range(len(p))]
    assert D[:m] == d
    for i, j in b.items():
        assert word(D[T[i]], neg(D[j]), z[i], D[P[i]]) == goal[i]
    for i, j in enumerate(Q):
        assert D[q[i]] == neg(D[q[j]])
    if c(Q) + c(mul(F, Q)) != len(Q) + 1:
        return False
    # Integrate around F even when t is not a prefix.
    B = [()] * len(p)
    for i in orbs(F)[0]:
        rhs = word(D[q[i]], B[i])
        if F[i] == 0:
            assert not rhs
        else:
            B[F[i]] = rhs
    for i, j in b.items():
        assert word(B[P[i]], neg(B[j])) == D[T[i]]
        # A_bi A_aPi^-1 = z_i, up to conjugation and inversion of its row.
        A1, A2 = word(D[j], B[j]), word(D[P[i]], B[P[i]])
        assert word(neg(z[i]), A1, neg(A2)) == word(d[P[i]], neg(goal[i]), neg(d[P[i]]))
    return True


def setup(m, P, t):

    I = sorted(P)
    T = {j: i for i, j in t.items()}
    assert I == sorted(T)
    n = m + len(I)
    b = {i: m + z for z, i in enumerate(I)}
    p = cyc(n, *[[b[i], i] for i in I])
    q = cyc(n, *[[b[i], T[i]] for i in I])
    G = cyc(n, *[[b[i], P[i]] for i in I])
    s = cyc(n, list(range(m)))
    F = mul(G, s)
    Q = mul(q, G, p, G, p, G, q)
    _, _, w = close(m, t)
    assert c(mul(q, inv(s), p)) == c(w) + c(mul(inv(s[:m]), w)) - m + len(I)
    assert c(F) == 1
    paths, cycles, _ = close(m, P)
    gamma, tau = mul(G, p), mul(q, inv(F))
    L = mul(inv(gamma), tau)
    assert mul(inv(L), G, L) == mul(F, Q, inv(F))
    assert (
        c(p) + c(q) + c(mul(tau, gamma)) + c(mul(inv(G), F))
        == 2 * n + 2 + c(w) + c(mul(inv(s[:m]), w)) - m - 1
    )
    plane = test_words(P, T, b, paths, cycles, p, q, F, G, Q)
    phi = mul(p, G)

    def z(i):
        return i if i >= m else G[i] if G[i] >= m else None

    def d(i):
        return z(phi[i])

    rows = [[d(T[i]), d(P[i]), b[i], d(b[i])] for i in I]
    direct = nullity(n, [[i for i in row if i is not None] for row in rows]) - m
    if plane:
        # Direct binary rank on both hub lists, prior to eliminating either.
        hub = []
        for i in range(n):
            hub.append([gamma[i], n + gamma[i], G[i], i])
            hub.append([tau[i], n + tau[i], n + i, n + inv(F)[i]])
        assert nullity(2 * n, hub + [[n]]) == direct
    eq = []
    for h in paths:
        k = len(h) - 1
        if not k:
            eq.append(h)
            continue
        eq.extend([[h[1]], [T[h[-2]], h[-1]]])
        if k >= 2:
            eq.append([h[0], h[2]])
        for j in range(k - 2):
            eq.append([T[h[j]]] + h[j + 1 : j + 4])
    for h in cycles:
        for i in h:
            eq.append([T[i], P[i], P[P[i]], P[P[P[i]]]])
    assert m == len(eq) and direct == nullity(m, eq)
    if not cycles and all(len(h) <= 3 for h in paths) and direct == 0:
        # Read (1) in placeholder names instead of the b labels
        names = list(range(m)) + [m + P[i] for i in I]
        W = {names[i]: names[Q[i]] for i in range(n)}
        a1 = [h[0] for h in paths if len(h) == 2]
        a2 = [h[0] for h in paths if len(h) == 3]
        C = {h[-1] for h in paths if len(h) >= 2}
        v = {i: t[W[T[i]]] for i in a2}

        def slot(i):
            if i not in t:
                return i
            if t[i] in v:
                return m + v[t[i]]

        def install(i, q):
            if i in t:
                assert q >= m
                v[t[i]] = q - m
            else:
                assert i == q

        while True:
            k = len(v)
            for i in a1:
                install(i, W[T[i]])
            cs = {slot(j): j for j in C if slot(j) is not None}
            for i in a2:
                r = slot(i)
                if r is not None and W[r] in cs:
                    v[v[i]] = cs[W[r]]
                if v[i] not in v:
                    continue
                j = v[v[i]]
                if r is not None:
                    install(j, W[r])
                if slot(j) is not None:
                    install(i, W[slot(j)])
            if k == len(v):
                break
        assert v == P
        return bool(a1 and a2)
    return False


def main():
    rng = Random(361)
    mix = 0
    for m in range(1, 16):
        for z in range(800):
            if z % 2:
                I = rng.sample(range(m), rng.randrange(m + 1))
                P = dict(zip(I, rng.sample(range(m), len(I))))
            else:
                w = rng.sample(range(m), m)
                P = {}
                while w:
                    b = w[: rng.randint(1, 3)]
                    w = w[len(b) :]
                    P.update(itertools.pairwise(b))
                I = list(P)
            t = dict(zip(rng.sample(range(m), len(I)), I))
            mix += setup(m, P, t)
    # Long and short components side by side.
    path = list(range(51))
    P = dict(itertools.pairwise(path))
    P.update({i: 51 + (i - 50) % 17 for i in range(51, 68)})
    setup(70, P, dict(zip(range(67), P)))
    print(f"Checked 12,001 path systems including {mix} mixed short-path decodings.")
    assert mix


if __name__ == "__main__":
    main()
