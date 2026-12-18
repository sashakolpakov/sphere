"""Verify the free substitutions on the doubled path and every old relation."""

from random import Random

from verify_odd_path_universal import normalize
from verify_schreier_fibre_forests import ct, cycles, model, reduce_word, reverse


def noncrossing(order, rng):
    v = list(range(len(order)))
    order = order[:]
    while len(order) > 1:
        j = rng.randrange(len(order))
        i = order.pop(j)
        k = order.pop(j % len(order))
        v[i], v[k] = k, i
    return v


def choose(g, rng):
    m = 4 * g + 1
    a = [0] + [i + 1 if i % 2 else i - 1 for i in range(1, m)]
    u = [i ^ 1 for i in range(m - 1)] + [m - 1]
    while True:
        edges = rng.sample(range(2 * g), 2 * g)
        b = list(range(m))
        c = [()] * m
        for j, (h, k) in enumerate(zip(edges[::2], edges[1::2]), 1):
            flip = rng.randrange(2)
            for d in (0, 1):
                i, l = 2 * h + d, 2 * k + (d ^ flip)
                b[i], b[l] = l, i
                c[i], c[l] = (j,), (-j,)
        if ct(a, b) == 1:
            break
    order = next(cycles([u[i] for i in a]))
    assert len(order) == m
    v = noncrossing(order, rng)
    return a, u, b, v, c


def test(g, rng):
    a, u, b, v, c = choose(g, rng)
    m = len(a)
    p = [None] * m
    p[0] = ()
    for i in next(cycles([a[b[j]] for j in range(m)])):
        p[b[i]] = reduce_word(c[i], p[i])
        p[a[b[i]]] = p[b[i]]
    assert p[0] == ()
    x = [b[j] for j in u]
    y = [b[v[j]] for j in b]
    l = [reduce_word(reverse(p[i]), p[u[i]]) for i in range(m)]
    assert all(l[i] == l[b[i]] == reverse(l[x[i]]) for i in range(m))
    t = [None] * m
    t[0] = ()
    for i in next(cycles([a[u[j]] for j in range(m)])):
        t[u[i]] = reduce_word(t[i], l[i])
        t[a[u[i]]] = t[u[i]]
    assert p == t
    assert all(reduce_word(p[b[i]], reverse(p[i])) == c[i] for i in range(m))
    ys = [reduce_word(reverse(p[b[i]]), p[b[y[i]]]) for i in range(m)]
    for i in range(m):
        assert ys[i] == reduce_word(reverse(p[i]), reverse(c[i]), c[y[i]], p[y[i]])
    values = (
        [()]
        + [l[i] for i in range(m) if i < x[i]]
        + [ys[i] for i in range(m) if i < y[i]]
    )
    r, rows = model(a, b, x, y)
    assert ct(r) == 2 * g + 1
    short = [() for _ in range(2 * g + 1)] + [
        reduce_word(reverse(c[i]), c[y[i]]) for i in range(m) if i < y[i]
    ]
    for j, row in enumerate(rows):

        def evaluate(array, word):
            return normalize(
                sum((array[t] if t > 0 else reverse(array[-t]) for t in word), ())
            )

        direct = evaluate(values, row)
        if j < g + 2 * g + 1:
            assert direct == ()
        else:
            assert direct == evaluate(short, row)


if __name__ == "__main__":
    rng = Random(1152)
    for g in (1, 2, 3, 4, 8, 15):
        for _ in range(50):
            test(g, rng)
    print("Free changes of basis and all cyclic relators agree on 300 inputs.")
