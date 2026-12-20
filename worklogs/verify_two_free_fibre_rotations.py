"""Check the two rotation tests and the presentation on matched long cycles."""

from random import Random

from verify_modular_edge_phases import count_components, rank
from verify_modular_free_fibre import conjugate, images, lift
from verify_residue_complements import cycles, inv, mul


def charts(x):
    t = [mul(x[i], x[i - 1]) for i in range(3)]
    r = images(x)
    s = [conjugate(inv(t[(i + 1) % 3]), x[(i - 1) % 3]) for i in range(3)]
    return t, r, s


def inverse(r, s, d0):
    d = [d0]
    for i in range(3):
        d.append(mul(inv(r[(i + 1) % 3]), d[i], s[i - 1]))
    assert d.pop() == d0
    b = [conjugate(d[i - 1], s[(i - 2) % 3]) for i in range(3)]
    h = [mul(inv(d[i]), b[i], b[i - 1]) for i in range(3)]
    return b, h


def check_renaming(x, rng):
    t, r, s = charts(x)
    h = tuple(rng.sample(range(len(t[0])), len(t[0])))
    a = [conjugate(h, j) for j in s]
    b, u = inverse(r, a, mul(t[0], inv(h)))
    assert x == b and u == [h] * 3


def long_tree(t, r, s):
    n = len(t[0])
    p = list(range(2 * n))

    def root(i):
        while i != p[i]:
            i = p[i]
        return i

    def join(i, j):
        i, j = root(i), root(j)
        p[i] = j
        return i != j

    for a, d in [(r, 0), (s, n)]:
        for g in a:
            for i, j in enumerate(g):
                join(i + d, j + d)
    assert len({root(i) for i in range(2 * n)}) == count_components(
        *r
    ) + count_components(*s)
    unused = []
    for row in cycles(mul(s[2], s[0], s[1])):
        i = row[0]
        if not join(n + i, t[0][i]):
            unused.append(row)
        for j in row:
            assert root(n + j) == root(t[0][j])
    assert len({root(i) for i in range(2 * n)}) == 1
    return unused


def double(p, marked=()):
    return tuple(2 * j + (b ^ (i in marked)) for i, j in enumerate(p) for b in range(2))


def direct_defect(x):
    n = len(x[0])
    cols = []
    for d in range(3 * n):
        a = [double(z, (d % n,) if i == d // n else ()) for i, z in enumerate(x)]
        vals = []
        for p in [*a, mul(*images(a))]:
            for row in cycles(tuple(i // 2 for i in p[::2])):
                i = 2 * row[0]
                for _ in row:
                    i = p[i]
                vals.append(i % 2)
        cols.append([j + 1 for j, z in enumerate(vals) if z])
    return 2 * n + 1 - rank(cols)


def reduced_defect(r, s, d0, unused):
    cols = []
    for row in unused:
        _, (a, b, c) = inverse(
            [double(g) for g in r], [double(g) for g in s], double(d0, row)
        )
        cols.append(
            [j + 1 for j, (u, v) in enumerate(zip(a + a, b + c, strict=True)) if u != v]
        )
    return len(unused) - rank(cols)


def check_equations(x, t, r, s, unused):
    # All words below are in traversal order with independent long letters.
    n = len(x[0])

    def back(w):
        return tuple(-j for j in w[::-1])

    def read(a, *arrows):
        w = ()
        for p, label in arrows:
            w += label[a]
            a = p[a]
        return a, w

    def reverse(g):
        p, label = g
        return inv(p), [back(label[j]) for j in inv(p)]

    L = [0] * n
    for k, row in enumerate(unused, 1):
        for v in row:
            L[v] = k
    d = [(t[0], [(v,) if v else () for v in L])]
    for i in range(3):
        d.append((t[(i + 1) % 3], [d[i][1][j] for j in s[i - 1]]))
    assert d.pop() == d[0]
    bare = [()] * n
    b = [
        (
            x[i],
            [
                read(a, reverse(d[i - 1]), (s[i - 2], bare), d[i - 1])[1]
                for a in range(n)
            ],
        )
        for i in range(3)
    ]
    c = [
        (
            x[i],
            [
                read(a, d[i - 1], (r[i - 1], bare), reverse(d[i - 1]))[1]
                for a in range(n)
            ],
        )
        for i in range(3)
    ]

    def reduce(w):
        out = []
        for j in w:
            if out and out[-1] == -j:
                out.pop()
            else:
                out.append(j)
        return tuple(out)

    for bank in (b, c):
        for p, label in bank:
            for row in cycles(p):
                assert not reduce(sum((label[i] for i in row), ()))
    h = [
        [read(a, b[i - 1], b[i], reverse(d[i]))[1] for a in range(n)] for i in range(3)
    ]
    eq = {}
    for i in range(3):
        for a in range(n):
            j = x[i - 1][a]
            u = h[i][a]
            v = h[(i + 1) % 3][j]
            assert reduce(b[i - 1][1][a] + v) == reduce(u + c[i - 1][1][a])
            eq[i, a] = reduce(h[(i + 1) % 3][a] + back(u))
            assert len(eq[i, a]) <= 10

    # Delete two independently chosen spanning trees on the relator side.
    graph = []
    for i in range(3):
        for cycle in cycles(x[i - 1]):
            graph.append([(i, a) for a in cycle])
    graph.extend([[(i, a) for i in range(3)] for a in range(n)])
    for edges in graph:
        assert all(
            sum(w.count(k) - w.count(-k) for w in (eq[u] for u in edges)) == 0
            for k in range(1, len(unused) + 1)
        )
    for reverse_edges in [False, True]:
        parts = {j: {j} for j in range(len(graph))}
        chords = []
        for key in sorted(eq, reverse=reverse_edges):
            i, j = [u for u, edges in enumerate(graph) if key in edges]
            if j in parts[i]:
                chords.append(eq[key])
            else:
                merged = parts[i] | parts[j]
                for k in merged:
                    parts[k] = merged
        assert len(chords) == len(unused) and rank(chords) == rank(eq.values())


def test(x, rng):
    if count_components(*x) > 1:
        return (0, 0, 0)
    n = len(x[0])
    check_renaming(x, rng)
    check_renaming([lift(g, rng) for g in x], rng)
    t, r, s = charts(x)
    for i in range(3):
        p = mul(r[(i + 1) % 3], r[i - 1], r[i])
        q = mul(s[i - 1], s[i], s[(i + 1) % 3])
        assert mul(p, t[i]) == mul(t[i], q)
    unused = long_tree(t, r, s)
    f = sum(len(cycles(g)) for g in x) + len(cycles(mul(*r)))
    a, b = count_components(*r), count_components(*s)
    gr, gs = [2 * n + 2 * v - f for v in (a, b)]
    assert min(gr, gs) >= 0 and gr % 2 == gs % 2 == 0
    delta = direct_defect(x)
    assert 2 * delta >= gr + gs
    if gr + gs == 0:
        assert a == b
        assert delta == reduced_defect(r, s, t[0], unused)
        check_equations(x, t, r, s, unused)
    return 1, int(gr + gs == 0), int(a > 1 and delta == 0)


if __name__ == "__main__":
    rng = Random(112871)
    cases = [test([(0, 1, 2), (1, 0, 2), (0, 2, 1)], rng)]
    for n in range(1, 14):
        for _ in range(42):
            x = [tuple(rng.sample(range(n), n)) for j in range(3)]
            cases.append(test(x, rng))
            x[0] = tuple(range(n))
            cases.append(test(x, rng))
    totals = list(map(sum, zip(*cases, strict=True)))
    assert totals[2] > 0
    print(
        "Transitive inputs, double plane equalities, passes with several orbits", totals
    )
