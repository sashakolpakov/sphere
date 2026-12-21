"""Permutation, row, tree and integral checks of the marked quartic."""

from random import Random

from verify_partial_quartic import close
from verify_two_hub_rotations import c, cyc, inv, invert, mul, o, orbs, plane


def nc(P, t, J):
    # The point before Yj precedes the one after the same site.
    Y = mul(P, t)
    C = mul(P, t, P, P, P, t)
    stack = []
    for b in orbs(C):
        for i in b:
            for u in (inv(Y)[i], i):
                if u in J:
                    if stack and stack[-1] == u:
                        stack.pop()
                    else:
                        stack.append(u)
        if stack:
            return False
    return True


def enlarge(P, t, J):
    k = len(P)
    m = k + len(J)
    d = tuple(range(k, m))
    p = P + d
    O = dict(zip(J, d))
    T = mul(t + d, cyc(m, *[[i, O[i]] for i in J]))
    U = mul(p, T, p, p, p)
    C = mul(U, T)
    assert c(T) + c(U) + c(C) == m + 2
    B = mul(inv(T), C)
    # Bipartite tree using unmarked slots. Group its edges by B cycle.
    s = T
    for b in orbs(B):
        b = [i for i in b if i not in J]
        assert b
        x = b[0]
        for j in b[1:]:
            h = mul(s, cyc(m, [x, j]))
            if c(h) < c(s):
                s = h
                x = j
    assert c(s) == 1
    assert all(c(x) + c(mul(s, inv(x))) == m + 1 for x in (C, T))
    assert all(s[j] == O[j] for j in J)
    return s, T, p


def check(P, t, J):
    k = len(P)
    s, T, p = enlarge(P, t, J)
    m = len(s)
    n = m + k
    pi = inv(p)
    a = range(m)

    def b(i):
        return m + pi[i]

    def pair(z):
        Q = list(range(n))
        for i, h in enumerate(z):
            if h < k:
                Q[i] = m + h
                Q[m + h] = i
        return tuple(Q)

    Cbar = mul(p, T, p, p, p, T)
    _, _, closed = close(m, {i: j for i, j in enumerate(T) if i not in J})
    assert c(closed) + c(mul(inv(closed), s)) == m + 1
    I = pair(tuple(a))
    G = pair(pi)
    q = pair(T)
    F = mul(G, s + tuple(range(m, n)))
    tau = mul(q, inv(F))
    gamma = mul(G, I)
    N = mul(I, G, q)
    L = mul(inv(gamma), tau)
    H = mul(inv(L), G, L)
    assert c(F) == 1
    assert plane(F, G) and plane(F, H)
    assert c(I) + c(q) + c(mul(tau, gamma)) + c(mul(inv(G), F)) == 2 * n + 2
    assert {i for i in a if q[i] == i} == set(J)
    assert {i for i in a if I[i] == i} == set(range(k, m))
    assert all((T[i] == s[i] if i in J else T[i] == q[i] - m) for i in a)

    def z(i):
        return i + 1 if i < k else 0

    D = []
    for j in range(n):
        i = N[j]
        D.append(0 if G[i] == i else z(i) if i < m else -z(G[i]))
    w = mul(inv(N), G, N)
    assert all(D[i] == -D[w[i]] for i in range(n))

    # Independent dummy-slide construction of the complete and reduced Q.
    def link(*matching):
        return cyc(2 * m, *tuple([u, v] for u, v in matching))

    p0 = link(*[(i, m + i) for i in a])
    q0 = link(*[(i, m + T[i]) for i in a])
    G0 = link(*[(i, b(i)) for i in a])
    Q0 = mul(q0, G0, p0, G0, p0, G0, q0)
    F0 = mul(G0, s + tuple(range(m, 2 * m)))
    assert all(Q0[i] == b(Cbar[i]) for i in a)
    assert all(F0[j] == b(T[j]) for j in J)
    assert plane(F0, Q0)
    actual = list(Q0)
    for j in J:
        v = Q0[j]
        h = Q0[b(T[j])]
        actual[j], actual[h], actual[v] = h, j, v
    assert actual[:n] == list(w)
    # Check the partial P cycle rows including the original factor order.
    Y = mul(P, t)
    for i in range(k):
        j = t[i]
        generated = (inv(T)[j], p[p[p[j]]], p[p[j]], p[j])
        target = (p[p[Y[i]]], p[Y[i]], Y[i])
        if i not in J:
            target = (i,) + target
        assert tuple(r for r in generated if r < k) == target
    st = []
    for i in orbs(F)[0]:
        if D[i]:
            if st and st[-1] == -D[i]:
                st.pop()
            else:
                st.append(D[i])
    assert not st
    assert all(D[q[i]] == z(pi[i]) for i in a)
    assert all(D[q[b(i)]] == -z(p[i]) for i in range(k))
    assert all(F[b(i)] == i and D[b(i)] == z(pi[inv(T)[pi[i]]]) for i in range(k))

    # Cyclic relator change to r_i = z_{pi i}.
    for j in range(k):
        i = P[t[j]]
        row = (z(i), z(pi[i]), z(pi[inv(T)[pi[i]]]), z(p[i]))
        goal = (0 if j in J else z(pi[j]), z(P[P[t[j]]]), z(P[t[j]]), z(t[j]))
        assert row[2:] + row[:2] == goal
    M = [
        [
            int(u == i and i not in J)
            + int(u == P[P[Y[i]]])
            + int(u == P[Y[i]])
            + int(u == Y[i])
            for u in range(k)
        ]
        for i in range(k)
    ]
    if k <= 10:
        direct = []
        for i in range(n):
            for x, y, r in [(n + i, n + inv(F)[i], tau), (G[i], i, gamma)]:
                direct.append(
                    [
                        int(j == r[i]) - int(j == n + r[i]) - int(j == x) + int(j == y)
                        for j in range(1, 2 * n)
                    ]
                )
        assert (invert(direct[1:]) is None) == (invert(M) is None)
    return invert(M) is not None


def det(matrix):
    """Fraction-free elimination with signed row swaps."""
    a = [list(row) for row in matrix]
    sign = prev = 1
    for k in range(len(a)):
        j = next((i for i in range(k, len(a)) if a[i][k]), None)
        if j is None:
            return 0
        if j != k:
            sign = -sign
            a[k], a[j] = a[j], a[k]
        for i in range(k + 1, len(a)):
            for h in range(k + 1, len(a)):
                x = a[i][h] * a[k][k] - a[i][k] * a[k][h]
                assert x % prev == 0
                a[i][h] = x // prev
        prev = a[k][k]
    return sign * prev


def order_four(P, t, J):
    k = len(t)
    X = orbs(P)
    Y = [b for b in orbs(t) if not set(b).intersection(J)]
    N = [[len(set(a).intersection(b)) for a in X] for b in Y]
    pred = bool(len(X) == len(Y) and all(len(a) == 4 for a in X) and invert(N))
    A = [
        [int(j == i) - int(t[j] == i and j not in J) for j in range(k)]
        for i in range(k)
    ]
    U = mul(P, P, P, t)
    W = mul(P, t)
    M = [
        [
            A[i][j]
            - sum(int(j == r[i]) for r in (tuple(range(k)), P, mul(P, P), inv(P)))
            for j in range(k)
        ]
        for i in range(k)
    ]
    L = [
        [
            int(j == i and i not in J)
            + int(j == W[i])
            + int(j == P[W[i]])
            + int(j == U[i])
            for j in range(k)
        ]
        for i in range(k)
    ]
    assert all(all(M[t[i]][j] == -L[i][j] for j in range(k)) for i in range(k))
    if len(X) == len(Y) and all(len(a) == 4 for a in X):
        assert abs(det(L)) == det(N) ** 2
    assert (invert(M) is not None) == pred
    return pred


def rank_two(p, t, J):
    y = mul(p, t)
    piv = set()
    basis = {}
    for i, j in enumerate(y):
        r = (1 << i) if i not in J else 0
        for _ in range(3):
            r ^= 1 << j
            j = p[j]
        while r:
            a = r.bit_length()
            if a not in piv:
                piv.add(a)
                basis[a] = r
                break
            r ^= basis[a]
        if not r:
            return False
    return True


def forest_recovery(p, t, U, J):
    W = mul(p, p, p, p)
    packet = {i: z for z, b in enumerate(orbs(W)) for i in b}
    assert all(packet[t[t[i]]] == packet[i] for i in range(len(t)))
    assert all(packet[t[i]] == packet[t[W[i]]] for i in range(len(t)))
    S = mul(U, inv(W))
    h = {t[j]: p[t[j]] for j in J}
    while True:
        size = len(h)
        for i, j in list(h.items()):
            h[W[i]] = W[j]
            h[t[i]] = S[j]
            if j in h and h[j] in h:
                h[h[h[j]]] = W[i]
        if size == len(h):
            break
    assert len(h) == len(t) and tuple(h[i] for i in range(len(t))) == p


def main():
    rng = Random(11)
    profiles = set()
    for k in range(1, 15):
        num = 0
        for _ in range(500):
            P, t = (tuple(rng.sample(range(k), k)) for _ in range(2))
            U = mul(P, t, P, P, P)
            if o(t, U) != 1 or c(t) + c(U) + c(mul(U, t)) != k + 2:
                continue
            J = []
            for i in rng.sample(range(k), k):
                if nc(P, t, J + [i]) and rng.randrange(4):
                    J.append(i)
            good = check(P, t, J)
            profiles.add((min(len(J), 3), good))
            num += 1
            if num >= 18:
                break
    # A plurality of marked positions, all in the same order.
    for k in range(1, 10):
        t = cyc(k, list(range(k)))
        P = inv(t)
        if (
            o(t, mul(P, t, P, P, P)) == 1
            and c(t) + c(mul(P, t, P, P, P)) + c(mul(P, t, P, P, P, t)) == k + 2
        ):
            assert nc(P, t, list(range(k)))
            check(P, t, list(range(k)))
    hits = 0
    for k in range(1, 11):
        P = cyc(k, *[list(range(j, j + 4)) for j in range(0, k - 3, 4)])
        for _ in range(30):
            t = tuple(rng.sample(range(k), k))
            J = set(rng.sample(range(k), rng.randrange(k)))
            hits += order_four(P, t, J)
    assert hits > 0
    # Cycles of lengths two and four, and two larger nontrivial minors.
    for k in (4, 8, 12):
        pairs = cyc(k, *[[i, i + 1] for i in range(0, k, 2)])
        assert not order_four(pairs, tuple(range(k)), set(range(1, k, 2)))
        P = cyc(k, *[list(range(j, j + 4)) for j in range(0, k, 4)])
        assert order_four(P, tuple(range(k)), {i for i in range(k) if i % 4})
        assert not order_four(P, P, set())
    count = 0
    for k in range(1, 12):
        for _ in range(3000):
            p = tuple(rng.sample(range(k), k))
            t = tuple(rng.sample(range(k), k))
            U = mul(p, t, p, p, p)
            W = mul(p, p, p, p)
            packet = {i: z for z, b in enumerate(orbs(W)) for i in b}
            if any(
                packet[t[t[i]]] != packet[i] or packet[t[i]] != packet[t[W[i]]]
                for i in range(k)
            ):
                continue
            J = {i for i in range(k) if rng.randrange(2)}
            if rank_two(p, t, J):
                forest_recovery(p, t, U, J)
                count += 1
    assert count > 0
    assert (3, True) in profiles
    print("Marked-row profiles (marks capped at three, unimodular)", sorted(profiles))
    print(f"Checked {hits} random integral passes and {count} packet recoveries.")


if __name__ == "__main__":
    main()
