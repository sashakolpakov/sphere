"""Verify separation for arbitrary X, including the group by free words."""

from random import Random

from verify_both_cubic_twists import inverse, product
from verify_one_extra_return import orbits
from verify_residue_complements import cycles, from_cycles, inv, mul


def relators(x, t, a, words):
    ti = inv(t)
    xi = inv(x)
    r = [product(words[i], words[j]) for i, j in enumerate(x)]
    return [
        product(words[xi[i]], r[i], inverse(r[a[i]]), r[a[ti[i]]])
        for i in range(len(x))
    ]


def check_positive(x, h, v):
    w, c, d = inv(x), inv(h), inv(v)
    assert mul(w, w, c, w) == d
    z = [(-x[x[i]] - 1,) for i in range(len(x))]
    for i in range(len(x)):
        old = (i + 1, x[i] + 1, x[x[h[i]]] + 1)
        assert inverse(old) == product(z[h[i]], z[w[i]], z[w[w[i]]])


def check(x, h, a, p):
    m = len(p)
    t = mul(x, x, x, h)
    lam = mul(x, x)
    v = mul(inv(lam), a, t, inv(a), lam)
    if a == tuple(range(m)):
        check_positive(x, h, v)
    d = [1 + p[i] + p[x[i]] + p[lam[i]] for i in range(m)]
    e = [p[i] + p[x[i]] for i in range(m)]
    assert all(0 <= f < b for f, b in zip(e, d))
    n = sum(d)
    assert n == m + 3 * sum(p)

    def lift(permutation):
        return tuple(permutation) + tuple(range(m, n))

    tt = lift(t)
    aa = lift(a)
    xx = list(range(m))
    g = [(i + 1,) for i in range(m)]
    gg = list(g)
    for i in range(m):
        j = i
        period = [g[i], g[x[i]], inverse(product(g[i], g[x[i]]))]
        for k in range(3 * p[i]):
            xx[j] = j = len(xx)
            xx.append(-1)
            gg.append(period[(k + 1) % 3])
        xx[j] = x[i]
    xx = tuple(xx)
    ll = mul(xx, xx)
    dd = mul(xx, ll)
    hh = mul(inv(dd), tt)
    vv = mul(inv(ll), aa, tt, inv(aa), ll)
    names = {}
    for i in range(m):
        k = i
        for j in range(d[i]):
            assert k not in names
            names[k] = (i, j)
            k = dd[k]
        assert k == x[lam[i]]
    assert len(names) == n
    xd = {u: names[xx[k]] for k, u in names.items()}
    assert sorted(sum(1 + 3 * p[i] for i in row) for row in cycles(x)) == sorted(
        map(len, cycles(xx))
    )
    assert orbits(h, a, v) == orbits(hh, aa, vv)
    assert len(cycles(mul(h, inv(a)))) == len(cycles(mul(hh, inv(aa))))
    assert len(cycles(mul(h, v))) == len(cycles(mul(hh, vv)))
    for old, new in ((a, aa), (v, vv)):
        assert len(cycles(new)) == n - m + len(cycles(old))
    sizes = sorted(sum(d[i] for i in row) for row in cycles(h))
    assert sizes == sorted(map(len, cycles(hh)))
    for k, (i, j) in names.items():
        assert names[hh[k]] == ((i, j - 1) if j else (h[i], d[h[i]] - 1))
        assert names[aa[k]] == ((a[i], 0) if not j else (i, j))
        assert names[vv[k]] == ((v[i], e[v[i]]) if j == e[i] else (i, j))
        if j == e[i]:
            assert ll[k] == lam[i]
        if a[i] == i or v[i] == i or e[i]:
            assert aa[k] == k or vv[k] == k
    for i in range(m):
        k = xd[i, 0]
        while k[1]:
            k = xd[k]
        assert k == (x[i], 0)
    assert relators(xx, tt, aa, gg) == relators(x, t, a, g) + [()] * (n - m)
    return sizes


def main():
    rng = Random(790)
    for m in (1, 2, 3, 4, 5, 7, 10, 13, 18, 25, 52, 103):
        ident = tuple(range(m))
        row = tuple(rng.sample(range(m), m))
        for x in (
            ident,
            from_cycles([row]),
            from_cycles([row[i : i + 3] for i in range(0, m, 3)]),
            tuple(rng.sample(range(m), m)),
        ):
            h = tuple(rng.sample(range(m), m))
            a = tuple(rng.sample(range(m), m))
            for p in ([1] * m, [2] * m, [rng.randrange(4) for i in range(m)]):
                check(x, h, a, p)
                check(x, h, ident, p)
        print("verified separation and free-word identities", m)

    # Mixed cycle lengths 3,4 expanded to 17,17.
    x = tuple((i - 2) % 7 for i in range(7))
    h = (2, 3, 4, 5, 0, 6, 1)
    assert check(x, h, tuple(range(7)), [2, 1, 2, 1, 1, 1, 1]) == [17, 17]


if __name__ == "__main__":
    main()
