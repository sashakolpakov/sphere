"""Right-action checks for all-triple reduction. Use --large for the 5,271,039-site check."""

import sys
from collections import Counter
from itertools import pairwise

from verify_bounded_commutator import (
    cases,
    chain,
    check,
    choose_intervals,
    conjugate,
    connected,
    cycles,
    face,
    first,
    inv,
    labels,
    length,
    many,
    realize,
    second,
)


def select(p, b):
    # select p cycles in incidence tree, one per nonsingleton b cycle
    a, h = labels(p), labels(b)
    left = {r[0]: r for r in cycles(p)}
    right = {r[0]: r for r in cycles(b)}
    on = {a[0]: False}
    queue = [a[0]]
    used = set()
    for i in queue:
        for x in left[i]:
            j = h[x]
            if j in used:
                continue
            used.add(j)
            want = not on[i]
            for y in right[j]:
                if x == y:
                    continue
                assert a[y] not in on
                on[a[y]] = want
                want = False
                queue.append(a[y])
    assert len(on) == len(left)
    r = {i for i in range(len(p)) if on[a[i]]}
    assert all(sum(j in r for j in c) == 1 for c in right.values() if len(c) > 1)
    return r


def build(p0, t0, b0, s0):
    q0 = conjugate(t0, p0)
    g0 = conjugate(s0, b0)
    # q0 g0 = p0 b0
    H0 = select(p0, b0)
    G0 = select(q0, g0)
    p, t, b, s = second(p0, t0, b0, s0)
    n, d = len(p), len(p0)
    z = many((p, b))
    c = conjugate(s, inv(b))
    q = many((z, c))
    assert q == conjugate(t, p)
    order = [4 * d + inv(many((p0, b0)))[4 * d // 5]]
    for _ in range(n - 1):
        order.append(z[order[-1]])
    assert [j // d for j in order] == [4, 3, 0, 1, 2] * d
    pos = {j: i for i, j in enumerate(order)}

    def col(i):
        return order[i % n]

    def u(i):
        return col(i - i % 5 + 4) - 2 * d

    assert all(u(i + 5) == b0[p0[u(i)]] == g0[q0[u(i)]] for i in range(n))

    def liftset(a, h, r):
        S = set()
        for i in r:
            j = i + 2 * d
            for _ in range(3):
                S.add(j)
                j = a[j]
        for row in cycles(h):
            if len(row) > 1 and all(j not in S for j in row):
                S.add(next(j for j in row if a[j] == j))
        assert all(a[j] in S for j in S)
        assert all(sum(j in S for j in row) == 1 for row in cycles(h) if len(row) > 1)
        return S

    U = liftset(p, b, H0)
    V = liftset(q, c, G0)
    bi, gi = inv(b0), inv(g0)
    for i in range(0, n, 5):
        assert (col(i) in U) == (bi[u(i)] in H0)
        assert (col(i + 1) in U) == (u(i) in H0)
        assert (col(i + 3) in V) == (gi[u(i)] in G0)
        assert (col(i + 4) in V) == (u(i) in G0)

    # find lower/upper safe wave with projected old singleton unselected inside triple
    def safe(i, high):
        v = u(i)
        a, h, S = (q0, g0, G0) if high else (p0, b0, H0)
        return a[v] == v and h[h[v]] != v and v not in S

    k = n // 200
    assert k
    A = {j: [] for j in range(1, 8)}
    for shift in range(0, k * 200, 200):

        def pick(a, high, shift=shift):
            return next(i for i in range(shift + a, shift + a + 25, 5) if safe(i, high))

        A[1].append(pick(0, False) + 5)
        A[2].append(pick(50, False) + 3)
        A[3].append(shift + 83)
        A[4].append(shift + 88)
        A[5].append(shift + 91)
        A[6].append(pick(50, True) + 6)
        A[7].append(pick(0, True) + 8)
        if shift == 0:
            wl = pick(125, False) + 3
            wh = pick(150, True) + 6

    if n >= 1800:
        A[4][7] = 7 * 200 + 184
        del A[4][2:7]

    P = list(p) + [rownum * n + z[i] for rownum in range(1, 8) for i in range(n)]
    T = list(range(n, n * 8)) + list(t)
    anchor = []

    def ind(rownum, i):
        return rownum * n + col(i)

    for rownum, S in A.items():
        fresh = []
        for i in S:
            if rownum == 1:
                assert b[col(i)] == col(i) not in U
            if rownum == 7:
                assert c[col(i)] == col(i) not in V
            fresh.append(len(P))
            anchor.append((len(P), ind(rownum, i), ind(rownum - 1, i)))
            chain(P, ind(rownum, i - 1), len(P))
            T.append(len(T))
        for j, e in enumerate(fresh):
            P[e] = ind(rownum, S[j - 1])
    expected = face(tuple(P), tuple(T))
    assert all(
        expected[a] == b1 and expected[b1] == c1 and expected[c1] == a
        for a, b1, c1 in anchor
    )
    HH = set()
    VV = Counter()

    def path(high):
        f, S, rownum, dl, a1, a2, w = (
            (c, V, 6, -1, A[7], A[6], wh) if high else (b, U, 1, 1, A[1], A[2], wl)
        )
        ends = set()
        holes = set(a1)
        for r in cycles(f):
            if len(r) == 2:
                i = pos[next(j for j in r if j in S)]
                ends.add(i)
                VV[ind(7 if high else 1, i)] += 1
            if len(r) == 1 and r[0] in S:
                i = pos[r[0]]
                holes.add(i)
                VV[ind(7 if high else 1, i)] += 2
        for i in ends:
            assert (i - 1) % n not in holes and (i + 1) % n not in holes
        for i in a2:
            assert all((i + j) % n not in holes | ends for j in range(-2, 3))
        path = []
        # ordered along z, cyclic rows
        off = {i + j: j for i in a2 for j in range(-2, 3)}
        for i in range(n):
            if i in off:
                jj = off[i]
                levels = {-2: [0, 1], -1: [1, 2], 0: [2], 1: [2, 1], 2: [1, 0]}[jj]
                if jj == -2 and (i - 1) % n in holes:
                    levels = [1]
                if jj == 2 and (i + 1) % n in holes:
                    levels = [1]
            elif i in holes:
                levels = [1]
            else:
                levels = [0]
                if (i - 1) % n in holes:
                    levels.insert(0, 1)
                if (i + 1) % n in holes:
                    levels.append(1)
            for step in levels:
                path.append(ind(rownum + dl * step, i))
        assert len(path) == len(set(path))
        assert all(expected[x] == x for x in path)
        assert all(
            P[x] == y or T[x] == y or T[y] == x for x, y in pairwise(path + [path[0]])
        )
        odd = len(ends) % 2
        if odd:
            ends.add(w)
        targets = {ind(rownum, i) for i in ends}
        assert targets <= set(path)
        on = False
        for x, y in pairwise(path + [path[0]]):
            on ^= x in targets
            if on:
                if P[x] == y:
                    HH.add(x)
                else:
                    VV[max(x, y)] += 1
        assert not on
        return odd, path

    odd, lo = path(False)
    odd2, hi = path(True)
    assert odd == odd2 and not set(lo) & set(hi)
    if odd:
        mid = wl + 5
        for rownum, i in [(2, wl), (3, wl + 1), (4, mid), (5, wh - 1), (6, wh)]:
            VV[ind(rownum, i)] += 1
        for rownum, i, j in [
            (2, wl, wl + 1),
            (3, wl + 1, mid),
            (4, mid, wh - 1),
            (5, wh - 1, wh),
        ]:
            for a in range(i, j):
                assert ind(rownum, a) not in HH
                HH.add(ind(rownum, a))
    assert all(x - n not in VV for x in VV)
    print("steps", n, k, len(HH), len(VV), odd)
    return finish(n, P, T, HH, VV, anchor, U, V, p, t, expected)


def finish(n, P, T, HH, VV, anchor, U, V, p, t, expected):
    base = len(P)
    prev = list(inv(P))
    orig = P[:]
    Ix = {}
    Jy = {}
    for rownum in range(7, 0, -1):
        for u in range(rownum * n, (rownum + 1) * n):
            if u in HH:
                x = len(P)
                P.extend((x + 1, x))
                prev.extend((x + 1, x))
                chain(T, u, x)
                T.append(x + 1)
                Ix[u] = x
        for u in range(rownum * n, (rownum + 1) * n):
            for _ in range(VV[u]):
                assert T[u - n] == u
                x = len(P)
                chain(P, prev[u], x)
                prev.extend((prev[u], x + 1))
                prev[u] = x
                P.append(x + 1)
                T.extend((x + 1, x))
                Jy[u] = x
    P, T = tuple(P), tuple(T)
    f = face(P, T)
    assert all(len(r) in (1, 3) for r in cycles(f))
    assert first(f, base) == expected
    assert first(P, n) == p and first(T, n) == t
    assert len(cycles(P)) == len(cycles(T)) == 1 + length(f) // 2
    connected(P, T)
    assert len(P) <= 25 * n
    special = None
    if n >= 1800:
        special = [i for i, v, _ in anchor if v // n == 4][2]
        assert [len(r) for r in cycles(P) if len(r) > 1261] == [1297]
    else:
        assert max(map(len, cycles(P))) <= 1261
    assert max(map(len, cycles(T))) <= 252
    # Eliminate extra letters. Each is pinned or private in a doublet.
    labp = labels(P)
    pin = {labp[r[0]] for r in cycles(T) if len(r) == 1 and r[0] >= 8 * n}
    priv = {labp[r[0]] for r in cycles(P) if len(r) == 1 and r[0] >= base}
    assert not pin & priv
    assert len(pin) + len(priv) == len(cycles(P)) - len(cycles(p))
    origlab = labels(p)
    assert labp[:n] == origlab
    words = {r[0]: [origlab[i] for i in r] for r in cycles(t)}
    for r in cycles(T):
        if r[0] < n:
            assert [labp[j] for j in r if labp[j] not in pin] == words[r[0]]
        elif len(r) > 1:
            assert len(r) == 2 and sum(labp[j] in priv for j in r) == 1
    del labp, pin, priv, origlab, words
    # choose X,Y with X f^-1=Y
    lab = labels(f)
    PX = {}
    PY = {}
    piv = []
    X = list(range(len(f)))

    def block(a):
        assert f[a] != a
        return a, f[a], f[f[a]]

    def pivot(v, full=False, drop=None):
        a, b = v, P[v]
        assert lab[a] not in PX and lab[b] not in PY
        PX[lab[a]] = a
        PY[lab[b]] = b
        piv.append(v)
        if full:
            for j in block(a):
                X[j] = f[j]
        else:
            assert lab[a] == lab[b]
            options = [i for i in block(a) if i != a and f[i] != b]
            if drop is None:
                drop = options[0]
            assert drop in options
            i = f[drop]
            j = f[i]
            X[i], X[j] = j, i

    for e, upper, lower in anchor:
        piv.append(e)
        PX[lab[e]] = e
        PY[lab[P[e]]] = P[e]
        X[e], X[lower] = lower, e
    for j in list(U) + [7 * n + i for i in V]:
        piv.append(j)
        PX[lab[j]] = j
        PY[lab[P[j]]] = P[j]
    for a in list(U) + [7 * n + i for i in V]:
        b = PY[lab[a]]
        options = [i for i in block(a) if i != a and f[i] != b]
        assert len(options) == 1, (a, b, block(a))
        drop = options[0]
        i = f[drop]
        j = f[i]
        X[i], X[j] = j, i
    # Each horizontal run. Pair rows in increasing order, leave last vertex free.
    pred = inv(orig)
    for u in HH:
        if pred[u] in HH:
            continue
        j = u
        while j in HH:
            pivot(Ix[j] + 1, True)
            j = orig[orig[j]]
            if pred[j] not in HH:
                break
    for j in range(n, 7 * n):
        if f[j] == j or lab[j] in PX or lab[j] in PY:
            continue
        if j in VV:
            pivot(Jy[j])
        elif j + n in VV:
            pivot(Jy[j + n] + 1)
        else:
            raise ValueError(j)
    assert set(PX) | set(PY) == {r[0] for r in cycles(f) if len(r) == 3}
    X = tuple(X)
    Y = many((X, inv(f)))
    J = conjugate(P, Y)
    assert all(len(r) in (1, 3) for r in cycles(f))
    assert length(X) == length(Y) == len(piv) + sum(len(r) == 3 for r in cycles(X))
    D = list(range(len(f)))
    domain = set()
    rangeD = set()
    for a in piv:
        i, j = X[a], J[a]
        while i != a:
            assert j != a and i not in domain and j not in rangeD
            domain.add(i)
            rangeD.add(j)
            D[i] = j
            i, j = X[i], J[j]
        assert j == a
    # Check the directed graph of matched cycles and longest path.
    st, ed = {}, {}
    for a in piv:
        i, j = X[a], J[a]
        while i != a:
            st[i] = a
            ed[j] = a
            i, j = X[i], J[j]
    adj = {a: [] for a in piv}
    indeg = Counter()
    for i in domain & rangeD:
        adj[st[i]].append(ed[i])
        indeg[ed[i]] += 1
    dist = {a: 1 for a in piv}
    queue = [a for a in piv if not indeg[a]]
    for a in queue:
        for b in adj[a]:
            dist[b] = max(dist[b], dist[a] + 1)
            indeg[b] -= 1
            if not indeg[b]:
                queue.append(b)
    assert len(queue) == len(piv)
    assert max(dist.values()) <= 6 * 210 + 9
    del st, ed, adj, queue, indeg, dist
    seen = set()
    for i in domain - rangeD:
        j = i
        while j in domain:
            seen.add(j)
            j = D[j]
        D[j] = i
    assert seen == domain
    D = tuple(D)
    assert length(D) == length(X)
    assert conjugate(D, J) == X
    xl = labels(X)
    setpiv = set(piv)
    kill = {xl[i] for i in piv}
    for h in cycles(D):
        m = sum(xl[j] not in kill for j in h)
        if len(h) == 1:
            assert m == 1 or h[0] in setpiv
        else:
            assert m == 1
    assert max(map(len, cycles(D))) <= 1270
    return triple(P, T, f, D, X, Y, special)


def triple(P, T, f, D, X, Y, special):
    p = inv(T)
    t = inv(P)
    assert face(p, t) == inv(f)
    R = many((D, inv(t)))
    n = len(p)
    a = (
        tuple(n + p[j] for j in range(n))
        + tuple(range(n))
        + tuple(2 * n + Y[j] for j in range(n))
    )
    b = t + tuple(2 * n + R[j] for j in range(n)) + tuple(n + t[j] for j in range(n))
    ff = face(a, b)
    assert all(len(h) == 3 for h in cycles(ff))
    assert len(cycles(a)) == len(cycles(b)) == n + 1
    assert first(a, n) == p and first(b, n) == t
    connected(a, b)
    assert max(map(len, cycles(a))) <= 504
    assert max(map(len, cycles(b))) <= 5200
    # Check the positive words on y letters after eliminating old and x letters.
    s = labels(a)
    dx = labels(X)
    to_x = {s[2 * n + R[j]]: dx[j] for j in range(n)}
    assert len(to_x) == len(cycles(X))
    assert all(to_x[s[2 * n + R[j]]] == dx[j] for j in range(n))
    for h in cycles(b):
        if h[0] < n:
            continue
        i = h[0] - n
        for j in range(0, len(h), 2):
            assert h[j] == n + i and to_x[s[h[j + 1]]] == dx[i]
            i = D[i]
        assert n + i == h[0]
    print("TRIPLES", 3 * n, max(map(len, cycles(a))), max(map(len, cycles(b))))

    if special is not None:
        symmetric(a, b, P, T, f, D, special, ff)


def symmetric(a, b, P, T, f, D, e, old_f):
    d = len(P)
    v = f[e]
    w = f[v]
    vp = P[e]
    ep = f[f[vp]]
    u = inv(P)[ep]
    h = P[w]
    assert f[ep] == vp and f[w] == e
    assert f[u] == u and f[h] == h
    assert D[u] == w and D[w] == u and D[e] == e
    assert T[e] == e
    xe, ye, yv = d + e, 2 * d + ep, 2 * d + vp
    assert a[e] == xe and a[xe] == e and a[ye] == yv and a[yv] == ye
    assert b[xe] == yv and b[yv] == xe
    tail = (d + w, ye, d + u, 2 * d + h)
    assert tuple(b[i] for i in tail) == tail[1:] + tail[:1]
    assert a[2 * d + h] == 2 * d + h

    def switched(g):
        z = list(g)
        gi = inv(g)
        for i, j in ((e, ye), (xe, yv)):
            z[gi[i]], z[gi[j]] = j, i
        return tuple(z)

    b1 = switched(b)
    assert switched(b1) == b
    assert b1[xe] == xe and b1[yv] == yv
    assert face(a, b1) == old_f
    assert len(cycles(b1)) == d + 1
    connected(a, b1)
    assert first(b1, d) == inv(P)
    # After the split kills the two letters, removing the old private
    # letter recovers all old-site rows. On eliminating those letters
    # the merged row recovers precisely the four-site auxiliary word.
    sites = labels(a)
    assert [i for i in range(d) if sites[i] == sites[e]] == [e]
    assert sites[e] == sites[xe] and sites[yv] == sites[ye]
    moves = next(r for r in cycles(b1) if e in r)
    assert tuple(moves[moves.index(ye) : moves.index(ye) + 4]) == tail[1:] + tail[:1]
    assert len(moves) == 1301
    assert all(1301 % j for j in range(2, 37))
    assert all(len(r) % 1301 or r == moves for r in cycles(b1))
    assert 1301 not in (len(r) for r in cycles(b))
    assert length(a) % 2 == 1
    # Isolate the 1301-cycle as a power, then check its commutator
    # with the A conjugate on the union of their supports.
    c = set(moves)
    assert c & {a[i] for i in moves} == {2 * d + h}
    step = {a[i]: a[b1[i]] for i in c}
    invstep = {j: i for i, j in step.items()}
    pred = {b1[i]: i for i in c}
    moved = {}
    for i in c | step.keys():
        j = pred.get(i, i)
        j = step.get(j, j)
        j = b1[j] if j in c else j
        j = invstep.get(j, j)
        if i != j:
            moved[i] = j
    assert len(moved) == 3 and set(moved.values()) == set(moved)
    assert len(c & moved.keys()) == 2 and 2 * d + h in moved
    print("symmetric", 3 * d, "prime cycle", len(moves))


if __name__ == "__main__":
    u, v = list(cases())[2] if "--large" in sys.argv else next(cases())
    build(*check(*realize(u, v, choose_intervals(u, v), True, return_action=True)))
    # Odd number of transposition terminals, tested after extra lifts.
    a, f, h = (1, 0, 2), (0, 2, 1), (2, 1, 0)
    build(*second(*second(a, f, h, a)))
