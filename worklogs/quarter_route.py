"""Check three simultaneous transfer tangles in a padded odd cycle."""

from collections import Counter
from functools import cache
from random import Random


def pair(U, i, j):
    assert i != j and i not in U and j not in U
    U[i] = j
    U[j] = i


def nc(U):
    s = []
    for i in sorted(U):
        j = U[i]
        assert U[j] == i
        if i < j:
            s.append(j)
        else:
            assert s.pop() == i
    assert not s


def comp(edges):
    D = {}

    def root(i):
        D.setdefault(i, i)
        while i != D[i]:
            D[i] = D[D[i]]
            i = D[i]
        return i

    for u, v in edges:
        a = root(u)
        b = root(v)
        if a != b:
            D[b] = a
    return {i: root(i) for i in D}


def edges(U):
    return [(i, j) for i, j in U.items() if i < j]


def ord_matching(v):
    m = len(v) - 1
    assert v[0] in v[1:] and len(set(v)) == m // 2 + 1
    t = list(range(1, m + 1))
    M = {}
    while t:
        c = Counter(v[i] for i in t)
        k = next(
            k
            for k in range(len(t) - 1)
            if len(t) == 2 or (c[v[t[k]]] == 1) != (c[v[t[k + 1]]] == 1)
        )
        i, j = t[k : k + 2]
        pair(M, i, j)
        del t[k : k + 2]
    nc(M)
    assert len(set(comp((v[i], v[j]) for i, j in edges(M)).values())) == 1
    return M


def close_path(m, W):
    nc(W)
    v = 1
    seen = set()
    while True:
        assert v not in seen
        seen.add(v)
        seen.add(W[v])
        v = W[v]
        if v == m + 1:
            break
        v = 2 * m + 2 - v
    assert len(seen) == 2 * m


def image(m, W, T):
    seen = set()
    V = {}
    for i in range(1, m + 1):
        if i in V:
            continue
        j = 2 * m + 1 - i
        while True:
            assert j not in seen
            seen.add(j)
            seen.add(W[j])
            j = W[j]
            if j > m:
                break
            j = T[j]
        pair(V, i, 2 * m + 1 - j)
    assert len(seen) == 2 * m
    nc(V)
    return V


def last(m, R):
    r = R[1]
    S = (1, 2) if r < m else (m - 1, m)
    V = lambda i: 2 * m + 1 - i
    W = {}
    for i, j in edges(R):
        if i != 1:
            pair(W, V(i), V(j))
    pair(W, S[0], V(1))
    pair(W, S[1], V(r))
    active = [i for i in range(1, m + 1) if i not in S]
    N = {}
    pair(N, *S)
    while active:
        c = comp(edges(W) + [(i, V(i - 1 or m)) for i in range(1, m + 1)])
        i = next(
            i
            for i in range(len(active) - 1)
            if len(active) == 2 or c[active[i]] != c[active[i + 1]]
        )
        a, b = active[i : i + 2]
        pair(N, a, b)
        pair(W, a, b)
        del active[i : i + 2]
    nc(N)
    close_path(m, W)
    return W, N


def tangles(m, T, R):
    Z, N = last(m, R)
    cuts = []
    for i in range(1, m):
        c = comp(edges(T) + edges(N) + [(j, j + 1) for j in cuts])
        if c[i] != c[i + 1]:
            cuts.append(i)

    def elem(L):
        W = {}
        for i in L:
            pair(W, i, i + 1)
            pair(W, 2 * m - i, 2 * m + 1 - i)
        for i in range(1, m + 1):
            if i not in W:
                pair(W, i, 2 * m + 1 - i)
        return W

    W1, W2 = (elem([i for i in cuts if i % 2 == r]) for r in [1, 0])
    A = T
    for W in W1, W2, Z:
        close_path(m, W)
        A = image(m, W, A)
    assert A == R
    return W1, W2, Z


def quarter(P, Q):
    assert len(P) == len(Q)
    m = len(P) - 1
    assert m >= 0 and m % 2 == 0
    if m == 0:
        return {}, list(P), list(Q)
    n = 12 * m + 1
    B = lambda i: -i % n
    S = lambda i: (6 * m + 1 - i) % n
    assert all(S(B(S(B(i)))) == (i + 1) % n for i in range(n))
    T = ord_matching(Q)
    R = ord_matching(P)
    W1, W2, Z = tangles(m, T, R)
    W = {}
    # Old slots 1...m, then E1,E2,E3,E4,A,U1,U2,U3,V1,V2,V3.
    for i, j in edges(T):
        pair(W, S(i), S(j))
    for i in range(1, m + 1):
        pair(W, 4 * m + i, 7 * m + 1 - i)
        pair(W, 3 * m + i, 8 * m + 1 - i)
    for X, l, r in ((W1, 8, 9), (W2, 2, 10), (Z, 1, 11)):

        def f(j, l=l, r=r):
            return l * m + j if j <= m else (r - 1) * m + j

        for i, j in edges(X):
            pair(W, f(i), f(j))
    nc(W)
    assert sorted(W) == list(range(m + 1, n))
    unused = object()
    p = list(P) + [unused] * (n - m - 1)
    q = list(Q) + [unused] * (n - m - 1)
    fresh = object()

    def arrow(a, b):
        assert W[a] == b and q[a] is unused and q[b] is unused
        p[a] = p[b] = (fresh, a)
        q[a] = (fresh, a)
        q[b] = q[0]

    reached = {q[0]}
    while len(reached) < len(set(Q)):
        i = next(i for i in T if q[i] in reached and q[T[i]] not in reached)
        reached.add(q[T[i]])
        arrow(S(i), S(T[i]))
    x = S(0)
    while True:
        arrow(x, W[x])
        if S(W[x]) == W[x]:
            break
        x = S(W[x])
    assert unused not in p and unused not in q
    for u, f in ((p, B), (q, S)):
        c = comp((u[i], u[f(i)]) for i in range(n))
        assert len(c) == (n + 1) // 2 and len(set(c.values())) == 1
    return W, p, q


def pattern(P, Q):
    """Return nested matched pairs (opening_uses_Q0, children) in order."""
    W, _p, q = quarter(P, Q)
    R = []
    st = [R]
    for i in sorted(W):
        if i < W[i]:
            kids = []
            st[-1].append((q[i] == Q[0], kids))
            st.append(kids)
        else:
            st.pop()
    assert st == [R]
    return R


@cache
def match(n):
    if not n:
        return [()]
    return [
        (i,) + tuple(x + 1 for x in a) + (0,) + tuple(x + i + 1 for x in b)
        for i in range(1, n, 2)
        for a in match(i - 1)
        for b in match(n - i - 1)
    ]


def rand(m, r):
    v = list(range(m // 2 + 1)) + r.choices(list(range(m // 2 + 1)), k=m // 2 - 1)
    r.shuffle(v)
    return [r.choice(v)] + v


if __name__ == "__main__":
    assert pattern([None], [0]) == []
    for m in (2, 4, 6, 8, 10, 12):
        F = [{i + 1: j + 1 for i, j in enumerate(t)} for t in match(m)]
        for T in F:
            for R in F:
                tangles(m, T, R)
        print(m, len(F) ** 2, flush=True)
    r = Random(455)
    for m in (2, 4, 6, 8, 10, 20, 40, 80):
        for i in range(100):
            pattern(rand(m, r), rand(m, r))
        print("Q", m, 100, flush=True)
