"""Check the 11m lift and both word changes with free, noncommuting symbols."""

from random import Random

from verify_both_cubic_twists import inverse, product
from verify_one_extra_return import orbits
from verify_residue_complements import cycles, inv, mul


def length(p):
    return len(cycles(p))


def arrow_count(j, v):
    i, d = divmod(j, 11)
    if d == 0:
        return 2, 11 * i + 2
    if d == 2:
        return 4, 11 * i
    assert d == 8
    return 5, 11 * v[i] + 8


def power(word, k):
    return product(*([word] * k if k >= 0 else [inverse(word)] * (-k)))


def check_words(m, r, w, c, a, t):
    n = 11 * m
    X = [(i - r) % m for i in range(m)]
    xx = [(i + 1,) for i in range(m)]
    h = product(*(xx[(-i * r) % m] for i in range(m)))
    b = [None] * m
    b[0] = ()
    i = 0
    for _ in range(m):
        turns, j = divmod(i - r, m)
        y = product(power(h, -3 * turns - 1), b[i], xx[i])
        if b[j] is not None:
            assert j == 0 and b[j] == y
        b[j] = y
        i = j
    assert i == 0 and None not in b

    def beta(i):
        turns, j = divmod(i, m)
        return product(power(h, 3 * turns), b[j])

    v = [product(inverse(beta(i + r + 1)), h, beta(i)) for i in range(m)]
    rx = [product(xx[i], xx[X[i]]) for i in range(m)]
    assert all(inverse(v[i]) == rx[i] for i in range(m))
    p = [product(xx[(i + r) % m], rx[i]) for i in range(m)]
    for i in range(m):
        assert p[i] == product(inverse(beta(i + r)), beta(i + r + 1))

    alpha = [product(inverse(h), beta(i + r + 1), v[a[i]]) for i in range(m)]
    values = []
    for i in range(m):
        values.extend([alpha[i], beta(i), beta(i), *[beta(i + 1)] * 6])
        turns, j = divmod(i + 1, m)
        values.extend([product(power(h, 3 * turns), alpha[j])] * 2)
    assert len(values) == n

    def g(k):
        turns, j = divmod(k, n)
        return product(power(h, 3 * turns), values[j])

    z = [product(inverse(g(j)), inverse(h), g(j + w)) for j in range(n)]
    old = [product(z[j], z[(c[j] + w) % n], z[(c[j] + 2 * w) % n]) for j in range(n)]
    for j in range(n):
        if j % 11 != 2:
            assert old[j] == ()
    for i in range(m):
        assert old[11 * a[i] + 2] == product(rx[a[i]], p[t[i]], inverse(rx[a[t[i]]]))

    # Integrate the recovered z again, with g0 normalized independently.
    f = [()]
    for i in range(n):
        f.append(product(f[-1], z[(i * w) % n]))
    h0 = f[-1]
    assert h0 == product(inverse(alpha[0]), h, alpha[0])

    def recovered(i):
        turns, j = divmod(3 * (11 * i + 2), n)
        return product(power(h0, turns), f[j])

    for i in range(m):
        assert xx[i] == product(inverse(recovered(i)), h0, recovered(i - r))


def check(m, a, h):
    n = 11 * m
    r = (m - 1) // 3
    assert 3 * r + 1 == m
    w = 11 * r + 4
    x = tuple((i - r) % m for i in range(m))
    t = mul(x, x, x, h)
    lam = mul(x, x)
    v = mul(inv(lam), a, t, inv(a), lam)
    assert mul(lam, v, inv(lam), a) == mul(a, x, x, x, h)
    c = list(range(n))
    for i in range(m):
        c[11 * i] = 11 * a[i]
        c[11 * a[i] + 2] = 11 * h[i] + 8
        c[11 * i + 8] = 11 * i + 2
    W = tuple((i + w) % n for i in range(n))
    d = mul(W, W, c, W)
    active = [i for i in range(n) if i % 11 in (0, 2, 8)]
    labels = {i: (i, 0) for i in active}
    for i in active:
        steps, target = arrow_count(i, v)
        k = i
        for step in range(1, steps):
            k = d[k]
            assert k not in labels and c[k] == k
            labels[k] = (i, step)
        assert d[k] == target
    assert len(labels) == n

    # Use only the path names to recover X from the normalized W.
    normalized = {labels[i]: labels[W[i]] for i in range(n)}
    for i in range(m):
        u = (11 * i, 0)
        for _ in range(33):
            u = normalized[u]
        assert u == (11 * ((i + 1) % m), 0)
    assert orbits(c, d) == orbits(h, a, v)
    assert length(c) == 8 * m + length(a) + length(mul(h, inv(a)))
    assert length(d) == m + length(v)
    assert length(mul(c, d)) == length(mul(h, v))
    if m <= 25:
        check_words(m, r, w, c, a, t)
    return v


def main():
    rng = Random(522)
    for m in (1, 4, 7, 10, 13, 16, 19, 25, 52, 103):
        identity = tuple(range(m))
        # T=id leaves the positive consecutive triples on a full X.
        assert check(m, identity, tuple((i - 1) % m for i in range(m))) == identity
        for _ in range(4):
            check(m, *(tuple(rng.sample(range(m), m)) for _ in range(2)))
        print("full-cycle seven-letter words", m, "image degree", 11 * m)


if __name__ == "__main__":
    main()
