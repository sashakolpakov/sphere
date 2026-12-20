"""Check rotation circuits, the based graph transpose and the free-product colors."""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import gcd
from random import Random

from verify_common_block_orbits import centralizer, orbits
from verify_double_coset_paths import (
    ONE,
    S3,
    clock,
    count,
    cycles,
    inv,
    mul,
    perm,
    rank,
    valid,
)
from verify_two_independent_complements import factors


def roots(parts):
    return {i: min(c) for c in parts for i in c}


def prefix(a, b):
    return count(a) + count(mul(inv(a), b)) == len(a) + count(b)


def examples(rng):
    for n in range(1, 4):
        s = clock(n)
        group = list(permutations(range(n)))
        options = {
            a: [d for d in group if prefix(d, mul(inv(a), s))]
            for a in group
            if prefix(a, s)
        }
        for p, choices in options.items():
            for lam in group:
                q = mul(inv(lam), p, lam)
                for d, f in product(choices, options.get(q, ())):
                    yield p, q, d, f, lam
    for n in range(4, 32):
        s = clock(n)
        for _ in range(60):
            p, d = factors(s, rng)
            h = perm(n)
            for _ in range(rng.randrange(n)):
                h = mul(s, h)
            lam = mul(centralizer(p, rng), h)
            q = mul(inv(lam), p, lam)
            f = factors(mul(inv(q), s), rng)[0]
            yield p, q, d, f, lam
            yield p, p, d, perm(n), perm(n)
        for width in (2, 3, 4):
            if n % width:
                continue
            p = perm(n, *[list(range(i, i + width)) for i in range(0, n, width)])
            for _ in range(20):
                lam = mul(centralizer(p, rng), s)
                q = mul(inv(lam), p, lam)
                d = factors(mul(inv(p), s), rng)[0]
                f = factors(mul(inv(q), s), rng)[0]
                yield p, q, d, f, lam
    # A nontrivial example with several different cyclic factors.
    p = perm(10, [0, 1], [2, 6], [3, 4, 5], [7, 8, 9])
    yield p, p, perm(10), perm(10), p


def check_colors(p, q, lam, e, full_rank, stats):
    n = len(p)
    g = roots(orbits(p, lam))
    orders = defaultdict(int)
    for c in cycles(p):
        a = g[c[0]]
        orders[a] = gcd(orders[a], len(c))

    # Normal forms in the free product, represented as pairs (factor, exponent).
    def word(*words):
        out = []
        for w in words:
            for a, t in w:
                if out and out[-1][0] == a:
                    t += out.pop()[1]
                if t % orders[a]:
                    out.append((a, t % orders[a]))
        return tuple(out)

    def rev(w):
        return tuple((a, -t) for a, t in reversed(w))

    x = [()]
    for i in range(n):
        x.append(word(x[-1], ((g[i], 1),)))
    assert not x.pop()
    y = x[1:] + x[:1]
    r = inv(lam)
    s = [word(y[r[i]], rev(y[i])) for i in range(n)]
    for i in range(n):
        assert x[p[i]] == x[q[i]] == y[i] == y[e[i]]
        assert s[i] == s[p[i]] == word(x[r[i]], rev(x[i]))
    for a in (lam, mul(lam, e)):
        for c in cycles(a):
            assert not word(*(s[i] for i in c))
    if any(s):
        stats["nonzero color solutions"] += 1
    # Binary rank excludes nontrivial free-product colors only if their
    # abelianization is detected mod two.
    if full_rank:
        for a, order in orders.items():
            if order % 2 == 0:
                assert all(sum(t for b, t in w if b == a) % 2 == 0 for w in s)
    stats["max reduced color length"] = max(
        stats["max reduced color length"], max(map(len, x))
    )


def graph_integrate(edges, bases):
    graph = defaultdict(list)
    for u, v, z in edges:
        graph[u].append((v, z))
        graph[v].append((u, inv(z)))
    y = {}
    for root in bases:
        assert root not in y
        y[root] = ONE
        todo = [root]
        for u in todo:
            for v, z in graph[u]:
                w = mul(y[u], z)
                if v in y:
                    assert y[v] == w
                else:
                    y[v] = w
                    todo.append(v)
    assert set(y) == set(graph)
    return y


def spanning_forest(edges, rng):
    names = {x: x for pair in edges.values() for x in pair}
    slots = list(edges)
    rng.shuffle(slots)
    selected = set()
    for k in slots:
        u, v = edges[k]
        a, b = names[u], names[v]
        if a != b:
            names = {x: a if y == b else y for x, y in names.items()}
            selected.add(k)
    return selected


def check(p, q, d, f, lam, rng, stats):
    n = len(p)
    I = range(n)
    S = clock(n)
    assert prefix(p, S) and prefix(q, S)
    assert prefix(d, mul(inv(p), S)) and prefix(f, mul(inv(q), S))
    assert mul(lam, q) == mul(p, lam)
    pinv = inv(p)
    e = mul(f, inv(d))
    j = mul(inv(e), inv(q), p)
    mu = mul(lam, e)
    nu = mul(mu, j)
    assert nu == mul(pinv, lam, p)
    t = roots(orbits(p, q, e))
    T = sorted(set(t.values()))
    k = count(p)
    assert count(e) + count(j) + 2 * k == 2 * n + 2 * len(T)
    base = roots(cycles(p))
    rows = [[1 + base[i] for i in c] for a in (lam, mu) for c in cycles(a)]
    full_rank = rank(rows) == k
    stats["inputs"] += 1
    check_colors(p, q, lam, e, full_rank, stats)

    # Darts 2i and 2i+1 represent d_i and u_i at their initial vertex.
    # Add 2n at the terminal vertex. Follow the actual cycles of the rotation.
    rotation = [None] * (4 * n)
    flip = tuple((a + 2 * n) % (4 * n) for a in range(4 * n))
    for i in I:
        rotation[2 * i + 1 + 2 * n] = 2 * i
        rotation[2 * i] = 2 * e[i] + 1 + 2 * n
        rotation[2 * i + 2 * n] = 2 * p[i] + 1
        rotation[2 * p[i] + 1] = 2 * j[i] + 2 * n
    faces = mul(tuple(rotation), flip)
    assert count(faces) == 2 * k
    for i in I:
        assert faces[2 * i] == 2 * p[i] + 1
        assert faces[2 * p[i] + 1] == 2 * p[i]
        u = 2 * i + 1 + 2 * n
        assert faces[u] == 2 * j[pinv[i]] + 2 * n
        assert faces[faces[u]] == 2 * inv(q)[i] + 1 + 2 * n
    F = roots(orbits(lam, e))
    H = roots(orbits(mu, j))
    if not (
        all(t[lam[i]] == t[i] for i in I)
        and count(lam) + count(mu) + count(e) == n + 2 * len(set(F.values()))
        and count(mu) + count(nu) + count(j) == n + 2 * len(set(H.values()))
    ):
        assert not full_rank
        return
    stats["numerical checks passed"] += 1
    uroot, droot = roots(cycles(lam)), roots(cycles(mu))
    edges = {}
    key = []
    for i in I:
        a, b = (0, droot[i]), (1, uroot[i])
        key.append((a, b))
        for z, pair in [
            (a, (F[i], n + H[i])),
            (b, (n + H[pinv[i]], F[i])),
        ]:
            assert edges.setdefault(z, pair) == pair
    tree = spanning_forest(edges, rng)
    rest = sorted(set(edges) - tree)
    assert len(rest) == k
    labels = {item: i + 1 for i, item in enumerate(rest)}
    transpose = [
        [labels[z] for i in c for z in (key[i][0], key[p[i]][1]) if z in labels]
        for c in cycles(p)
    ]
    assert rank(rows) == rank(transpose)
    if k > 4 or n > 8:
        return

    # Enumerate S3 assignments independently on both presentations.
    primary = set()
    for values in product(S3, repeat=k):
        z = dict(zip(sorted(set(base.values())), values))
        s = tuple(z[base[i]] for i in I)
        if valid(lam, s) and valid(mu, s):
            primary.add(s)
    stats["S3 comparisons"] += 1
    if len(primary) > 1:
        stats["nontrivial S3 comparisons"] += 1
    seen = set()
    a, b = roots(cycles(e)), roots(cycles(j))
    for values in product(S3, repeat=k):
        z = dict.fromkeys(tree, ONE)
        z.update(zip(rest, values))
        ds = [z[key[i][0]] for i in I]
        us = [z[key[i][1]] for i in I]
        if not valid(p, [mul(ds[pinv[i]], us[i]) for i in I]):
            continue
        assert valid(q, [mul(ds[inv(e)[inv(q)[i]]], us[i]) for i in I])
        lifted = [(a[i], n + b[i], ds[i]) for i in I]
        lifted.extend((n + b[pinv[i]], a[i], us[i]) for i in I)
        y = graph_integrate(lifted, [a[i] for i in T])
        s = tuple(mul(y[a[inv(lam)[i]]], inv(y[a[i]])) for i in I)
        assert s in primary and s not in seen
        seen.add(s)
        for i in I:
            assert s[i] == mul(y[n + b[inv(mu)[i]]], inv(y[n + b[i]]))
        # Reverse integration in both lists. Normalize by the chosen roots
        # and the forest edges, which fix right factors at the two shores.
        l = graph_integrate(
            [(i, w[i], s[i]) for w in (lam, mu) for i in I], sorted(set(F.values()))
        )
        r = graph_integrate(
            [(i, w[i], s[i]) for w in (mu, nu) for i in I], sorted(set(H.values()))
        )
        y0 = [inv(l[lam[i]]) for i in I]
        y1 = [inv(r[mu[i]]) for i in I]
        mult = {F[i]: inv(y0[i]) for i in T}
        while len(mult) < len(set(F.values())) + len(set(H.values())):
            old = len(mult)
            for z0 in tree:
                left, right = edges[z0]
                color, i = z0
                v = (
                    mul(inv(y0[i]), y1[i])
                    if color == 0
                    else mul(inv(y1[pinv[i]]), y0[i])
                )
                if left in mult:
                    mult[right] = mul(inv(v), mult[left])
                if right in mult:
                    mult[left] = mul(v, mult[right])
            assert len(mult) > old
        assert all(mul(y0[i], mult[F[i]]) == y[a[i]] for i in I)
        assert all(mul(y1[i], mult[n + H[i]]) == y[n + b[i]] for i in I)
    assert seen == primary


def main():
    rng = Random(405301)
    stats = Counter()
    for args in examples(rng):
        check(*args, rng, stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
