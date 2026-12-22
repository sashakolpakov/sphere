"""Check the two mixed prism reductions and the eight-layer realization."""

from collections import Counter
from functools import cache
from itertools import permutations, product
from random import Random

from verify_matching_layers_in_the_prism import (
    GROUP,
    ONE,
    c,
    combine,
    equations,
    inv,
    layer_test,
    mul,
    orbits,
    pure,
    rank2,
)


@cache
def perms(n):
    return tuple(permutations(range(n)))


def prefix(p, q):
    return c(p) + c(mul(inv(p), q)) == len(p) + c(q)


def full(p):
    return c(p) == 1


def trans(*p):
    return len(orbits(*p)) == 1


def admissible(p):
    n = len(p[0])
    return (
        trans(*p) and sum(c(u) for u in p) == 2 * n + 2 and mul(*p) == tuple(range(n))
    )


def check_integration(n, stats):
    """Normalized g_3(s)=1 and g_i(0)=1, with S3 coefficients."""
    identity = (ONE,) * n
    functions = [(ONE,) + z for z in product(GROUP, repeat=n - 1)]
    for first in product(perms(n), repeat=3):
        p = first + (inv(mul(*first)),)
        if not admissible(p):
            continue
        offsets = [tuple(range(n))]
        for a in p:
            offsets.append(mul(inv(a), offsets[-1]))

        def contribution(i, f, offsets=offsets):
            return tuple(
                mul(f[a], inv(f[b]))
                for a, b in zip(offsets[i], offsets[i + 1], strict=True)
            )

        # Match d0 d1 against d2^{-1} instead of cubing the search.
        tail = {}
        for f in functions:
            d = tuple(inv(g) for g in contribution(2, f))
            tail.setdefault(d, []).append(f)
        direct = set()
        for f in functions:
            d0 = contribution(0, f)
            for g in functions:
                d1 = contribution(1, g)
                key = tuple(mul(a, b) for a, b in zip(d0, d1, strict=True))
                for h in tail.get(key, ()):
                    direct.add((f, g, h, identity))
        projected = set()
        for u in product(
            *(
                [f for f in functions if all(f[i] == f[k] for i, k in enumerate(a))]
                for a in p
            )
        ):
            projected.add(
                tuple(tuple(mul(inv(u[3][j]), f[j]) for j in range(n)) for f in u)
            )
        assert direct == projected
        stats["integration checks"] += 1


def check_positive(n, stats):
    """Compare all normalized h and both positive lists in S3."""
    r = tuple((i + 1) % n for i in range(n))
    choices = [p for p in perms(n) if prefix(p, r)]
    for y, v in product(choices, repeat=2):
        L = mul(r, inv(y))
        D = mul(inv(v), L)
        parts = orbits(L, mul(y, D))
        labels = {s: k for k, t in enumerate(parts) for s in t}
        outputs = set()
        for values in product(GROUP, repeat=len(parts) - 1):
            h = [(ONE, *values)[labels[t]] for t in range(n)]
            d = tuple(mul(h[i], inv(h[j])) for i, j in enumerate(inv(D)))
            for p in [r, y, v]:
                assert d == tuple(mul(h[i], inv(h[j])) for i, j in enumerate(p))
            outputs.add(d)
        assert outputs == pure(y) & pure(v)
        stats["positive checks"] += 1


def choices(a, b, c0):
    n = len(a)
    for u in perms(n):
        if c(u) != n - c(a) + 1 or not prefix(u, mul(b, inv(a))):
            continue
        z = mul(inv(c0), inv(u), b)
        if not full(z) or not full(mul(u, a)):
            continue
        for q1 in perms(n):
            if c(q1) != n - c(c0) + 1 or not full(mul(q1, c0)) or not prefix(q1, z):
                continue
            for q2 in perms(n):
                if c(q2) != n - c(a) + 1 or not full(mul(q2, inv(b), c0)):
                    continue
                q3 = mul(z, inv(q1), inv(q2))
                if c(q3) == n - c(b) + 1 and full(mul(q3, inv(a), c0)):
                    return u, q1, q2, q3
    raise AssertionError((a, b, c0))


def realization(a, b, c0, stats):
    n = len(a)
    identity = tuple(range(n))
    u, q1, q2, q3 = choices(a, b, c0)
    p2, p3 = (mul(c0, q, inv(c0)) for q in [q2, q3])
    y = (a, inv(c0), identity, mul(c0, inv(a)))
    v = (b, inv(c0), mul(c0, inv(b)), identity)
    r = (mul(u, a), mul(q1, inv(c0)), mul(c0, inv(b), p2), mul(p3, c0, inv(a)))
    x, w = [], []
    m = [identity]
    M, L = [], []
    for i in range(4):
        assert full(r[i]) and prefix(y[i], r[i]) and prefix(v[i], r[i])
        m.append(mul(inv(v[i]), r[i], inv(y[i]), m[i]))
        x.append(mul(inv(m[i]), r[i], inv(y[i]), m[i]))
        w.append(mul(inv(m[i]), y[i], m[i + 1]))
        M.append(tuple(j + n for j in m[i]) + inv(m[i]))
        L.append(mul(M[-1], combine(x[i], y[i])))
    assert m[4] == identity
    assert all(admissible(z) for z in [x, y, v, w])
    assert x[1] == w[1] and full(x[2]) and full(w[3])
    assert trans(x[1], w[2], x[3])
    assert layer_test(M, L, stats)
    U, V, S = equations(M, L)
    assert S[4] == tuple(range(2 * n))
    assert len(orbits(*U)) == 2
    for i in range(4):
        assert U[i] == combine(x[i], y[i])
        assert V[i] == combine(v[i], w[i])
    assert (a, b, c0) == (
        tuple(s - n for s in U[0][n:]),
        V[0][:n],
        inv(tuple(s - n for s in U[1][n:])),
    )
    if n <= 4:
        expected = pure(a) & pure(b) & pure(c0)
        direct = {
            d
            for d in pure(y[0]) & pure(v[0])
            if tuple(inv(t) for t in d) in pure(y[1]) & pure(v[1])
        }
        assert expected == direct
    if all(t != identity for t in [q1, q2, q3]):
        stats["three nonempty factors"] += 1


def verify(n, triplets, stats):
    for a, b, c0 in triplets:
        if c(a) + c(b) + c(c0) != n + 2:
            continue
        if any(
            not trans(p, q) or c(mul(inv(p), q)) != c(r)
            for p, q, r in [(a, b, c0), (b, c0, a), (c0, a, b)]
        ):
            continue
        if rank2(n, [[i + 1 for i in f] for p in (a, b, c0) for f in orbits(p)]):
            continue
        assert trans(mul(inv(a), c0), mul(inv(b), c0))
        realization(a, b, c0, stats)


def run():
    stats = Counter()
    rng = Random(916)
    for n in range(1, 6):
        if n <= 3:
            check_integration(n, stats)
        check_positive(n, stats)
        triplets = (
            product(perms(n), repeat=3)
            if n <= 4
            else (rng.choices(perms(n), k=3) for _ in range(15000))
        )
        verify(n, triplets, stats)
    assert stats["three nonempty factors"]
    print(dict(stats))


if __name__ == "__main__":
    run()
