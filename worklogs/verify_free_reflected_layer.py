"""Check the single-layer presentations and noncommutative cycle eliminations."""

from itertools import product
from random import Random

from verify_dihedral_hamilton_tables import add, cycles, neg, rank, seed


def compose(*ps):
    def apply(t):
        for p in reversed(ps):
            t = p[t]
        return t

    return {t: apply(t) for t in ps[0]}


def inverse(p):
    return {v: u for u, v in p.items()}


def check_layer(base, depth, rng):
    H, h = seed(base, depth)
    n = len(H)
    index = {t: i for i, t in enumerate(h)}
    identity = {t: t for t in h}
    r, c, d = {}, {}, {}
    for (x, y), value in h.items():
        p, q = add(x, value, base), add(y, neg(value, base), base)
        r[x, y] = x, q
        c[x, y] = p, y
        d[x, y] = p, q
    moves = (identity, r, c, d)

    def diff(k, t, u):
        return (1 << (3 * index[t] + k)) ^ (1 << (3 * index[u] + k))

    for a, b in product(range(2), repeat=2):
        slot = 2 * a + b
        R = compose(moves[slot ^ 1], inverse(moves[slot]))
        S = compose(moves[slot ^ 2], inverse(moves[slot]))
        E = {(x, y): (y, x) if a != b else (neg(y, base), neg(x, base)) for x, y in h}
        assert compose(E, R, E) == S
        old = [diff(0, i, R[i]) ^ diff(1, i, S[i]) ^ diff(2, R[i], S[i]) for i in h]
        assert rank(old) == n * n - 1
        for trial in range(6):
            X = {}
            for line in cycles(R):
                assert len(line) == n
                phase = 0 if trial == 0 else rng.randrange(n)
                X.update({t: line[(phase - i) % n] for i, t in enumerate(line)})
            Y = compose(E, X, E)
            F, G = compose(inverse(R), X), compose(inverse(S), Y)
            assert G == compose(E, F, E)
            assert compose(Y, E, X) == E
            extra = []
            for orbit in cycles(E):
                v = 0
                for t in orbit:
                    u, w = X[t], E[X[t]]
                    v ^= diff(0, t, u) ^ diff(2, u, w) ^ diff(1, w, E[t])
                extra.append(v)
            for P, Q in ((X, Y), (F, G)):
                for orbit in cycles(compose(Q, P)):
                    if any(t == P[t] or t == Q[t] for t in orbit):
                        continue
                    v = 0
                    for t in orbit:
                        v ^= diff(0, t, P[t]) ^ diff(1, P[t], Q[P[t]])
                    extra.append(v)
            assert rank(old + extra) - rank(old) == (n - 1) * (n - 2) // 2


def check_cycles(rng):
    # Labels in S_7, multiplied in traversal order.
    one = tuple(range(7))

    def mul(*values):
        a = one
        for b in values:
            a = tuple(b[i] for i in a)
        return a

    def inv(a):
        return tuple(a.index(i) for i in one)

    def power(a, k):
        return mul(*([a] * k))

    for k in range(1, 30):
        # Vertices 2i=p_i, 2i+1=q_i.
        P = {i: i ^ 1 for i in range(2 * k)}
        E = {i: (i + (1 if i % 2 else -1)) % (2 * k) for i in P}
        Q = compose(E, P, E)
        for _ in range(4):
            w = tuple(rng.sample(one, len(one)))
            d, z = (power(w, 2), power(w, k)) if k % 2 else (w, power(w, k // 2))
            if k % 2:
                assert mul(z, inv(power(d, (k - 1) // 2))) == w
            a, ds = {}, {}
            prior = one
            for i in range(k):
                x = (
                    tuple(rng.sample(one, len(one)))
                    if i + 1 < k
                    else mul(inv(prior), z)
                )
                a[2 * i], a[2 * i + 1] = x, inv(x)
                ds[2 * i] = mul(inv(prior), d, prior)
                prior = mul(prior, x)
                ds[2 * i + 1] = mul(inv(prior), inv(d), prior)
            assert prior == z
            b = {E[i]: mul(inv(ds[i]), a[i]) for i in P}
            for i in P:
                assert ds[E[i]] == inv(ds[i])
                assert ds[P[i]] == mul(inv(a[i]), inv(ds[i]), a[i])
                assert b[Q[i]] == inv(b[i])
            for orbit in cycles(compose(Q, P)):
                assert mul(*(mul(a[i], b[P[i]]) for i in orbit)) == one


if __name__ == "__main__":
    rng = Random(682)
    for base, depth in ((5, 0), (3, 1), (5, 1)):
        check_layer(base, depth, rng)
    check_cycles(rng)
    print("72 layer ranks and 116 noncommutative cycle substitutions passed")
