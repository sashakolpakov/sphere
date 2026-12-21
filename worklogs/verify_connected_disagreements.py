"""Check order conjugation, disagreement graphs and the bridge criterion."""

from itertools import combinations, permutations
from random import Random

from verify_residue_complements import cycles, from_cycles, inv
from verify_simultaneous_forest import comp, orbits, plane, rank, rows


def charts(s, t):
    k = len(s)
    a = from_cycles([tuple(range(4 * i, 4 * i + 4)) for i in range(k)])
    c = from_cycles(
        [(4 * i + 1, 4 * s[i]) for i in range(k)]
        + [(4 * i + 2, 4 * i + 3) for i in range(k)]
    )
    d = from_cycles(
        [(4 * i, 4 * i + 1) for i in range(k)]
        + [(4 * i + 3, 4 * t[i] + 2) for i in range(k)]
    )
    return a, comp(a, d), c


def action(s, p):
    prev = inv(s)
    u = lambda i: (4 * i, 4 * i + 2, 4 * i + 3, 4 * prev[i] + 1)
    h = [-1] * (4 * len(s))
    for i, j in enumerate(p):
        for x, y in zip(u(i), u(j), strict=True):
            h[x] = y
    return tuple(h)


def support_graph(a, b, c):
    g = [{j} for j in c]
    for f in cycles(comp(inv(a), b)):
        assert len(f) == 2
        z = set(f) | {a[i] for i in f}
        for i in z:
            g[i].update(z)
    return g


def connected(g, x, y):
    left = {i for i in range(len(x)) if x[i] != y[i]}
    stack = [left.pop()]
    while stack:
        for v in g[stack.pop()]:
            if v in left:
                stack.append(v)
                left.remove(v)
    assert not left


def orders(d):
    # Euler circuit of the complete digraph with both orientations.
    arcs = [[j for j in range(d) if i != j] for i in range(d)]
    stack = [0]
    visits = [0] * d
    tour = []
    w = d - 1
    while stack:
        v = stack[-1]
        if arcs[v]:
            stack.append(arcs[v].pop())
        else:
            stack.pop()
            if stack:
                tour.append(w * v + visits[v])
                visits[v] += 1
    s = from_cycles([tuple(tour)])
    assert {(i // w, j // w) for i, j in enumerate(s)} == {
        (i, j) for i in range(d) for j in range(d) if i != j
    }
    t = from_cycles([tuple(range(d * w))])
    return s, t


def checks(d):
    s, t = orders(d)
    k = len(t)
    a, b, c = charts(s, t)
    family = {}
    seen = set()
    for tail in permutations(range(1, d)):
        p = tuple(i * (d - 1) + r for i in (0, *tail) for r in range(d - 1))
        h = action(s, p)
        assert h[0] == 0 and comp(h, c) == comp(c, h)
        bh = comp(inv(h), comp(b, h))
        assert bh == charts(s, comp(inv(p), comp(t, p)))[1] and bh not in seen
        seen.add(bh)
        for x, y in combinations((a, bh, c), 2):
            assert plane(x, y) and len(set(orbits(x, y))) == 1
        bank = rows(a) + rows(bh) + rows(c)
        assert len(bank) == 4 * k + 2 and len(bank) - rank(bank) - 2 == k - 1
        family[h] = support_graph(a, bh, c)
    fixed = family[tuple(range(4 * k))]
    for x, y in permutations(family, 2):
        connected(family[x], x, y)
        connected(fixed, inv(x), inv(y))
    return len(family)


def bridge_check(a, b, c):
    mats = rows(a) + rows(b) + rows(c)
    assert len(mats) - rank(mats) == 2
    for rot in (a, b):
        assert plane(rot, c) and len(set(orbits(rot, c))) == 1
    keep = list(c)
    count = 0
    for i, j in cycles(c):
        cut = list(c)
        cut[i], cut[j] = i, j
        if len(set(orbits(b, cut))) > 1:
            keep[i], keep[j] = i, j
            count += 1
    assert len(set(orbits(a, keep))) == 1
    return count


def bridges():
    from verify_stopping_h import linear, wheel

    rng = Random(545)
    for k in range(3, 11):
        for chart in (wheel, linear):
            a, b, c = chart(k)
            assert bridge_check(a, b, c) == bridge_check(b, a, c) == 0
        n = 2 * k
        c = tuple(i ^ 1 for i in range(n))
        r = list(range(k))
        rng.shuffle(r)
        for l in range(k + 1):

            def rot(leaves, size=n):
                z = {2 * i + 1 for i in leaves}
                return from_cycles(
                    [(i,) for i in sorted(z)]
                    + [tuple(i for i in range(size) if i not in z)]
                )

            a, b = rot(r[l:]), rot(r[:l])
            assert bridge_check(a, b, c) == l
            assert bridge_check(b, a, c) == k - l


if __name__ == "__main__":
    bridges()
    print("Bridge tests passed. Alignments checked:", [checks(d) for d in range(2, 7)])
