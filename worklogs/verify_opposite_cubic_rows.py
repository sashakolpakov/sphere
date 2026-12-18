"""Trace the cubic reduction, including the seam and an integral group example."""

from random import Random

from verify_imprimitive_quartic_factors import clock, planar
from verify_opposite_quartic_conjugations import chain, check, reduced
from verify_quartic_rail_equation import inv


def cubic(p, q, k, example=False):
    n = len(p)
    identity = list(range(n))
    o = n - 1
    t = chain(inv(q), p)
    h = chain(inv(q), inv(k), q)
    u = chain(inv(t), h)
    v = chain(inv(t), k)
    b = chain(p, v, inv(p))
    d = chain(inv(p), u, p)
    assert chain(b, d) == t
    assert chain(p, p, p) == chain(q, q, q) == identity
    iq = chain(inv(k), q)
    cut = k[q[o]]
    rows = {}
    for r in identity:
        i = k[q[r]]
        assert p[b[r]] == i
        j = iq[i]
        assert [p[i], p[p[i]], j, q[j]] == [inv(p)[b[r]], b[r], inv(p)[t[r]], r]
        if r != o:
            rows[i] = [p[i] + 1, p[p[i]] + 1, -q[j] - 1, -j - 1]
    assert cut not in rows
    if example:
        assert t == clock(n) and planar(u) and planar(v)
        assert chain(u, d, v, inv(d)) == [4, 0, 6, 5, 2, 1, 3]
        assert check(p, u)[1] == v
        assert k[k[o]] == q[o] or k[o] == q[o]
        assert cut == 5
        values = [1, 2, 3, 4, 5, 6, 0]

        def word(i):
            return reduced(
                (1 if z > 0 else -1) * values[abs(z) - 1]
                for z in rows[i]
                if values[abs(z) - 1]
            )

        assert word(2) == (6, -2, -6)
        values[1] = 0
        assert word(6) == (6,)
        values[5] = 0
        assert word(3) == (1, -5)
        values[4] = 1
        assert word(4) == (1, 1, -4, -1)
        values[3] = 1
        assert word(0) == (-1,)
        values = [0, 0, 3, 0, 0, 0, 0]
        assert word(1) == (-3,)


if __name__ == "__main__":
    cubic([1, 3, 6, 0, 4, 2, 5], [0, 2, 5, 6, 3, 1, 4], [0, 1, 2, 3, 5, 6, 4], True)
    rng = Random(20261218)

    def triples(n):
        p = list(range(n))
        x = rng.sample(p, n)
        for i in range(2, n, 3):
            a, b, c = x[i - 2 : i + 1]
            p[a], p[b], p[c] = b, c, a
        return p

    for n in range(1, 64):
        for _ in range(10):
            cubic(triples(n), triples(n), rng.sample(range(n), n))
    print("Verified the seven-copy group and 630 free-word identities.")
