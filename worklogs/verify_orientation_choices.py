"""Right-action tests for signed arm transports and the two parity banks."""

from collections import Counter
from random import Random

from verify_all_commuting_registers import invariants
from verify_cross_cycle_label_exchanges import smith
from verify_palindromic_returns import red, rev
from verify_register_first_return import hom
from verify_residue_complements import clock, cycles, inv, length
from verify_signed_dual_pair import rank
from verify_twin_tour import orb

STATS = Counter()
RNG = Random(44536719)


def identity(n):
    return tuple(range(n))


def bare(p):
    return p, ((),) * len(p)


def labelled(p, offset=0):
    return p, tuple((offset + i + 1,) for i in range(len(p)))


def mul(first, *others):
    p, x = first
    for q, y in others:
        x = tuple(red(x[i] + y[t]) for i, t in enumerate(p))
        p = tuple(q[i] for i in p)
    return p, x


def back(t):
    p, x = t
    q = inv(p)
    return q, tuple(rev(x[i]) for i in q)


def comm(t, r):
    return mul(t, r, back(t), back(r))


def words(t):
    p, x = t
    return [red(a for i in row for a in x[i]) for row in cycles(p)]


def canon(w):
    w = red(w)
    while w and w[0] == -w[-1]:
        w = w[1:-1]
    return min((r[i:] + r[:i] for r in (w, rev(w)) for i in range(len(w))), default=())


def core(rows):
    return Counter(v for v in map(canon, rows) if v)


def first(t, mask):
    p, x = t
    q = list(identity(len(p)))
    w = [()] * len(p)
    unused = []
    for row in cycles(p):
        if mask.isdisjoint(row):
            unused.append(red(a for i in row for a in x[i]))
            continue
        for i in row:
            if i not in mask:
                continue
            j = i
            path = []
            while True:
                path.extend(x[j])
                j = p[j]
                if j in mask:
                    break
            q[i] = j
            w[i] = red(path)
    return (tuple(q), tuple(w)), unused


def dimensions(n, rows):
    mat = []
    for w in rows:
        b = [0] * n
        for v in w:
            b[abs(v) - 1] += 1 if v > 0 else -1
        mat.append(b)
    return [n - rank(mat, k) for k in (2, 3, 101)]


def product_test(n, raw, relators, pieces, defect, kind):
    null = dimensions(n, raw)
    assert 2 * min(null) >= length(defect[0])
    STATS[kind] += 1
    if length(defect[0]):
        STATS["noncommuting"] += 1
        return
    total = mul(*pieces)
    assert total[0] == identity(len(total[0]))
    orbits = orb(*(t[0] for t in pieces))
    cost = sum(length(t[0]) for t in pieces)
    extra = len(total[0]) - len(orbits)
    assert 2 * extra <= cost <= 2 * (extra + min(null))
    if cost != 2 * extra:
        return
    STATS[kind + " square"] += 1
    omit = {RNG.choice(row) for row in orbits}
    square = relators + [w for i, w in enumerate(total[1]) if i not in omit]
    assert len(square) == n
    assert dimensions(n, square) == null
    assert all(len(w) % 2 == 0 for w in square)
    if n <= 28:
        value = invariants(n, raw)
        assert invariants(n, square) == value
        matrix = [[w.count(i) - w.count(-i) for i in range(1, n + 1)] for w in square]
        for row in matrix:
            row[0] = sum(row) // 2
        assert (smith(matrix) == [1] * n) == (value == (0, [2]))
        STATS["Smith"] += 1
    if n <= 12:
        assert hom(n, square, {}) == hom(n, raw, {})
        STATS["S3"] += 1


def layered(ps, masks, s, raw):
    d = len(s[0])
    rho, *layers = ps
    e = comm(rho, back(s))
    f = w = layers[-1]
    g_rows = []
    l_rows = []
    pieces = []
    for j in range(len(layers) - 1, 0, -1):
        p = ps[j]
        i = masks[j]
        other = set(range(d)) - i
        down = mul(p, f)
        opposite = mul(p, back(w))
        k, gs = first(down, other)
        v, ls = first(opposite, i)
        g = mul(back(k), down)
        l = mul(back(v), opposite)
        assert core(words(g)) == core(gs) and core(words(l)) == core(ls)
        g_rows += gs
        l_rows += ls
        m = mul(k, back(v))
        a1 = mul(back(p), k, g, back(k), p)
        a2 = mul(back(p), k, back(l), back(k), p)
        e1 = mul(m, back(g), back(m))
        e2 = l
        old = comm(f, w)
        f = mul(k, p)
        w = mul(v, p)
        assert old == mul(a1, a2, back(w), comm(f, w), w, e1, e2)
        parts = [back(a2), back(a1), *pieces, back(e2), back(e1)]
        pieces = [mul(w, z, back(w)) for z in parts]
        assert mul(*pieces) == comm(f, w)
    b = mul(f, back(s), rho)
    d0 = mul(w, back(rho))
    d1 = mul(d0, e)
    pieces += [mul(w, b, back(w)), d0, back(b), mul(f, back(d0), back(f))]
    assert mul(*pieces) == mul(f, d0, e, back(d0), back(f))
    rj, rb, rr = raw
    assert core(rj) == core(words(e))
    assert core(rb) == core(g_rows + words(b))
    assert core(rr) == core(2 * l_rows + words(d0) + words(d1))
    product_test(
        len(ps) * d,
        rj + rb + rr,
        g_rows + l_rows + words(b) + words(d0),
        pieces,
        e,
        "levels",
    )


def native(a, c, p):
    u = mul(a, c)
    assert length(u[0]) == len(u[0]) - 1
    return words(comm(p, back(a))), words(mul(p, back(u))), words(comm(p, back(u)))


def banks(a, c, perm, d):
    p = labelled(perm)
    n = len(perm) // 2

    def even(i):
        return ((i // d + 1) // 2) % 2 == 0

    left = [i for i in range(2 * n) if even(i)]
    right = [c[0][i] for i in left]

    def part(t, sites):
        idx = {i: j for j, i in enumerate(sites)}
        return tuple(idx[t[0][i]] for i in sites), tuple(t[1][i] for i in sites)

    a0, a1 = part(a, left), part(a, right)
    x, y = part(p, left), part(p, right)
    ex = comm(x, back(a0))
    ey = comm(y, back(a1))
    f = mul(x, back(a1), y, back(a0))
    d0 = mul(x, back(y))
    d1 = mul(d0, ey)
    d2 = mul(back(d0), ex)
    z = mul(a1, back(x))
    assert mul(back(z), d2, z) == mul(comm(f, back(x)), back(d1))
    pieces = [f, mul(back(x), back(f), x), back(d1), mul(back(z), d1, z)]
    assert mul(*pieces) == mul(back(z), d2, d1, z)
    rj, rb, rr = native(a, c, p)
    assert core(rj) == core(words(ex) + words(ey))
    assert core(rb) == core(words(f))
    assert core(rr) == core(words(d1) + words(d2))
    product_test(2 * n, rj + rb + rr, words(f) + words(d1), pieces, ex, "banks")


def example(h, d, mode):
    def perm():
        return identity(d) if mode == 0 else tuple(RNG.sample(range(d), d))

    ps = [labelled(perm(), j * d) for j in range(h + 1)]
    if mode == 1:
        k = RNG.randrange(d)
        ps[0] = labelled(tuple((i + k) % d for i in range(d)))
    masks = [
        set() if mode == 0 else set(RNG.sample(range(d), RNG.randrange(d + 1)))
        for _ in ps
    ]
    s = bare(clock(d))
    n = 2 * h * d
    a = bare(
        s[0]
        + tuple(i + (d if (i // d) % 2 else -d) for i in range(d, n - d))
        + tuple(range(n - d, n))
    )
    c = bare(tuple((i // d ^ 1) * d + i % d for i in range(n)))
    p = []
    labels = []
    for j, (q, w) in enumerate(ps):
        for k in range(1 if j in (0, h) else 2):
            for i in range(d):
                block = (
                    0
                    if j == 0
                    else 2 * h - 1
                    if j == h
                    else 2 * j - 1 + (k ^ (i in masks[j]))
                )
                p.append(block * d + q[i])
                labels.append(w[i])
    layered(ps, masks, s, native(a, c, (tuple(p), tuple(labels))))
    if mode:
        for parity in (0, 1):
            targets = [
                j * d + i for j in range(1, h) if j % 2 == parity for i in range(d)
            ]
            shuffle = RNG.sample(targets, len(targets))
            move = identity(n)
            moved = list(move)
            for i, j in zip(targets, shuffle):
                for k in (0, 1):
                    moved[(2 * (i // d) - 1 + k) * d + i % d] = (
                        2 * (j // d) - 1 + k
                    ) * d + j % d
            p = [moved[i] for i in p]
    banks(a, c, tuple(p), d)


def main():
    for h in (1, 2, 3, 4, 7, 11):
        for d in (1, 2, 4, 5, 9):
            for mode in (0, 1, 1, 2, 2, 2):
                example(h, d, mode)
    print(dict(STATS))


if __name__ == "__main__":
    main()
