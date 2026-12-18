"""Check each free row after the seven-residue substitutions and the remaining clock."""

from random import Random

from verify_imprimitive_quartic_factors import clock, lift, planar
from verify_opposite_quartic_conjugations import chain, reduced
from verify_quartic_rail_equation import inv
from verify_schreier_fibre_forests import ct


def check(a, c, j, example=False):
    m = len(a)
    e = m - 1
    base = list(range(m))
    assert c[e] == e
    ia, ic, ij = inv(a), inv(c), inv(j)
    ell = chain(c, ia)
    t = lift(clock(7), [base] * 6 + [ell])
    q = lift([0, 2, 5, 6, 3, 1, 4], [a] + [c] * 6)
    p = chain(q, t)
    k = lift([0, 1, 2, 3, 5, 6, 4], [j] + [base] * 6)
    h = chain(inv(q), inv(k), q)
    assert chain(p, p, p) == chain(q, q, q) == list(range(7 * m))
    assert h == lift([0, 3, 2, 4, 1, 5, 6], [chain(ia, ij, a)] + [base] * 6)
    u, v = chain(inv(t), h), chain(inv(t), k)
    d = chain(inv(p), u, p)
    z = chain(u, d, v, inv(d))
    ret = chain(a, c, ia, ij, ia, j, a, ic, a, j, a, c, ia, ij, a)
    assert chain(*([z] * 7))[::7] == [7 * w for w in ret]
    if example:
        assert ell == clock(m)
        assert ct(z) == 1 and planar(u) and planar(v)

    def value(i):
        g, r = divmod(i, 7)
        if r == 0:
            return (a[g] + 1,)
        if g == e:
            if r in (1, 5, 6):
                return ()
            if r == 2:
                return (m, m)
        return (c[g] + 1,)

    def rev(w):
        return tuple(-i for i in reversed(w))

    missing = k[q[-1]]
    assert missing == 7 * e + 5 and not value(7 * e + 6)
    rows = []
    for i in range(7 * m):
        if i == missing:
            continue
        h0 = inv(k)[i]
        row = value(p[i]) + value(p[p[i]]) + rev(value(q[q[h0]])) + rev(value(q[h0]))
        if i % 7:
            assert not reduced(row)
        else:
            g = i // 7
            small = (() if a[g] == e else (c[a[g]] + 1,)) + (
                ic[a[g]] + 1,
                -ij[g] - 1,
                -ia[ij[g]] - 1,
            )
            assert reduced(row) == reduced(small)
            rows.append(small)
    return rows


if __name__ == "__main__":
    assert check(
        [6, 1, 3, 5, 0, 2, 4], [1, 3, 5, 0, 2, 4, 6], [2, 1, 5, 3, 4, 0, 6], True
    ) == [
        (7, -6, -4),
        (4, 1, -2, -2),
        (1, 2, -1, -5),
        (5, 3, -4, -3),
        (2, 4, -5, -7),
        (6, 5, -3, -6),
        (3, 6, -7, -1),
    ]
    rng = Random(20261218)

    def cubic(n):
        p = list(range(n))
        x = rng.sample(p, n)
        for i in range(2, n, 3):
            a, b, c = x[i - 2 : i + 1]
            p[a], p[b], p[c] = b, c, a
        return p

    for n in range(1, 26):
        for _ in range(8):
            check(cubic(n), cubic(n - 1) + [n - 1], rng.sample(range(n), n))
    print("Verified a passing lift and 200 free substitutions.")
