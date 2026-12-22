"""The seven-letter comparison for arbitrary X, using free noncommuting words."""

from random import Random

from verify_full_seven_cube import (
    arrow_count,
    inv,
    inverse,
    length,
    mul,
    orbits,
    product,
)


def check(x, a, h):
    m = len(x)
    n = 11 * m
    t = mul(x, x, x, h)
    lam = mul(x, x)
    v = mul(inv(lam), a, t, inv(a), lam)
    c = list(range(n))
    w = []
    back = inv(x)
    for i in range(m):
        c[11 * i] = 11 * a[i]
        c[11 * a[i] + 2] = 11 * h[i] + 8
        c[11 * i + 8] = 11 * i + 2
        for j in range(11):
            w.append(11 * (back[i] if j < 7 else lam[i]) + (j + 4) % 11)
    d = mul(w, w, c, w)
    labels = {i: (i, 0) for i in range(n) if i % 11 in (0, 2, 8)}
    for start in list(labels):
        steps, target = arrow_count(start, v)
        j = start
        for s in range(1, steps):
            j = d[j]
            assert j not in labels and c[j] == j
            labels[j] = (start, s)
        assert d[j] == target
    assert len(labels) == n
    assert orbits(c, d) == orbits(h, a, v)
    assert length(c) == 8 * m + length(a) + length(mul(h, inv(a)))
    assert length(d) == m + length(v)
    assert length(mul(c, d)) == length(mul(h, v))
    named = {labels[i]: labels[w[i]] for i in range(n)}
    for i in range(m):
        u = (11 * i, 0)
        for _ in range(11):
            u = named[u]
        assert u == (11 * x[i], 0)
    check_words(x, a, t, c, w)
    return v


def check_words(x, a, t, c, w):
    m = len(x)
    e = inv(x)
    name = [(i + 1,) for i in range(m)]
    r = [product(name[i], name[x[i]]) for i in range(m)]
    v = [inverse(name[x[i]]) for i in range(m)]
    u = [r[a[i]] for i in range(m)]
    p = [product(inverse(v[i]), inverse(u[i])) for i in range(m)]
    z = [None] * len(w)
    for i, k in enumerate(x):
        row = (
            u[i],
            v[i],
            v[e[i]],
            r[i],
            p[k],
            product(inverse(p[k]), inverse(r[i])),
            r[i],
            p[k],
            u[k],
            v[k],
            p[k],
        )
        j = 11 * i
        for h, s in enumerate(row):
            assert z[j] is None
            z[j] = s
            if h == 2:
                assert j == 11 * e[e[i]] + 8
            if h == 6:
                assert j == 11 * i + 2
            j = w[j]
        assert j == 11 * k
    assert all(inverse(z[w[11 * e[i]]]) == name[i] for i in range(m))
    occ = inv(a)
    for j, y in enumerate(z):
        word = product(y, z[w[c[j]]], z[w[w[c[j]]]])
        if j % 11 != 2:
            assert not word
        else:
            i = occ[j // 11]
            l = t[i]
            assert word == product(r[a[i]], name[e[l]], r[l], inverse(r[a[l]]))


if __name__ == "__main__":
    rng = Random(918)
    for m in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 21, 39, 97, 128):
        identity = tuple(range(m))
        for x in [
            identity,
            tuple((i + 1) % m for i in range(m)),
            tuple(
                (i // 3) * 3 + (i + 1) % 3 if i // 3 < m // 3 else i for i in range(m)
            ),
            *(tuple(rng.sample(range(m), m)) for _ in range(4)),
        ]:
            a, h = (tuple(rng.sample(range(m), m)) for _ in range(2))
            check(x, a, h)
        print("seven-letter step check", m, 11 * m)
