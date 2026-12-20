"""Check the two window operators, three incidence trees and three quotients."""

from fractions import Fraction

from verify_arbitrary_klein_powers import power
from verify_five_directed_returns import parts
from verify_imprimitive_klein_registrations import lift
from verify_klein_fifth_power import read
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, perm


def rank(columns):
    basis = {}
    for col in columns:
        v = [Fraction(x) for x in col]
        for i in range(len(v)):
            x = v[i]
            if not x:
                continue
            if i not in basis:
                basis[i] = [u / x for u in v]
                break
            v = [a - x * b for a, b in zip(v, basis[i], strict=True)]
    return len(basis)


def orbit_count(*args):
    return len(parts(*args))


def quotient(z, *gens):
    blocks = parts(z)
    ix = {x: j for j, blk in enumerate(blocks) for x in blk}
    for g in gens:
        assert mul(z, g) == mul(g, z)
    for comp in parts(*gens):
        assert len({len(blocks[ix[x]]) for x in comp}) == 1
    return [tuple(ix[g[b[0]]] for b in blocks) for g in gens]


def tree(left, right, links):
    a = {x: i for i, s in enumerate(left) for x in s}
    b = {x: i + len(left) for i, s in enumerate(right) for x in s}
    n = len(left) + len(right)
    assert len(links) == n - 1
    edges = []
    for row in links:
        assert len({a[i] for i in row}) == len({b[i] for i in row}) == 1
        edges.append(perm(n, (a[row[0]], b[row[0]])))
    assert orbit_count(*edges) == 1


def check(m, t, f, p, q, r, eps):
    n = len(m)
    a = (p + q) * r + eps
    x = power(m, r)
    l = mul(t, inv(x))
    y = mul(x, f)
    d = power(l, p)
    c = power(y, q)
    z = power(m, a)
    assert mul(d, z) == c and cycles(t) + cycles(f) == n + 1 and cycles(mul(t, f)) == 1
    assert m == mul(power(z, eps), power(x, -(p + q) * eps))
    sub = {1: m, 2: f, 3: t}
    rword = [1] * r
    ll, left = read([1] * a + (inverse(rword) + [3]) * p, sub)
    rr, right = read(([2] + rword) * q, sub)
    assert ll == rr == c
    rows = []
    for u, v in zip(left, right, strict=True):
        w = u + inverse(v)
        rows.append([w.count(i + 1) - w.count(-i - 1) for i in range(n)])
    lwin = [mul(power(l, i), z) for i in range(1, p + 1)]
    qwin = [power(y, i) for i in range(q)]
    gd, gc = [], []
    for j in range(n):
        b = [(i == j) - (inv(t)[i] == j) for i in range(n)]
        fwd = [(f[i] == j) - (i == j) for i in range(n)]
        gd.append([sum(b[w[i]] for w in lwin) for i in range(n)])
        gc.append([sum(fwd[w[i]] for w in qwin) for i in range(n)])
        for i in range(n):
            assert rows[i][j] * -1 + rows[i][inv(m)[j]] == gc[j][i] - gd[j][i]
    assert rank(rows) == n
    h, hp = parts(m, t), parts(x, t)
    j, jp = parts(m, f), parts(x, f)
    e = parts(x, c, d)
    ed, ec = parts(x, d), parts(x, c)
    assert len(e) == orbit_count(m, c) == orbit_count(m, d)
    tree(h, j, e)
    tree(hp, j, ed)
    tree(h, jp, ec)
    assert rank(gd) == n - cycles(t) - len(j) + 1
    assert rank(gc) == n - cycles(f) - len(h) + 1
    assert rank(gd) + rank(gc) - rank(gd + gc) == cycles(m) - len(e)
    if mul(c, x) != mul(x, c):
        assert mul(d, x) != mul(x, d)
        return False
    dl, dt, dx = quotient(d, l, t, x)
    cy, cf, cx = quotient(c, y, f, x)
    xd, xc = quotient(x, d, c)
    assert mul(dl, dx) == dt and mul(cx, cf) == cy
    assert cycles(dx) == cycles(xd) == len(ed)
    assert cycles(cx) == cycles(xc) == len(ec)
    assert cycles(dl) + cycles(dt) + cycles(dx) == len(dl) + 2 * len(hp)
    assert cycles(cy) + cycles(cf) + cycles(cx) == len(cy) + 2 * len(jp)
    assert cycles(mul(inv(xd), xc)) == cycles(m)
    assert len(xd) + 2 * len(e) == len(ed) + len(ec) + cycles(m)
    assert len(ed) + len(ec) == len(hp) + len(jp) + len(e) - 1
    return True


def examples():
    for n in (5, 7, 11):
        s = perm(n, list(range(n)))
        one = perm(n)
        for p, q, r, eps in ((2, 3, 1, -1), (3, 4, 2, 1)):
            assert check(power(s, -p * eps), s, one, p, q, r, eps)
            assert check(power(s, q * eps), one, s, p, q, r, eps)
    # C and D need not commute, and D has three different cycle lengths.
    t = perm(6, (0, 1), (2, 3, 4))
    f = perm(6, (1, 2), (4, 5))
    s = mul(t, f)
    assert cycles(s) == 1 and mul(t, f) != mul(f, t)
    assert check(s, t, f, 5, 5, 6, 1)
    # Shift one arrow to make the product full upstairs. P now acts
    # on seven-sheet fibres and both power returns commute with it.
    d = 7
    shift = perm(d, list(range(d)))
    one = perm(d)
    tt = lift(t, [shift] + [one] * 5)
    ff = lift(f, [one] * 6)
    x = lift(perm(6), [power(shift, -5)] * 6)
    c = power(mul(x, ff), 5)
    dd = power(mul(tt, inv(x)), 5)
    m = mul(inv(dd), c, power(x, -10))
    assert power(m, 6) == x
    assert mul(c, dd) != mul(dd, c)
    assert check(m, tt, ff, 5, 5, 6, 1)
    # Noncommuting mixed central return from the projected circuit note.
    n = 36
    y = perm(
        n,
        (0, 16, 8, 18, 34, 26),
        (1, 5, 15, 19, 23, 33),
        (2, 12, 4, 20, 30, 22),
        (3, 31, 11, 21, 13, 29),
        (6, 10, 14, 24, 28, 32),
        (7, 35, 9, 25, 17, 27),
    )
    f = perm(
        n,
        (4, 5),
        (6, 7),
        (12, 15),
        (16, 17, 18),
        (20, 22, 23),
        (24, 25, 27),
        (29, 30, 31),
        (32, 35),
    )
    assert not check(
        mul(y, inv(f)), mul(perm(n, list(range(n))), inv(f)), f, 2, 3, 1, -1
    )


if __name__ == "__main__":
    examples()
    print("Three incidence trees, gradient ranks and all component quotients verified.")
