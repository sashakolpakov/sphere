"""Run from the repository root with
PYTHONPATH=worklogs python3 -B worklogs/verify_ordinary_runs.py
"""

from collections import Counter
from itertools import permutations
from random import Random

from verify_registration_blocks import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def induced(p, names):
    q = {}
    for i in names:
        j = p[i]
        while j not in names:
            j = p[j]
        q[i] = j
    names = sorted(names)
    return tuple(names.index(q[i]) for i in names)


def parts(n, pairs):
    roots = list(range(n))

    def root(i):
        while i != roots[i]:
            roots[i] = roots[roots[i]]
            i = roots[i]
        return i

    for i, j in pairs:
        roots[root(i)] = root(j)
    return {
        frozenset(i for i in range(n) if root(i) == r)
        for r in {root(i) for i in range(n)}
    }


def rotation_check(y, z, pa, pb):
    # Outgoing Y, incoming Y, outgoing Z, incoming Z at every vertex.
    n = len(y)
    alpha = {}
    for kind, p in [(0, y), (2, z)]:
        for i, j in enumerate(p):
            a, b = 4 * i + kind, 4 * j + kind + 1
            alpha[a] = b
            alpha[b] = a
    rho = lambda i: 4 * (i // 4) + (i + 1) % 4
    assert c(tuple(rho(alpha[i]) for i in range(4 * n))) == n + 2
    edges = sorted((j, i) if j < i else (i, j) for i, j in alpha.items() if i % 2 == 0)
    known = {
        (4 * i + 2 * k, 4 * j + 2 * k + 1)
        for k, p in enumerate((pa, pb))
        for i, j in enumerate(p)
        if j is not None
    }
    known = {tuple(sorted(a)) for a in known}
    root = list(range(n))

    def find(a):
        while a != root[a]:
            a = root[a]
        return a

    forest = set()
    for a, b in sorted(edges, key=lambda e: e not in known):
        u, v = find(a // 4), find(b // 4)
        if u != v:
            root[u] = v
            forest.update((a, b))
    assert len(forest) == 2 * n - 2
    i = next(i for i in range(4 * n) if i not in forest)
    seq = []
    while i not in seq:
        seq.append(i)
        i = rho(i)
        while i in forest:
            i = rho(alpha[i])
    assert len(seq) == 4 * n - len(forest)
    # Noncrossing even when the spanning edges split the input into components.
    stack = []
    for i in seq:
        if stack and stack[-1] == i:
            stack.pop()
        else:
            stack.append(alpha[i])
    assert not stack


def test_cuts(t, H, y, z, cuts, stats):
    if not cuts:
        return
    n = len(t)
    v = inv(t)
    assert all(t[i] not in cuts for i in cuts)
    miss = {i if b == "F" else t[i] for i, b in cuts.items()}
    gate = {i for i, b in cuts.items() if b == "P"}
    local = [t[i] if i not in cuts else None for i in range(n)]
    before = [v[i] if v[i] not in cuts else None for i in range(n)]
    pg = [H[i] if i not in miss | gate else None for i in range(n)]
    pa = [None] * n
    pb = [None] * n
    for i, j in enumerate(pg):
        if i in miss:
            continue
        if i in gate:
            pb[before[i]] = i
            continue
        assert local[i] is not None
        pa[local[i]] = j
        if i == j:
            if before[i] is not None:
                pb[before[i]] = before[i]
        else:
            assert before[i] is not None and before[j] is not None
            pb[before[i]] = before[j]
    for i, b in cuts.items():
        if b == "P":
            # The Y loop is recognized at the new segment origin independently.
            pa[t[i]] = t[i]
        else:
            pb[i] = i
    for i in range(n):
        assert pa[i] == (None if v[i] in miss else y[i])
        assert pb[i] == (None if t[i] in miss else z[i])
    orig = parts(
        n, [(i, j) for q in [local, pg] for i, j in enumerate(q) if j is not None]
    )
    graph = parts(
        n, [(i, j) for q in [pa, pb] for i, j in enumerate(q) if j is not None]
    )
    assert graph == orig
    stats["many"] += int(len(orig) > 1)
    stats["cuts"] += 1
    # Recover using only the local input and the restored rotation.
    from_z = {j: i for i, j in enumerate(z) if pb[i] is None}
    recv_t = local.copy()
    recv_H = pg.copy()
    for a, h in enumerate(y):
        if pa[a] is not None:
            continue
        assert before[h] is not None
        b = from_z.pop(before[h])
        if b in gate:
            assert before[a] is not None and before[before[a]] is None
            start = before[a]
            recv_t[b] = start
            recv_H[b] = start
            recv_H[start] = h
        else:
            assert (
                local[b] is not None and local[local[b]] is None and before[a] is None
            )
            recv_t[local[b]] = a
            recv_H[local[b]] = h
    assert not from_z and tuple(recv_t) == t and tuple(recv_H) == H
    rotation_check(y, z, pa, pb)


def test_short(t, H, p, fast, full, stats):
    M = {i for i, j in enumerate(H) if i != j}
    if not M or any(i in M and t[i] in M and t[t[i]] in M for i in M):
        return
    n = len(t)
    v = inv(t)
    starts = [i for i in M if t[i] in M]
    ends = M - set(starts)
    D = cyc(n, *[(i, t[i]) for i in starts])
    r = mul(D, H)
    fixed = n - len(M)
    s = len(starts)
    q = len(ends)
    rel = [U for U in orbs(r) if not set(U) & ends and U[0] in M]
    assert fast == (not rel)
    if not fast:
        return
    rho = induced(r, ends)
    C = cyc(q, tuple(range(q)))
    R = mul(inv(C), rho)
    assert c(r) - fixed == c(rho)
    assert c(p) == c(R)
    assert c(mul(t, H, v, v, H)) == c(mul(R, rho))
    assert c(H) - fixed <= s + c(rho)
    assert c(rho) + c(R) + c(mul(R, rho)) <= q + 2
    if full:
        assert c(H) - fixed == s + c(rho)
        assert c(rho) + c(R) + c(mul(R, rho)) == q + 2
        assert o(r, D) == c(r)
        stats["short"] += 1


def triple_lift(Q, P, fast):
    n = len(P)
    V = inv(P)
    S, A, B, C = (tuple(4 * i + j for i in range(n)) for j in range(4))
    T = tuple(k for i in range(n) for k in (A[i], B[i], C[i], S[V[i]]))
    H = tuple(k for i in range(n) for k in (S[i], C[P[i]], B[Q[i]], A[V[i]]))
    p = mul(inv(T), H)
    g = mul(T, H, inv(T), inv(T), H)
    assert c(T) == 1 and c(H) == 2 * n + c(Q) and c(p) == n + c(mul(P, Q))
    assert c(g) == c(mul(Q, V, Q, P, P))
    assert sorted(map(len, orbs(g))) == sorted(
        4 * len(r) for r in orbs(mul(Q, V, Q, P, P))
    )
    order = orbs(T)[0]
    rows = orbs(V)[0]
    roles = [order[k::4] for k in range(4)]
    index = {j: i for j, i in zip(roles[2], rows, strict=True)}
    source = {i: j for j, i in index.items()}
    assert tuple(index[T[p[source[i]]]] for i in range(n)) == Q
    bits = rank((1 << i) ^ (1 << T[i]) ^ (1 << H[i]) for i in range(4 * n))
    assert (bits == 4 * n) == fast
    for i in range(n):
        assert p[S[i]] == C[P[i]] and p[C[i]] == S[V[i]]
        assert p[A[i]] == B[P[i]] and p[B[i]] == A[Q[i]]
        assert g[S[i]] == C[Q[P[i]]] and g[C[i]] == B[V[i]]
        assert g[B[i]] == A[Q[i]] and g[A[i]] == S[P[i]]
    if Q == inv(Q):
        assert H == inv(H)
        assert sorted(len(r) for r in orbs(p)) == sorted(
            [2] * n + [2 * len(r) for r in orbs(mul(P, Q))]
        )


def check(p, stats):
    n = len(p)
    t = cyc(n, tuple(range(n)))
    v = inv(t)
    H = mul(t, p)
    y, z = mul(H, v), mul(v, H, t)
    s = c(p) + c(H) + c(mul(t, H, v, v, H))
    assert s == c(y) + c(z) + c(mul(y, z))
    fast = rank((1 << i) ^ (1 << t[i]) ^ (1 << H[i]) for i in range(n)) == n
    test_short(t, H, p, fast, s == n + 2, stats)
    triple_lift(p, t, fast)
    stats["triple_lifts"] += 1
    if fast:
        assert o(y, z) == 1
    if not fast or s != n + 2:
        return
    stats["pass"] += 1
    F = {i: "F" for i in range(n) if H[i] != i and H[t[i]] == t[i]}
    P = {i: "P" for i in range(n) if H[i] == t[i] and H[t[i]] != t[t[i]]}
    assert not F.keys() & P.keys()
    for cuts in [F, P, F | P]:
        test_cuts(t, H, y, z, cuts, stats)


def main():
    stats = Counter()
    for n in range(3, 8):
        for p in permutations(range(n)):
            check(p, stats)
    rng = Random(312)
    for n in range(8, 28):
        for _ in range(35):
            check(tuple(rng.sample(range(n), n)), stats)
            t = cyc(n, tuple(range(n)))
            H = list(range(n))
            q = rng.sample(range(n), rng.randrange(n))
            b = sorted(q)
            for i, j in zip(b, q):
                H[i] = j
            check(mul(inv(t), H), stats)
    print(stats)


if __name__ == "__main__":
    main()
