"""Check the matching-layer partition and the local realization in the prism."""

from collections import Counter
from functools import cache
from itertools import permutations, product
from random import Random

from verify_three_letter_square_root import c, inv, mul, orbits, rank2

GROUP = tuple(permutations(range(3)))
ONE = GROUP[0]


def ids(p):
    labels = [None] * len(p)
    for j, r in enumerate(orbits(p)):
        for i in r:
            labels[i] = j
    return labels


def restrict(p, r):
    pos = {v: i for i, v in enumerate(r)}
    return tuple(pos[p[i]] for i in r)


def equations(M, A):
    k = len(M)
    U = [mul(m, a) for m, a in zip(M, A, strict=True)]
    V = [mul(M[0], A[i], M[(i + 1) % k], M[0]) for i in range(k)]
    S = [tuple(range(len(M[0])))]
    for p in U:
        S.append(mul(S[-1], p))
    assert S[-1] == mul(*V)
    return U, V, S


def layer_test(M, A, stats):
    h = len(M[0])
    n = h // 2
    k = len(M)
    U, V, S = equations(M, A)
    assert all(
        c(m) == n and mul(m, m) == S[0] and c(a) == 1 for m, a in zip(M, A, strict=True)
    )
    assert all(c(p) == n + 1 for p in U + V)
    first = [
        [i * n + v + 1 for i, v in enumerate(x)]
        for x in zip(*(ids(p) for p in M), strict=True)
    ]
    second = [
        [first[inv(S[i])[y]][i] for y in f for i in range(k)]
        for f in orbits(inv(S[-1]))
    ]
    j = len(orbits(*M))
    assert rank2(k * n, first) == k * n - h + j
    stats["layer inputs"] += 1
    if rank2(k * n, first + second) != k - 1:
        return False
    stats["layer binary full"] += 1
    a = len(orbits(*U))
    b = len(orbits(*V))
    parts = orbits(*(U + V))
    assert len(parts) == j + 1 and a == b
    assert c(S[-1]) == k * (n - 1) - 2 * n + 2 * a
    assert len(orbits(*(mul(M[0], m) for m in M))) == 2 * j
    where = {i: t for t, f in enumerate(parts) for i in f}
    for f in orbits(*M):
        assert len({where[i] for i in f}) == 2
        assert all(where[i] != where[m[i]] for m in M for i in f)
    if k == 2:
        q = mul(M[1], M[0])
        for f in parts:
            p, r, t = (restrict(w, f) for w in [*U, q])
            assert local(p, r, t)
    return True


def local(U, V, Q):
    m = len(U)
    a = mul(U, Q)
    b = mul(inv(Q), V)
    phi = mul(U, V)
    r = len(orbits(U, V))
    s = len(orbits(a, b))
    return (
        len(orbits(U, Q)) == len(orbits(V, Q)) == 1
        and c(U) + c(Q) + c(a) == c(V) + c(Q) + c(b) == m + 2
        and c(U) + c(V) + c(phi) == m + 2 * r
        and c(a) + c(b) + c(phi) == m + 2 * s
    )


def prefix(U, Q):
    # Take a spanning tree of the bipartite incidence graph, retaining
    # the selected site order within each cycle of Q.
    i, j = ids(U), ids(Q)
    nodes = list(range(c(U) + c(Q)))
    used = set()
    for s in range(len(Q)):
        x, y = nodes[i[s]], nodes[c(U) + j[s]]
        if x != y:
            nodes = [x if z == y else z for z in nodes]
            used.add(s)
    assert len(set(nodes)) == 1
    P = list(range(len(Q)))
    for r in orbits(Q):
        w = [s for s in r if s in used]
        for x, y in zip(w, w[1:] + w[:1], strict=True):
            P[x] = y
    P = tuple(P)
    assert c(mul(P, U)) == 1 and c(P) == len(P) - c(U) + 1
    assert c(P) + c(mul(inv(P), Q)) == len(Q) + c(Q)
    return P


def combine(p, q):
    return p + tuple(len(p) + i for i in q)


def word_test(f, orders):
    return all(mul(*(f[j] for j in w)) == ONE for w in orders)


@cache
def pure(p):
    return {g for g in product(GROUP, repeat=len(p)) if word_test(g, orbits(p))}


def realization(U, V, Q, stats):
    stats["local inputs"] += 1
    m = len(U)
    P = prefix(U, Q)
    G = prefix(V, inv(Q))
    M = tuple((i + m) % (2 * m) for i in range(2 * m))
    N = mul(combine(Q, inv(Q)), M)
    A = mul(M, combine(U, P))
    B = mul(N, combine(V, mul(inv(Q), G, Q)))
    passed = layer_test([M, N], [A, B], stats)
    phi = mul(U, V)
    Z = inv(phi)
    X, Y = inv(U), inv(mul(U, Q))
    assert mul(X, inv(Y)) == Q and mul(X, inv(Z)) == V
    if len(orbits(X, Z)) == len(orbits(Y, Z)) == 1:
        assert c(X) + c(Y) + c(Z) == m + 2
        for a, b in [(X, Y), (X, Z), (Y, Z)]:
            assert c(a) + c(b) + c(mul(inv(a), b)) == m + 2
    if m > 4:
        return
    R, T, S = equations([M, N], [A, B])
    central = next(f for f in orbits(*(R + T)) if 0 in f)
    assert set(central) == set(range(m))
    assert len(orbits(*(R + T))) == c(Q) + 1
    zcycles = orbits(Z)
    layers = orbits(inv(S[-1]))
    ms = inv(S[1])
    idx = ids(Q)
    binary = [[t for i in f for t in (1 + idx[i], 1 + idx[X[i]])] for f in zcycles]
    assert passed == (rank2(c(Q), binary) == 1)

    generated = set()
    for rest in product(GROUP, repeat=c(Q) - 1):
        vals = (ONE,) + rest
        f = tuple(vals[j] for j in idx)
        g = tuple(mul(f[i], inv(f[X[i]])) for i in range(m))
        assert word_test(g, orbits(X) + orbits(Y))
        h = f + f
        assert all(h[i] == h[M[i]] == h[N[i]] for i in range(2 * m))
        y = tuple(mul(h[i], inv(h[ms[i]])) for i in range(2 * m))
        assert y[:m] == g and set(y[m:]) == {ONE}
        assert word_test(y, layers) == word_test(g, zcycles)
        generated.add(g)
    direct = pure(X) & pure(Y)
    assert generated == direct
    stats["S3 integrations"] += len(generated)
    if passed and c(phi) > c(Q):
        stats["disconnected central pair"] += 1


def matchings(seq):
    if not seq:
        yield ()
        return
    i = seq[0]
    for j in seq[1:]:
        for f in matchings([x for x in seq[1:] if x != j]):
            yield ((i, j), (j, i)) + f


def layers(h, k, samples, rng, stats):
    n = h // 2
    matches = [tuple(dict(f)[i] for i in range(h)) for f in matchings(list(range(h)))]
    full = [p for p in permutations(range(h)) if c(p) == 1]
    allows = {
        (m, r): [p for p in full if c(mul(m, p)) == c(mul(p, r)) == n + 1]
        for m in matches
        for r in matches
    }

    def candidates(M):
        return [allows[M[i], M[(i + 1) % k]] for i in range(k)]

    if not samples:
        for tail in product(matches, repeat=k - 1):
            M = [matches[0], *tail]
            for A in product(*candidates(M)):
                layer_test(M, A, stats)
    else:
        for _ in range(samples):
            M = rng.choices(matches, k=k)
            A = [rng.choice(f) for f in candidates(M)]
            layer_test(M, A, stats)


def run():
    stats = Counter()
    rng = Random(134)
    for h in [2, 4, 6]:
        layers(h, 2, 0, rng, stats)
        layers(h, 3, 0 if h < 6 else 300, rng, stats)
    for m in range(1, 5):
        for U, V, Q in product(permutations(range(m)), repeat=3):
            if local(U, V, Q):
                realization(U, V, Q, stats)
    assert stats["disconnected central pair"]
    print(dict(stats))


if __name__ == "__main__":
    run()
