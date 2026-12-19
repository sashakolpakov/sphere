"""Reordering a common A,D cycle in the four-return mother."""

from itertools import permutations
from random import Random

from verify_five_directed_returns import parts
from verify_splice_mother import common, direct, dual, splice, test
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, perm


def vertices(h):
    a, x, y = h
    d = mul(a, y)
    return a, d, mul(a, x), mul(d, x)


def star(n):
    return (
        perm(2 * n, list(range(1, 2 * n, 2))),
        tuple(i ^ 1 for i in range(2 * n)),
        tuple((i + (1 if i % 2 else -1)) % (2 * n) for i in range(2 * n)),
    )


def flip(h):
    a, x, y = h
    return mul(a, x), x, mul(x, y, x)


def read(p, s):
    def step(i):
        v = p[i]
        while v not in s:
            v = p[v]
        return s.index(v)

    return tuple(step(i) for i in s)


def group(h):
    a, x, y = h
    z = {i: k for k, edge in enumerate(parts(x), 1) for i in edge}
    return [[z[i], -z[a[i]], z[j], -z[a[j]]] for i, j in parts(y)]


def experiment(h, s, b, rng):
    a, x, y = h
    n = len(a)
    r, r2, p, q = [read(g, s) for g in vertices(h)]
    t = len(s)
    assert r == r2 and cycles(r) == b
    U, V = mul(inv(r), p), mul(inv(r), q)
    # Remove marked arrivals. Check exactly the same connectivity as U,V.
    adj = [{x[i], y[i]} for i in range(n)]
    for i, j in enumerate(a):
        if j not in s:
            adj[i].add(j)
            adj[j].add(i)
    for component in parts(U, V):
        seen = {s[component[0]]}
        stack = list(seen)
        for v in stack:
            for j in adj[v] - seen:
                seen.add(j)
                stack.append(j)
        assert {i for i, v in enumerate(s) if v in seen} == set(component)

    def check(w):
        B = mul(w, r)
        W = list(range(n))
        for i, j in enumerate(w):
            W[s[i]] = s[j]
        updated = mul(tuple(W), a), x, y
        words = group(updated)
        assert nullity((perm(n // 2),), words) == cycles(B)
        if cycles(B) > 1:
            return
        full = sum(map(cycles, vertices(updated))) == n + 4
        assert full == all(cycles(mul(B, k)) + cycles(k) == t + 1 for k in (U, V))
        if full:
            eliminate(test(updated, rng), n // 2)
            a1, d1, p1, q1 = [read(g, s) for g in vertices(updated)]
            assert a1 == d1 == B
            assert mul(inv(B), p1) == U and mul(inv(B), q1) == V

    check(perm(t))
    for w in (
        permutations(range(t))
        if t <= 5
        else (tuple(rng.sample(range(t), t)) for _ in range(60))
    ):
        check(w)


def main():
    rng = Random(4456)
    h, j = flip(star(6)), flip(dual(star(6)))
    for z in (h, j, star(4), splice(dual(star(5)), star(5), [1, 3], [1, 3])):
        for c in common(*vertices(z)[:2]):
            experiment(z, c, 1, rng)
    both = tuple(direct(a, b) for a, b in zip(h, j))
    for m in [2, 3, 5]:
        experiment(
            both, list(range(0, 2 * m, 2)) + list(range(12, 12 + 2 * m, 2)), 2, rng
        )
    disjoint = tuple(direct(p, q) for p, q in zip(star(4), star(5)))
    a, x, y = disjoint
    # A one-site splice with several orbits of <X,Y>.
    merged = mul(perm(18, (1, 9)), a), x, y
    for c in common(*vertices(merged)[:2]):
        experiment(merged, c, 1, rng)
    print("Exact binary dimension, marked orbits and two-prefix reorderings checked")


if __name__ == "__main__":
    main()
