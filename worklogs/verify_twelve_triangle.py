"""Check the closed triangle-group substitution for arbitrary X,Y."""

from random import Random

from verify_alternating_register_layers import reduce_word
from verify_higher_roots import cycles, inv, mul, orbits, perm, size
from verify_positive_isometry import doubled


def check(x, y):
    m = len(x)
    ids = tuple(range(m))
    pairs = []
    six = []

    def site(a, j):
        return m * a + j

    for j in ids:
        pairs.extend(
            [
                (site(4, j), site(5, j)),
                (site(6, j), site(7, j)),
                (site(9, j), site(3, x[j])),
                (site(10, j), site(2, x[j])),
                (site(11, j), site(1, y[j])),
            ]
        )
        for r in (0, 2):
            six.append(
                tuple(site(s, j) for s in (r, r + 4, r + 8, r + 1, r + 5, r + 9))
            )
    t = perm(12 * m, *pairs)
    q = perm(12 * m, *six)
    e = set(range(m)) | set(range(8 * m, 12 * m))
    p = mul(t, inv(q))
    v = mul(inv(q), t, inv(q), inv(q))
    assert all(len(c) == 12 for c in cycles(p))
    assert len(orbits(p, q)) == len(orbits(x, y))
    assert all(len(set(c) & e) <= 1 for c in cycles(t))
    assert size(t) == 7 * m
    f = doubled(q, t, e)
    r = perm(24, (0, 9, 5, 14, 2, 11, 6, 15, 7, 12, 3, 8, 4, 13, 1, 10, 16), (18, 22))
    tr = {
        9: inv(y),
        14: mul(y, x),
        11: x,
        15: inv(x),
        12: y,
        8: mul(x, x),
        13: inv(x),
        18: inv(y),
        22: inv(x),
        20: inv(x),
    }

    def dbl(a, i):
        return 2 * site(a // 2, i) + a % 2

    for a in range(24):
        for i in ids:
            assert f[dbl(a, i)] == dbl(r[a], tr.get(a, ids)[i])
    d = mul(x, y, inv(x))
    z = inv(x)
    assert size(f) == 4 * m + size(z) + size(mul(z, inv(d))) + size(
        mul(z, d, z, inv(d), inv(d))
    )
    names = (ids, mul(y, x), mul(x, x), mul(x, y), ids, ids, ids, ids, y, y, x, x)
    l = perm(12, (4, 5), (6, 7), (9, 3), (10, 2), (11, 1))
    h = perm(12, (4, 10, 6, 8, 9, 7, 11, 5))
    assert size(mul(l, h)) == 4
    for a in range(12):
        for i in ids:
            j = site(a, names[a][i])
            assert t[j] == site(l[a], names[l[a]][i])
            assert v[j] == site(h[a], names[h[a]][i])
    assert sorted(map(len, orbits(t, v, mul(q, q, q)))) == sorted(
        12 * len(c) for c in cycles(mul(z, d))
    )

    def invert(w):
        return [-i for i in reversed(w)]

    vals = [[] for _ in p]
    for i in ids:
        vals[site(0, i)] = [x[i] + 1]
        vals[site(1, i)] = [-x[i] - 1]
        vals[site(2, i)] = [i + 1]
        vals[site(3, i)] = [-i - 1]
    for i in range(4 * m):
        vals[q[i]] = invert(vals[i] + (vals[p[i]] if p[i] not in e else []))
        vals[q[q[i]]] = invert(vals[q[i]])
    for i in range(12 * m):
        rem = reduce_word(vals[i] + (vals[p[i]] if p[i] not in e else []) + vals[q[i]])
        if i // m not in (10, 11):
            assert not rem
        elif i // m == 10:
            k = i % m
            assert rem == reduce_word([k + 1, -x[y[k]] - 1, -x[k] - 1])
        else:
            k = i % m
            assert rem == reduce_word([-k - 1, x[k] + 1, x[y[k]] + 1])


if __name__ == "__main__":
    rng = Random(1236)
    for n in range(1, 32):
        for _ in range(6):
            check(tuple(rng.sample(range(n), n)), tuple(rng.sample(range(n), n)))
    print("186 checks passed.")
