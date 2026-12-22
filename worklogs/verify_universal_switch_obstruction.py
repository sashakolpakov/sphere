"""Run from repo root with PYTHONPATH=worklogs python3 -B, optional --flags."""

import sys
from random import Random

from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs
from verify_universal_six_pair_line import bare, compose, inverse_word, reduce_word


def concatenate(*pp):
    n = len(pp[0])
    return tuple(n * r + i for r, p in enumerate(pp) for i in p)


def update(labels, perm):
    return tuple(
        reduce_word(labels[i] + inverse_word(labels[j])) for i, j in enumerate(perm)
    )


def expected_closed(X, Y, Z):
    links = [{X[i], Y[i]} for i in range(len(X))]
    for i, t in enumerate(X):
        if i == t:
            v = X[Z[i]]
            links[i].add(v)
            links[v].add(i)
    seen = set()
    q = 0
    for i in range(len(X)):
        if i in seen:
            continue
        q += 1
        seen.add(i)
        path = [i]
        for u in path:
            for v in links[u]:
                if v not in seen:
                    path.append(v)
                    seen.add(v)
    return q


def check(X, Y, Z, rng):
    k = len(X)
    j = k - c(X)
    unit = tuple(range(k))
    assert mul(X, X) == unit and mul(X, Y, X, Z) == mul(Z, X)

    def exchange(p):
        return tuple(i + len(p) for i in p) + inv(p)

    V0, V1, V2 = exchange(unit), exchange(inv(Z)), concatenate(unit, Y)
    B0, B1, B2 = concatenate(X, unit), exchange(X), exchange(mul(X, Z, X))
    B = concatenate(B0, B1, B2)
    V = concatenate(V0, V1, V2)
    n = len(V)
    S = tuple((i + 2 * k) % n for i in range(n))
    M = mul(B, V, B)
    assert M == concatenate(B1, B2, B0)
    assert mul(S, M) == mul(B, S)
    assert o(S, V) == o(Y, Z)
    assert mul(V2, V1, V0) == concatenate(Z, mul(Y, inv(Z)))
    assert c(S) == 2 * k and c(V) == 4 * k - j
    assert c(mul(S, V)) == c(Z) + c(mul(Y, inv(Z)))
    assert c(S) + c(V) + c(mul(S, V)) - n == c(Y) + c(Z) + c(mul(Y, inv(Z))) - k

    a = tuple(
        () if i == t else (i + 1,) if i < t else (-t - 1,) for i, t in enumerate(X)
    )
    x0 = a + ((),) * k
    x1 = update(x0, B1)
    assert x1 == a + a
    x2 = update(x1, B2)
    v = x0 + x1 + x2
    assert all(v[i] == inverse_word(v[t]) for i, t in enumerate(B))
    L = compose((B, v), bare(V), (B, v))
    R = compose(bare(inv(S)), (B, v), bare(S))
    assert L[0] == R[0] and L[1][: 4 * k] == R[1][: 4 * k]
    for i in range(k):
        assert x2[i] == reduce_word(a[i] + a[Z[X[i]]])
        assert L[1][4 * k + i] == reduce_word(
            a[i] + a[Z[X[i]]] + inverse_word(a[Z[i]]) + a[i]
        )
        assert R[1][4 * k + i] == a[i]
        assert not L[1][5 * k + i] and not R[1][5 * k + i]

    pieces = orbs(B, V)
    assert len(pieces) == 2 * k - 2 * j + c(mul(X, Z))
    assert all(len(p) <= 4 for p in pieces if p[0] // (2 * k) != 1)
    assert sorted(len(p) for p in pieces if p[0] // (2 * k) == 1) == sorted(
        2 * len(p) for p in orbs(mul(X, Z))
    )
    qstar = expected_closed(X, Y, Z)
    if all(i != t for i, t in enumerate(X)):
        assert qstar == o(X, Y)
    if o(Y, Z) > 1:
        return
    assert o(S, M) == 1
    for trial in range(6):

        def submatching(p, trial=trial):
            return (
                cyc(n, *(row for row in orbs(p) if len(row) == 2 and rng.randrange(2)))
                if trial >= 2
                else p
                if trial
                else tuple(range(n))
            )

        h, g = submatching(M), submatching(V)
        ss = mul(S, h, g)
        mm = mul(g, M, g)
        assert c(ss) <= 2 * k and mul(ss, mm) == mul(B, ss)
        assert o(ss, B, V) == 1
        t = o(mm, B)
        b = o(ss, mm)
        R = concatenate(ss, inv(ss))
        E = exchange(mm)
        d = o(R, E)
        h0 = t - len(pieces) - b + 1
        g0 = d + n - (c(R) + c(E) + c(mul(R, E))) // 2
        assert min(h0, g0) >= 0, (k, trial, n, d, c(R), c(E), c(mul(R, E)), h0, g0)
        assert h0 + g0 >= 1 + j - c(mul(X, Z))
        singletons = [i for i, z in enumerate(mm) if i == z]
        n1 = n + len(singletons)
        P = list(mm) + singletons
        for a0, i in enumerate(singletons, n):
            P[i] = a0
        P = tuple(P)
        R = ss + tuple(range(n, n1))
        Q = mul(R, P, inv(R))
        q = o(P, Q) - t + len(singletons)
        assert q == qstar
        gamma = 2 * b - c(R) + c(P) - o(P, Q)
        minimum = 2 + j - c(mul(X, Z)) - qstar
        assert h0 + gamma >= minimum
        if not trial:
            assert h0 + gamma == minimum
            assert h0 == 0 and g0 == 1 + j - c(mul(X, Z))


def perfect(X, Y, Z, rng):
    k = len(X)
    fixed = [i for i, u in enumerate(X) if i == u]
    n = k + 3 * len(fixed)
    xp = list(X) + [None] * (n - k)
    zp = list(Z) + [None] * (n - k)
    yp = list(Y) + [None] * (n - k)
    fp = list(mul(Y, inv(Z))) + [None] * (n - k)
    Q = mul(X, Z)
    iz = inv(Z)
    vals = [() if a == i else (i + 1,) if i < a else (-a - 1,) for i, a in enumerate(X)]
    for j, h in enumerate(fixed):
        u, v, w = range(k + 3 * j, k + 3 * j + 3)
        xp[u], xp[h], xp[v], xp[w] = h, u, w, v
        zp[iz[h]], zp[u], zp[w], zp[v] = u, w, h, v
        yp[v], yp[Q[h]], yp[u], yp[w] = Q[h], v, w, u
        fp[u], fp[h], fp[w] = fp[h], u, w
        vals += [(), inverse_word(vals[Z[h]]), vals[Z[h]]]
    repl = {Q[h]: k + 3 * j + 1 for j, h in enumerate(fixed)}
    fp = tuple(repl.get(p, p) for p in fp)
    fp = list(fp)
    for p, v in repl.items():
        fp[v] = p
    xp, yp, zp = tuple(xp), tuple(yp), tuple(zp)
    assert all(i != p for i, p in enumerate(xp))
    assert tuple(fp) == mul(yp, inv(zp))
    assert c(yp) + c(zp) + c(tuple(fp)) - n == c(Y) + c(Z) + c(mul(Y, inv(Z))) - k
    assert o(Y, Z) == o(yp, zp)
    assert mul(xp, zp)[:k] == Q
    assert c(mul(xp, zp)) == c(Q) + len(fixed)
    assert expected_closed(X, Y, Z) == o(xp, yp)
    for j, h in enumerate(fixed):
        u, v, w = range(k + 3 * j, k + 3 * j + 3)
        assert (zp[v], zp[xp[v]]) == (v, h)
        assert xp[u] == h and zp[u] == w and zp[h] != v and zp[h] != w
    for i, p in enumerate(xp):
        assert vals[i] == inverse_word(vals[p])
        word = reduce_word(vals[i] + vals[zp[p]] + inverse_word(vals[zp[i]]))
        assert word == (
            reduce_word(vals[i] + vals[Z[X[i]]] + inverse_word(vals[Z[i]]))
            if i < k
            else ()
        )
    check(xp, yp, zp, rng)
    return n


def keep_cycles(X, Y, Z, rng):
    k = len(X)
    fixed = [i for i, u in enumerate(X) if i == u]
    n = k + 3 * len(fixed)
    xp = list(X) + [None] * (n - k)
    yp = list(Y) + [None] * (n - k)
    Q = mul(X, Z)
    qp = list(Q) + [None] * (n - k)
    vals = [() if a == i else (i + 1,) if i < a else (-a - 1,) for i, a in enumerate(X)]
    names = []
    p = list(range(n))
    for j, h in enumerate(fixed):
        u, v, w = range(k + 3 * j, k + 3 * j + 3)
        names.append((h, u, v, w))
        xp[u], xp[h], xp[v], xp[w] = v, w, u, h
        qp[h], qp[u], qp[v], qp[w] = u, v, w, Q[h]
        yp[v], yp[w], yp[u], yp[Q[h]] = w, v, Q[h], u
        p[h], p[w] = w, h
        vals += [vals[Q[h]], inverse_word(vals[Q[h]]), ()]
    p = tuple(p)
    xp, yp, qp = tuple(xp), tuple(yp), tuple(qp)
    zp = mul(p, Z + tuple(range(k, n)), p, cyc(n, *((h, v) for h, u, v, w in names)))
    assert mul(xp, zp) == qp and c(qp) == c(Q)
    assert mul(qp, xp) == mul(yp, qp)
    assert all(a != i for i, a in enumerate(xp))
    fp = list(mul(Y, inv(Z))) + [None] * (n - k)
    for h, u, v, w in names:
        fp[w], fp[h] = fp[h], w
    for layer in (0, 1):
        subs = (
            {Y[h]: v for h, u, v, w in names}
            if not layer
            else {Q[h]: u for h, u, v, w in names}
        )
        fp = [subs.get(i, i) for i in fp]
        for t, i in subs.items():
            fp[i] = t
    assert tuple(fp) == mul(yp, inv(zp))
    assert o(Y, Z) == o(yp, zp)
    assert expected_closed(X, Y, Z) == o(xp, yp)
    for i, a in enumerate(xp):
        assert vals[i] == inverse_word(vals[a])
        word = reduce_word(vals[i] + vals[zp[a]] + inverse_word(vals[zp[i]]))
        assert word == (
            reduce_word(vals[i] + vals[Z[X[i]]] + inverse_word(vals[Z[i]]))
            if i < k
            else ()
        )
    check(xp, yp, zp, rng)
    return max(map(len, orbs(qp)))


def main():
    rng = Random(83763)
    for k in range(1, 65):
        for _ in range(6):
            Z = tuple(rng.sample(range(k), k))
            p = tuple(rng.sample(range(k), 2 * rng.randint(0, k // 2)))
            X = cyc(k, *zip(p[::2], p[1::2]))
            Y = mul(X, Z, X, inv(Z), X)
            check(X, Y, Z, rng)
            if k <= 16:
                keep_cycles(X, Y, Z, rng)
    for k in range(2, 55, 2):
        sites = tuple(rng.sample(range(k), k))
        x0 = cyc(k, *zip(sites[::2], sites[1::2]))
        z0 = tuple(rng.sample(range(k), k))
        y0 = mul(x0, z0, x0, inv(z0), x0)
        for m in (0, k // 2, k):
            X = x0 + tuple(range(k, k + m))
            Z = list(z0) + [None] * m
            for u, i in enumerate(rng.sample(range(k), m), k):
                Z[i], Z[u] = u, Z[i]
            Z = tuple(Z)
            Y = mul(X, Z, X, inv(Z), X)
            assert c(mul(x0, z0)) == c(mul(X, Z))
            assert o(x0, y0) == expected_closed(X, Y, Z)
            check(X, Y, Z, rng)
            if k <= 20:
                perfect(X, Y, Z, rng)
                keep_cycles(X, Y, Z, rng)
    print(
        "384 checks and 81 insertion checks, including free-word substitutions and switched losses"
    )
    if "--flags" in sys.argv:
        from verify_involution_square_trees import construct, flag_matchings, regina

        for sph in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
            r = flag_matchings(sph)
            rows = (r[2], tuple(range(len(r[0]))), r[1], r[0])
            X, Y, Z, _, j = construct(rows)
            check(X, Y, Z, rng)
            k = len(X)
            assert j == 180 * sph.size() and k < 420 * sph.size()
            assert c(Y) + c(Z) + c(mul(Y, inv(Z))) == k + 2 and o(Y, Z) == 1
            assert 1 + j - c(mul(X, Z)) > 145 * sph.size()
            from verify_involution_square_trees import transports

            x0, c0 = transports(rows)
            y0 = mul(c0, x0, inv(c0))
            assert perfect(X, Y, Z, rng) < 600 * sph.size()
            assert keep_cycles(X, Y, Z, rng) <= 33
            q = expected_closed(X, Y, Z)
            assert q == o(x0, y0) <= 24 * sph.size()
            assert c(mul(X, Z)) == 22 * sph.size()
            assert 2 + j - c(mul(X, Z)) - q >= 134 * sph.size() + 2
            print(
                "N, k, j, q*, minimum leaf budget",
                sph.size(),
                k,
                j,
                q,
                2 + j - c(mul(X, Z)) - q,
            )


if __name__ == "__main__":
    main()
