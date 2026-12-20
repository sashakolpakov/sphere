"""Realize an interval matching with all token columns nonzero and distinct."""

from itertools import pairwise
from random import Random

from verify_interval_swap_orbits import full, inverse, mul, queries, sig, verify

INNER = [(2, 5), (3, 8), (0, 6), (4, 7)]
MODES = [1, 1, 0, 1]


def local(p, v, s, u, w):
    return [
        mul(p, w, inverse(u), inverse(v)),
        v,
        mul(inverse(w), v, u, inverse(w), inverse(p)),
        mul(inverse(w), v, s),
        mul(inverse(s), inverse(v), w, inverse(u)),
        u,
        p,
        w,
        mul(inverse(u), inverse(v), w, u, inverse(w), v, s),
    ]


def test_local():
    rows, final = queries(INNER, MODES, 9)
    assert rows == [[3, 4, 5], [4, 2, 6, 7, 8], [0, 1, 5, 8, 4, 2], [2, 0, 7]]
    assert sig(rows, 9) == [12, 4, 14, 1, 7, 5, 2, 10, 6]
    labels = local([1], [2], [3], [4], [5])
    assert sum(map(len, labels)) == 27
    assert all(not mul(*(labels[i] for i in row)) for row in rows)
    assert final == [6, 1, 5, 8, 7, 2, 0, 4, 3]
    assert mul(*(labels[i] for i in final[2:])) == [3]
    assert full([labels[i] + labels[j] for i, j in INNER])


def tree_marks(circle):
    n = len(circle) // 2
    comp = {i: i for i in list(range(1, n + 1)) + list(range(-n, 0))}

    def join(x, y):
        if comp[x] == comp[y]:
            return False
        a, b = comp[x], comp[y]
        for v, val in comp.items():
            if val == a:
                comp[v] = b
        return True

    for i, j in zip(circle, circle[1:] + circle[:1]):
        join(abs(i), -abs(j))
    marks = [k for k, t in enumerate(circle) if join(abs(t), -abs(t))]
    assert len(set(comp.values())) == 1
    return marks


def assemble(original, v, gaps, order, mode):
    n = len(order)
    marks = tree_marks(original)
    fresh = 1000
    g = [[]]
    w = []
    circle = []
    new = []
    keep = []
    for j, (t, x) in enumerate(zip(original, v)):
        if j in marks:
            i = n + 1 + len(new)
            z = [fresh + i]
            new.append(i)
            g[-1] = mul(g[-1], inverse(z))
            circle.extend([i, t, -i])
            keep.append(len(w) + 1)
            w.extend([inverse(x), x, z])
            g.extend([[], [], x])
        else:
            keep.append(len(w))
            circle.append(t)
            w.append(x)
            g.append([])
        if j < len(gaps):
            g[-1] = mul(g[-1], gaps[j])
    g[0] = []
    ends = [(circle.index(i), circle.index(-i)) for i in new + order]
    modes = [0] * len(new) + mode
    a = len(ends)
    assert a <= 2 * n - 1
    assert len(tree_marks(circle)) == 0
    # Build all blocks with no stationary words.
    labels = []
    for j, t in enumerate(circle):
        alpha = [2 * fresh + abs(t)]
        beta = [3 * fresh + abs(t)]
        p = mul([-4 * fresh - j], g[j], inverse(alpha))
        value = mul(alpha, w[j], beta)
        s = mul(inverse(beta), [4 * fresh + j + 1])
        labels.extend(local(p, value, s, [5 * fresh + j], [6 * fresh + j]))
    inside = [(9 * j + l, 9 * j + r) for j in range(2 * a) for l, r in INNER]
    out = inside + [(9 * l + 1, 9 * r + 1) for l, r in ends]
    b = MODES * (2 * a) + modes
    rows, tau = queries(out, b, len(labels))
    assert len(set(sig(rows, len(labels))) - {0}) == len(labels)
    assert verify(out, b, labels) == len(labels)
    source = [9 * j + 1 for j in keep]
    for i, t in enumerate(original):
        assert source[original.index(-t)] == tau[source[i]]
    assert len(labels) + sum(map(len, labels)) <= 90 * len(w) + 27 * (
        sum(map(len, w)) + sum(map(len, g))
    )
    return len(new)


def test(circle, order):
    # Produce valid gap words from the running ordered products.
    live = set()
    x = []
    for t in circle:
        x.append([i for i in order[: order.index(abs(t))] if i in live])
        live.symmetric_difference_update({abs(t)})
    v = [[t] if t > 0 else [] for t in circle]
    gaps = [mul(inverse(x1), x2, inverse(y)) for (x1, x2), y in zip(pairwise(x), v[1:])]
    return assemble(circle, v, gaps, order, [1] * len(order))


def main():
    test_local()
    rng = Random(203145)
    for n in (1, 2, 4, 6):
        p = list(range(1, n + 1))
        # This cyclic incidence graph consists of n double edges.
        assert test(p + [-i for i in p], p) == n - 1
        circle = []
        for i in p:
            circle.insert(rng.randrange(len(circle) + 1), i)
            circle.append(-i)
        rng.shuffle(p)
        test(circle, p)
    # Exercise both interval conventions.
    e = [(0, 4), (2, 5), (1, 3)]
    vals = [[1], [-6], [-1, -4], [4], [1, 6], [6]]
    verify(e, [1, 0, 0], vals)
    assemble([1, 3, 2, -3, -1, -2], vals, [[]] * 5, [1, 2, 3], [1, 0, 0])
    print(
        "Verified all nine words, connected incidences, binary rank and distinct columns."
    )


if __name__ == "__main__":
    main()
