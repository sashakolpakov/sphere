"""Exact integration of the return rows with values in S_3."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_cross_label_components import rank
from verify_cubic_extension_cube import orbits
from verify_independent_crossing_forests import inputs, trees
from verify_pure_square_trees import chart, transports
from verify_residue_complements import cycles, inv, mul
from verify_second_crossing_joins import cycle_ids, rows

I = (0, 1, 2)
S = list(permutations(I))
rng = Random(1121)
stats = Counter()


def recover(k, z, c, a, w, x, rowtree=()):
    n = len(k)
    assert all(mul(x[i], x[k[i]]) == x[z[i]] for i in range(n))
    arcs = [[] for i in k]
    for i in k:
        arcs[i].append((c[i], x[i]))
        arcs[i].append((a[i], inv(x[a[i]])))
    for j in rowtree:
        arcs[c[j]].append((k[j], I))
        arcs[k[j]].append((c[j], I))
    h = {}
    for start in range(n):
        if start in h:
            continue
        h[start] = I
        q = [start]
        for i in q:
            for j, l in arcs[i]:
                b = mul(h[i], l)
                if j not in h:
                    h[j] = b
                    q.append(j)
                assert h[j] == b
    for i in k:
        assert h[i] == h[w[i]] and h[c[i]] == mul(h[i], x[i])
        assert (
            mul(inv(h[i]), h[c[i]], inv(h[k[i]]), h[c[k[i]]], inv(h[c[z[i]]]), h[z[i]])
            == I
        )
    return tuple(h[i] for i in range(n))


def exact(k, z):
    n = len(k)
    c = mul(k, z, inv(k))
    a = mul(inv(k), z)
    w = mul(c, a)
    y = mul(k, inv(c))
    gs = list(orbits(c, a))
    if sum(len(cycles(p)) for p in (c, a, w)) != n + 2 * len(gs):
        return
    stats["tables"] += 1
    origins = {s[0] for s in gs}
    free = [f for f in cycles(w) if origins.isdisjoint(f)]
    possible = set()
    data = list(rows(y, z, k, c))
    for vs in product(S, repeat=len(free)):
        h = [I] * n
        for f, v in zip(free, vs, strict=True):
            for t in f:
                h[t] = v
        if all(
            mul(*(inv(h[t]) if j % 2 == 0 else h[t] for j, t in enumerate(row))) == I
            for row in data
        ):
            possible.add(tuple(h))
    for x in product(S, repeat=n):
        if all(mul(x[i], x[k[i]]) == x[z[i]] for i in k):
            h = recover(k, z, c, a, w, x)
            possible.remove(h)
            stats["solutions"] += 1
            if any(mul(i, j) != mul(j, i) for i, j in product(x, repeat=2)):
                stats["noncommuting solutions"] += 1
    assert not possible


def flag_test(r):
    b, c = transports(r)
    k, z, u, g, o = chart(b, c)
    y = mul(k, inv(c))
    a = mul(inv(k), z)
    w = mul(c, a)
    idx = cycle_ids(w)
    data = list(rows(y, z, k, c))

    def bit(i):
        return 1 << idx[i]

    mat = [
        bit(i) ^ bit(j) ^ bit(l) ^ bit(t) ^ bit(v) ^ bit(e) for i, j, l, t, v, e in data
    ]
    h = len(cycles(w))
    assert rank(mat) == h - 2 * o + 1
    for _ in range(6):
        letters, relators = trees(k, u, g)
        vals = [rng.choice(S) for i in range(o)]
        x = [mul(inv(vals[u[i]]), vals[u[k[i]]]) for i in range(len(k))]
        f = recover(k, z, c, a, w, x, relators)
        assert all(f[c[j]] == f[k[j]] for j in relators)
        lower = [bit(i) ^ bit(c[i]) for i in letters]
        upper = [bit(c[i]) ^ bit(k[i]) for i in relators]
        assert rank(mat + lower) == rank(mat + upper) == h - o
        assert rank(mat + lower + upper) == h - 1
        stats["independent tree pairs"] += 1


if __name__ == "__main__":
    for m in range(1, 5):
        for k, z in product(permutations(range(m)), repeat=2):
            exact(k, z)
    for d in (4, 5):
        flag_test(inputs(d))
    print(dict(stats))
    assert stats["noncommuting solutions"]
