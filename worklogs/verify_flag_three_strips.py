"""Check the three-strip reduction on selected path programs."""

from itertools import permutations, product

from verify_flag_path import binary, count, det, inv, mul, parts, plane


def cycles(p):
    unseen = set(range(len(p)))
    while unseen:
        i = min(unseen)
        c = []
        while i in unseen:
            c.append(i)
            unseen.remove(i)
            i = p[i]
        yield tuple(c)


def witness(S, T, f, g):
    R = mul(f, g)
    q = list(range(len(S)))
    alts = []
    for sites in parts(f, g):
        i = min(sites)
        orb = {i}
        j = R[i]
        while j != i:
            orb.add(j)
            j = R[j]
        if orb == sites:
            for i in sites:
                q[i] = f[i]
                for _ in range((len(sites) + 1) // 2):
                    q[i] = R[q[i]]
        else:
            alts.append((orb, sites - orb))
    for choices in product((0, 1), repeat=len(alts)):
        Q = q[:]
        for pair, j in zip(alts, choices, strict=True):
            for i in pair[j]:
                Q[i] = inv(R)[i]
        assert mul(inv(Q), f, Q) == mul(f, g, f) and len(S) - count(Q) == count(S) - 1
        if count(mul(inv(Q), S)) == 1:
            return tuple(Q)
    return None


def action(p, q, r):
    n = len(p[1])
    return tuple(3 * t[i] + v for i in range(n) for v, t in (p, q, r))


def cube_check(p, f, L, full_rank):
    m = len(p)
    pair = [(i, j) for i, j in enumerate(L) if i < j]
    bar = tuple(next(t for t, c in enumerate(pair) if p[i] in c) for i, j in pair)
    bar3 = mul(bar, bar, bar)
    moved = [c for c in cycles(bar3) if len(c) > 1]
    u = sum(map(len, moved))
    p3 = mul(p, p, p)
    a = sum(len(c) == 3 and p3[pair[c[0]][0]] == pair[c[0]][1] for c in cycles(bar))
    if full_rank:
        assert 2 * a <= u - len(moved)
    omit = {i for i, j in enumerate(L) if i != j and p[i] == j}
    v = len(omit) // 2
    d0 = tuple(i if i in omit else L[i] for i in range(m))
    assert count(mul(f, d0, f, d0)) == 2 * v + 1
    d = mul(inv(p3), L)
    r = mul(f, inv(d), f, d)
    s = mul(inv(p), f)
    w = mul(inv(s), L)
    assert mul(inv(s), L, s, L) == mul(f, L, f, L)
    p2 = mul(p, p)
    p4 = mul(p2, p2)
    assert r == mul(w, p2, w, inv(p4))
    twice = m + 2 - count(s) - count(L) - count(w)
    assert twice >= 0 and twice % 2 == 0
    assert 2 * twice + sum(len(z) % 2 for z in cycles(w)) - 1 <= 2 * m - count(
        p2
    ) - count(p4)
    mask = list(range(m))
    z = inv(p2)
    for i, j in pair:
        if z[i] > z[j]:
            mask[i], mask[j] = j, i
    dist = 2 * (len(pair) - count(mul(bar, bar)))
    assert m - count(mul(z, mask)) == dist
    assert count(mul(w, z)) == count(w)
    assert m - count(p4) <= 2 * dist
    w2 = mul(w, w)
    rank1 = count(w) - len(parts(w, mask))
    rank2 = count(w2) - len(parts(w2, mask))
    assert rank1 <= rank2
    assert count(mul(w2, mask)) - count(w2) <= dist + twice
    assert twice + sum(len(t) % 2 for t in cycles(w)) - 1 <= 2 * dist + m - count(p4)
    if not dist:
        assert twice == 0 and rank1 == rank2 and 2 * rank1 == m - count(mask)
    red = sum(L[z[0]] in z for z in cycles(p) if len(z) > 1)
    blue = count(bar) - red
    o = len(parts(f, p))
    beta = blue + 1 - o
    gg = m + 2 * o - count(f) - count(p) - count(s)
    assert gg >= 0 and beta >= 0 and count(p) == 1 + red + 2 * blue
    assert m // 2 + 1 - count(s) == red + 2 * beta + gg
    assert abs(count(r) - (2 * v + 1)) <= 4 * u + 12 * a
    keep = [i for i in range(m) if i not in omit]

    def shorter(q):
        return tuple(keep.index(q[i]) for i in keep)

    h = []
    for i in keep:
        j = f[i]
        while j in omit:
            j = f[L[j]]
        h.append(keep.index(j))
    fp, lp, pp = tuple(h), shorter(L), shorter(p)
    sp = mul(inv(pp), fp)
    dp = mul(inv(pp), inv(pp), inv(pp), lp)
    rp = mul(fp, inv(dp), fp, dp)
    length = len(keep)
    assert count(sp) == count(mul(inv(p), f)) == count(mul(sp, rp))
    assert count(mul(fp, lp, fp, lp)) == 1
    assert length - 2 * count(sp) + count(rp) <= 8 * u + 24 * a
    if full_rank and not u:
        assert rp == mul(fp, lp, fp, lp)
        assert length - 2 * count(sp) + count(rp) == 0


def word_check(f, L, g, p, S, Z, A, B, H, R, Q):
    m = len(f)
    n = 3 * m
    free = len(Z)
    group = list(permutations(range(3)))
    z0 = group[0]
    x = [None] * m
    first = []
    for orbit in parts(f, g):
        i = min(orbit)
        if any(f[j] == j for j in orbit):
            for j in orbit:
                x[j] = (None, False)
        else:
            first.append(i)
            j = i
            while x[j] is None:
                x[j] = (len(first) - 1, False)
                x[f[j]] = (len(first) - 1, True)
                j = g[f[j]]
    assert len(first) + free == (m + 1) // 2
    ind = [next(j for j, c in enumerate(Z) if i in c) for i in range(m)]
    w1 = inv(p)
    y0 = mul(w1, L)
    zt = mul(w1, w1, L)

    def unpack(inputs):
        X = [z0 if i is None else inv(inputs[i]) if neg else inputs[i] for i, neg in x]
        z = [inputs[len(first) + j] for j in ind]
        y = [mul(inv(X[p[i]]), inv(z[zt[i]]), inv(X[y0[i]])) for i in range(m)]
        t = [mul(inv(X[i]), y[i]) for i in range(m)]
        return X, z, y, t

    # Compare integral coefficients with the direct test on the three layers.
    rows = []
    for ii in range(len(first) + free):
        X = [(-1 if neg else 1) if i == ii else 0 for i, neg in x]
        z = [int(len(first) + j == ii) for j in ind]
        t = [X[i] + X[p[i]] + z[zt[i]] + X[y0[i]] for i in range(m)]
        rows.append(
            [t[i] if i == j else t[i] + t[j] for i, j in enumerate(L) if i <= j]
        )
    d = det(rows)
    cube_check(p, f, L, d % 2)
    assert binary(A, B, H, R) == bool(d % 2)
    if d % 3:
        pairs = [(i, j) for i, j in enumerate(L) if i < j]
        pp = tuple(next(l for l, c in enumerate(pairs) if p[i] in c) for i, j in pairs)
        assert sum(1 + int(len(t) % 3 == 0) for t in cycles(pp)) <= free - 1
    if m > 7:
        return
    for inputs in product(group, repeat=(m + 1) // 2):
        X, z, y, t = unpack(inputs)
        w = [X[j] for i in range(m) for j in (i, inv(S)[i], i)]
        v = [
            mul(inv(w[3 * i + r]), z[i] if r == 0 else y[i])
            for i in range(m)
            for r in range(3)
        ]
        assert all(w[A[i]] == inv(w[i]) for i in range(n))
        assert all(v[B[i]] == inv(v[i]) for i in range(n) if i % 3 != 2)
        assert v[2::3] == t
        assert all(mul(w[i], v[i]) == mul(w[H[i]], v[R[i]]) for i in range(n))
        assert all(
            t[i] == z0 if i == j else t[i] == inv(t[j]) for i, j in enumerate(L)
        ) == all(v[i] == z0 if i == j else v[i] == inv(v[j]) for i, j in enumerate(B))


def check(p, f, L):
    m = len(p)
    e = tuple(range(m))
    assert mul(p, L) == mul(L, p)
    d = mul(inv(p), inv(p), inv(p), L)
    g = mul(inv(d), f, d)
    S = mul(inv(p), f)
    T = mul(inv(p), g)
    if not plane(S, T):
        return 0
    Q = witness(S, T, f, g)
    if Q is None:
        return 0
    s = mul(inv(d), S)
    v = mul(inv(p), L)
    R = action((0, S), (2, e), (1, e))
    M = action((2, s), (0, v), (1, v))
    F = action((0, f), (2, mul(f, inv(S))), (1, mul(S, f)))
    C = action((1, S), (0, mul(Q, inv(S))), (2, e))
    J = mul(inv(R), M, R, inv(M))
    A = mul(J, F)
    B = mul(F, M)
    H = mul(inv(C), R)
    assert mul(F, C, F) == mul(C, J)
    assert A == mul(inv(C), F, C)
    assert B == action((1, mul(p, L, f)), (0, mul(f, v)), (2, L))
    assert inv(A) == A and inv(B) == B and count(A) == count(B) == (3 * m + 1) // 2
    U = mul(inv(H), A, H)
    V = mul(inv(R), B, R)
    assert mul(U, V) == mul(A, B)
    N = mul(U, B)
    assert count(N) == count(H) == 1 and plane(H, R)
    assert mul(N, N, N)[::3] == tuple(3 * i for i in mul(inv(S), f, L, S))
    assert mul(H, H, H)[::3] == tuple(3 * i for i in mul(inv(Q), S))
    word_check(f, L, g, p, S, list(parts(S)), A, B, H, R, Q)
    return 1


def main():
    tested = 0
    for n in (3, 5, 7, 9, 11, 13, 15, 17):
        f = tuple(i if i == n - 1 else i ^ 1 for i in range(n))
        L = tuple(0 if i == 0 else 1 + ((i - 1) ^ 1) for i in range(n))
        e = tuple(range(n))
        assert check(e, f, L)
        tested += 1
        q = list(e)
        q[1], q[2] = q[2], q[1]
        assert check(tuple(q), f, L)
        tested += 1
    examples = [
        (0, 4, 3, 6, 5, 1, 2),
        (0, 6, 5, 1, 2, 3, 4),
        (0, 8, 7, 4, 3, 1, 2, 5, 6),
        (0, 5, 6, 2, 1, 4, 3, 7, 8),
        (0, 5, 6, 3, 4, 7, 8, 2, 1, 10, 9),
        (0, 8, 7, 1, 2, 5, 6, 3, 4, 10, 9),
        (0, 12, 11, 1, 2, 10, 9, 8, 7, 6, 5, 3, 4),
        (0, 12, 11, 1, 2, 5, 6, 7, 8, 9, 10, 3, 4),
        (0, 10, 9, 4, 3, 6, 5, 1, 2, 7, 8, 11, 12, 14, 13),
        (0, 5, 6, 9, 10, 1, 2, 8, 7, 13, 14, 12, 11, 4, 3, 16, 15),
        (0, 12, 11, 10, 9, 2, 1, 7, 8, 13, 14, 6, 5, 3, 4, 15, 16),
    ]
    for p in examples:
        n = len(p)
        f = tuple(i if i == n - 1 else i ^ 1 for i in range(n))
        L = tuple(0 if i == 0 else 1 + ((i - 1) ^ 1) for i in range(n))
        assert check(p, f, L)
        tested += 1
    print(tested, "programs verified")


if __name__ == "__main__":
    main()
