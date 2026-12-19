"""Build the single new dihedral orbit and invert it by first return."""

from itertools import pairwise
from random import Random

from verify_common_cycle_reorder import group, read, star, vertices
from verify_five_directed_returns import orbits, parts
from verify_splice_mother import direct, dual, induced, test
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, perm, transitive


def choose(p, q):
    r = len(p)
    a = p
    l = perm(r)
    for block in parts(q):
        for i, j in pairwise(block):
            owner = orbits(a)
            if owner[i] != owner[j]:
                t = perm(r, (i, j))
                a = mul(a, t)
                l = mul(l, t)
    assert cycles(a) == 1
    assert cycles(l) + cycles(mul(inv(l), q)) == r + cycles(q)
    return p, l


def build(k, l):
    r = len(k)
    c = mul(k, l)
    assert cycles(c) == cycles(mul(k, inv(l))) == 1
    x = tuple(i ^ 1 for i in range(4 * r))
    y = perm(
        4 * r,
        *[(4 * i + 2, 4 * k[i]) for i in range(r)],
        *[(4 * i + 1, 4 * inv(l)[i] + 3) for i in range(r)],
    )
    d = tuple(
        4 * c[i // 4] if i % 4 == 2 else i if i % 4 == 3 else i + 1
        for i in range(4 * r)
    )
    h = mul(d, y), x, y
    assert transitive(x, y)
    assert all(cycles(g) == r + 1 for g in vertices(h))
    eliminate(group(h) + [[1]], 2 * r)
    cuts = [4 * i for i in c]
    assert [read(g, cuts) for g in vertices(h)] == [
        mul(inv(k), c),
        c,
        mul(inv(l), c),
        c,
    ]
    return h


def record(old, s, rng):
    p, d, q, dx = vertices(old)
    n = len(p)
    P, Q = read(p, s), read(q, s)
    assert transitive(P, Q)
    k, l = choose(P, Q)
    if rng.randrange(2):
        l, k = choose(Q, P)
    c = mul(k, l)
    h = build(k, l)
    a, x, y = [direct(u, v) for u, v in zip(old, h)]
    w = list(range(len(a)))
    for i, b in enumerate(s):
        w[n + 4 * c[i]] = b
        w[b] = n + 4 * i
    out = mul(tuple(w), a), x, y
    g, e, t, f = vertices(out)
    assert len(parts(x, y)) == len(parts(old[1], old[2])) + 1
    assert set(next(z for z in parts(x, y) if n in z)) == set(range(n, len(a)))
    assert {g[i] for i in range(n, len(a)) if g[i] < n} == set(s)
    assert induced(e, range(n)) == d and induced(f, range(n)) == dx
    assert mul(induced(e, range(n)), old[2]) == p
    assert read(g, s) == mul(inv(k), P)
    assert read(t, s) == mul(inv(l), Q)
    assert (
        cycles(induced(g, range(n))) + cycles(induced(t, range(n)))
        == cycles(p) + cycles(q) + len(s) - 1
    )
    av, bv = orbits(g), orbits(t)
    for i in range(len(s)):
        assert av[n + 4 * i + 2] == av[n + 4 * k[i] + 1] == av[n + 4 * inv(l)[i] + 3]
        assert bv[s[i]] == bv[n + 4 * k[i] + 1] == bv[n + 4 * i + 3]
    eliminate(test(out, rng), len(a) // 2)
    return out


def connected(h, r, rng):
    a, x, _ = h
    f, g = orbits(a), orbits(mul(a, x))
    chosen = {rng.randrange(len(a))}
    while len(chosen) < r:
        u = {f[i] for i in chosen}
        v = {g[i] for i in chosen}
        chosen.add(
            rng.choice(
                [
                    j
                    for j in range(len(a))
                    if j not in chosen and (f[j] in u or g[j] in v)
                ]
            )
        )
    return rng.sample(sorted(chosen), r)


def main():
    rng = Random(944)
    for n in range(2, 11):
        h = dual(star(n))
        for r in [1, 2, 3, 5, 6]:
            h = record(h, connected(h, r, rng), rng)
    print("Single-orbit additions, projected cycle refinements and inverses checked")


if __name__ == "__main__":
    main()
