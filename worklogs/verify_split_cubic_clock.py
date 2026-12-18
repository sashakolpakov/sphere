"""Trace a split cubic product and verify the reduction before imposing any letter relation."""

from verify_imprimitive_quartic_factors import clock, lift, planar
from verify_opposite_quartic_conjugations import chain, reduced
from verify_quartic_rail_equation import inv
from verify_schreier_fibre_forests import ct


def back(word):
    return tuple(-x for x in reversed(word))


def product(*perms):
    n = len(perms[0][0])

    def arrow(i):
        word = []
        for p, labels in perms:
            word.extend(labels[i])
            i = p[i]
        return i, reduced(word)

    vals = [arrow(i) for i in range(n)]
    return [j for j, _ in vals], [s for _, s in vals]


def reverse(permutation):
    p, labels = permutation
    v = inv(p)
    return v, [back(labels[i]) for i in v]


def pure(p):
    return p, [()] * len(p)


def labels(q, b, f):
    """Solve all six unshortened systems in labelled permutations."""
    qq = q, [(i + 1,) for i in range(len(q))]
    u = pure(chain(inv(b), f, b))
    bb = product(qq, u, pure(inv(f)))
    x = product(bb, pure(f))
    w = product(pure(b), x)
    mm = product(w, pure(inv(b)))
    a = product(bb, mm, reverse(x))
    assert a == product(bb, pure(b), qq, pure(inv(b)), reverse(bb))
    v = product(reverse(x), a, a)
    z = product(reverse(w), v, bb)
    assert product(x, z, pure(b)) == product(reverse(u), qq, qq)
    assert product(v, a) == product(pure(inv(f)), mm, v)
    assert product(mm, w) == product(w, x)
    return [bb, a, x, z, v, w, mm]


def example():
    q = [1, 6, 5, 2, 4, 3, 0]
    b = [1, 2, 3, 5, 4, 0, 6]
    f = [1, 0, 6, 4, 3, 5, 2]
    d = [6, 1, 2, 3, 5, 4, 0]
    h = [2, 1, 0, 3, 4, 6, 5]
    ell = clock(7)
    c = chain(inv(d), inv(b), ell)
    g = chain(inv(h), inv(f), ell)
    assert ct(b) + ct(d) + ct(c) == ct(f) + ct(h) + ct(g) == 15
    u = chain(inv(b), f, b)
    t = chain(u, inv(f), ell)
    p = chain(q, t)
    assert chain(inv(q), inv(d), q) == chain(u, h, inv(u))
    assert t == [2, 0, 1, 3, 6, 4, 5]
    assert p == [0, 5, 4, 1, 6, 3, 2]
    idle = list(range(7))
    data = labels(q, b, f)
    fq = lift([6, 1, 3, 5, 0, 2, 4], [v for v, _ in data])
    ft = clock(49)
    fp = chain(fq, ft)
    fk = lift(
        [2, 1, 5, 3, 4, 0, 6], [idle, idle, inv(b), idle, idle, chain(b, d), idle]
    )
    fh = lift(
        [0, 1, 3, 6, 4, 5, 2], [idle, idle, idle, inv(f), idle, idle, chain(f, h)]
    )
    assert chain(fp, fp, fp) == chain(fq, fq, fq) == list(range(49))
    assert fp[0] == 0 and chain(fk, fq) == chain(fq, inv(fh))
    assert planar(inv(fk)) and planar(inv(fh))
    uu = chain(inv(ft), fh)
    vv = chain(inv(ft), fk)
    dd = chain(inv(fp), uu, fp)
    r = chain(uu, dd, vv, inv(dd))

    assert ct(r) == 1 and chain(*([r] * 7))[::7] == [
        7 * i for i in [6, 0, 3, 1, 5, 2, 4]
    ]

    def rows(p, q, k, word):
        for i, j in enumerate(chain(inv(k), q)):
            left = word(p[i]) if i else ()
            yield reduced(left + word(p[p[i]]) + back(word(q[j])) + back(word(j)))

    small = list(rows(p, q, d, lambda i: (i + 1,)))
    for i, row in enumerate(rows(fp, fq, fk, lambda j: data[j % 7][1][j // 7])):
        assert row == (small[i // 7] if i % 7 == 0 else ())
    assert small == [
        (1, -2, -1),
        (6, 4, -1, -7),
        (5, 7, -4, -6),
        (2, -3),
        (7, -4),
        (4, 2, -5, -5),
        (3, 5, -7, -2),
    ]


def reflections(n):
    ell = clock(n)
    b = [-i % n for i in range(n)]
    assert ct(b) + ct(chain(b, ell)) == n + 1
    for offset in range(n):
        f = [(offset - i) % n for i in range(n)]
        assert ct(f) + ct(chain(f, ell)) == n + 1
        t = chain(b, f, b, f, ell)
        assert t == [(i + 1 + 2 * offset) % n for i in range(n)]
        labels(t, b, f)


if __name__ == "__main__":
    example()
    for n in range(1, 38, 2):
        reflections(n)
    print("Checked the split return, all 49 rows and 361 labelled substitutions.")
