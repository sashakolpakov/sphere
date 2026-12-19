"""Exact checks for cuts and flows of the two cubic actions."""

from fractions import Fraction
from itertools import product


def compose(p, q):
    return tuple(p[i] for i in q)


def inverse(p):
    a = [None] * len(p)
    for i, j in enumerate(p):
        a[j] = i
    return tuple(a)


def labels(p):
    a = [None] * len(p)
    k = 0
    for i in range(len(p)):
        if a[i] is not None:
            continue
        while a[i] is None:
            a[i] = k
            i = p[i]
        k += 1
    return a, k


def transpose(a):
    return [list(row) for row in zip(*a)]


def multiply(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def determinant(a):
    if not a:
        return 1
    return sum(
        (-1) ** i * x * determinant([r[:i] + r[i + 1 :] for r in a[1:]])
        for i, x in enumerate(a[0])
        if x
    )


def incidence(edges, n):
    return [[(a == i) - (b == i) for i in range(n)] for a, b in edges]


def partitions(n, a=(0,)):
    if len(a) == n:
        yield a
        return
    for i in range(max(a) + 2):
        yield from partitions(n, a + (i,))


def check_partitions(d, c1, c2, z, v):
    def cost(edges, f):
        return sum(f[i] != f[j] for i, j in edges)

    exceptional = {i for i in range(v) if z.count(i) > 3}
    excess = sum(i in exceptional for i in z)
    neighbours = [{i} for i in range(v)]
    for i, j in d:
        neighbours[i].add(j)
        neighbours[j].add(i)
    for f in partitions(v):
        live = []
        for edge, x, y in zip(d, c1, c2):
            i, j = edge
            if i in exceptional or j in exceptional:
                continue
            if f[x[0]] == f[x[1]] and f[y[0]] == f[y[1]]:
                live.append(edge)
                assert {f[t] for t in neighbours[i]} == {f[t] for t in neighbours[j]}
        both = cost(c1, f) + cost(c2, f)
        assert len(d) - len(live) <= excess + both
        assert both <= 6 * cost(d, f)
        components = list(range(v))
        for i, j in live:
            components = [
                components[j] if x == components[i] else x for x in components
            ]
        assert max(components.count(t) for t in components) <= 4 * max(
            f.count(t) for t in f
        )
    if excess:
        return
    for f in product(range(3), repeat=v):
        g = [max(f[t] for t in near) for near in neighbours]

        def energy(edges, x):
            return sum((x[i] - x[j]) ** 2 for i, j in edges)

        assert energy(d, g) <= energy(c1 + c2, f) <= 18 * energy(d, f)


def check(j, z):
    n = len(z)
    sites = range(n)
    assert inverse(j) == j
    k = compose(z, j)
    ki = inverse(k)
    y = compose(compose(k, k), compose(inverse(z), ki))
    assert inverse(y) == y
    w = compose(y, z)
    a = compose(inverse(w), compose(y, w))
    s = compose(j, z)
    assert compose(s, j) == compose(a, s)
    assert compose(w, j) == compose(k, compose(z, ki))
    assert compose(w, a) == z
    reached = {0}
    for _ in sites:
        reached |= {p[i] for p in (y, z) for i in reached}
    assert len(reached) == n
    wc, u = labels(w)
    zc, v = labels(z)
    pairs = [(i, j[i]) for i in sites if i < j[i]]
    m = len(pairs)
    assert u + v == m + 2
    raw = transpose(incidence(pairs, n))
    h = multiply(transpose(raw), [raw[z[i]] for i in sites])
    q = [[(i == l) - h[i][l] for l in range(m)] for i in range(m)]
    qt = transpose(q)
    t = [[(l == i) + (l == k[i]) - (l == z[i]) for l in sites] for i in sites]
    assert determinant(t) == determinant(q)
    assert abs(determinant(q)) == 1

    def edges(c, p=sites):
        return [(c[p[i]], c[p[l]]) for i, l in pairs]

    bj = incidence(edges(wc), u)
    ba = incidence(edges(wc, s), u)
    d = incidence(edges(zc), v)
    cj = incidence(edges(zc, ki), v)
    ca = incidence(edges(zc, s), v)
    e = multiply(q, bj)
    assert e == multiply(qt, ba)
    assert cj == multiply(qt, d)
    assert ca == multiply(q, d)
    for cut, flow in ((bj, cj), (ba, ca), (d, e)):
        assert not any(any(row) for row in multiply(transpose(cut), flow))
        assert (
            determinant(multiply(transpose([x[1:] for x in cut]), [x[1:] for x in cut]))
            > 0
        )
    if all(zc.count(i) in (1, 3) for i in range(v)):
        gram = multiply(transpose(d), d)
        lap = [
            [4 * (i == l) - Fraction(3 * gram[i][l], zc.count(i)) for l in range(v)]
            for i in range(v)
        ]
        assert multiply(d, lap) == [
            [x + y for x, y in zip(r, t)] for r, t in zip(cj, ca)
        ]
    check_partitions(edges(zc), edges(zc, ki), edges(zc, s), zc, v)
    return q


if __name__ == "__main__":
    q = check((2, 3, 0, 1, 4), (1, 4, 3, 2, 0))
    assert q == [[1, -2], [-1, 1]]
    assert multiply(transpose(q), [[0, 1], [-1, 3]]) == q
    check((2, 3, 0, 1, 4), (1, 0, 4, 2, 3))
    check((6, 3, 5, 1, 7, 2, 0, 4), (1, 2, 0, 4, 5, 3, 6, 7))
    check((5, 7, 6, 4, 3, 0, 2, 1), (0, 3, 5, 4, 2, 1, 6, 7))
    check((0, 1, 3, 2), (2, 3, 1, 0))
    print("Verified cut and flow identities, partition bounds and spectral example.")
