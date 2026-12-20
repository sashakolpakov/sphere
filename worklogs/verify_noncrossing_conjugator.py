"""Check the two noncrossing permutations and the tree of redundant equations."""

from itertools import combinations, product
from random import Random

from verify_all_commuting_registers import invariants
from verify_alternating_paired_products import back, literal, read
from verify_full_first_commutator import choose, expand, power_tree
from verify_positive_three_letter_return import (
    cycles,
    inv,
    mul,
    orbits,
    perm,
    transitive,
)
from verify_two_turn_positive_systems import cotree


def numbers(p):
    return {i: k for k, c in enumerate(orbits(p)) for i in c}


def coordinates(x, v, rng):
    n = len(x)
    s = mul(inv(v), x, v)
    f = mul(s, inv(x))
    assert transitive(x, s)
    g = cycles(x)
    assert g == cycles(v) and cycles(f) == n + 2 - 2 * g
    a = perm(n, *choose(x, f, rng))
    u = mul(a, x)
    assert cycles(u) == 1
    b = mul(u, inv(s))
    assert cycles(a) == cycles(b) == n + 1 - g
    assert sorted(sorted(c) for c in orbits(a, b)) == sorted(
        sorted(c) for c in orbits(f)
    )
    return s, u, f


def check(x, v, rng, exhaust=False):
    n = len(x)
    s, u, f = coordinates(x, v, rng)
    g = cycles(v)
    r = n + 1 - 2 * g
    a, b = numbers(v), numbers(f)
    order = next(orbits(u))
    assert all(b[x[i]] == b[u[i]] == b[s[i]] for i in order)
    rows = [[a[i] + 1 for i in c] for c in orbits(x)]
    words = [[t for t in [-b[i], b[u[i]], -b[u[v[i]]], b[v[i]]] if t] for i in range(n)]
    trees = [cotree(v, s, rng) for _ in range(4)]
    assert all(len(e) == r for e in trees)
    smith = invariants(g, rows)
    for e in trees:
        assert smith == (invariants(r, [words[i] for i in e]) if r else (0, []))
    if n <= 9 and smith == (0, []):
        # Check precisely which equation subsets retain rank over Q.
        for e in combinations(range(n), r):
            if not r:
                continue
            present = [i for i in range(n) if i not in e]
            comp = [{(0, k)} for k in range(g)] + [{(1, k)} for k in range(g)]
            z = numbers(s)
            for i in present:
                p = next(c for c in comp if (0, a[i]) in c)
                q = next(c for c in comp if (1, z[i]) in c)
                if p != q:
                    p.update(q)
                    comp.remove(q)
            assert (len(comp) == 1) == (invariants(r, [words[i] for i in e])[0] == 0)

    def integrate(y):
        h = {0: 0}
        for i in order:
            w = read([h[i], y[i]])
            assert h.setdefault(u[i], w) == w
        assert all(h[f[i]] == h[i] for i in order)
        return tuple(h[c[0]] for c in orbits(f))

    def evaluate(h):
        return tuple(read([back[h[b[i]]], h[b[u[i]]]]) for i in range(n))

    nonabelian = False
    if exhaust:
        for z in product(range(6), repeat=g):
            if not literal(rows, z):
                continue
            y = tuple(z[a[i]] for i in range(n))
            h = integrate(y)
            assert evaluate(h) == y and literal(words, h[1:])
            nonabelian |= any(read([p, q]) != read([q, p]) for p in z for q in z)
    if r <= 3:
        source = product(range(6), repeat=r)
    else:
        source = [[0] * r] + [rng.choices(range(6), k=r) for _ in range(12)]
    for tail in source:
        h = (0, *tail)
        y = evaluate(h)
        assert integrate(y) == h
        for p in (s, x):
            assert all(read(y[i] for i in c) == 0 for c in orbits(p))
        k = [read([h[b[v[i]]], back[h[b[i]]]]) for i in range(n)]
        ok = [y[v[i]] == y[i] for i in range(n)]
        assert ok == [k[i] == k[s[i]] for i in range(n)]
        for e in trees:
            assert literal([words[i] for i in e], tail) == all(ok)
        if all(ok):
            assert literal(rows, [y[c[0]] for c in orbits(v)])
    return nonabelian


def main():
    rng = Random(38229)
    # This example has positive rows abc, aa, aa. Its models include noncommuting labels.
    assert check((2, 5, 3, 0, 6, 1, 4), (6, 5, 2, 3, 1, 0, 4), rng, True)
    for g in (1, 2, 3, 4, 7):
        for m in (1, 3, 5):
            x, v = power_tree(g, m, rng)
            check(x, v, rng, g <= 4)
            xx, vv, *_ = expand(x, v, {rng.randrange(len(v))})
            check(xx, vv, rng)
    print(
        "Verified noncrossing extraction, tree rank, both gauges and noncommuting group equations."
    )


if __name__ == "__main__":
    main()
