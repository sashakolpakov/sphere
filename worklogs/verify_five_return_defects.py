"""Schreier chains for the five cyclic returns, without prefix restrictions."""

from itertools import permutations, product
from random import Random

from verify_palindromic_returns import presentation, rev
from verify_register_first_return import hom
from verify_residue_complements import cycles, inv
from verify_seven_site_lifts import prod
from verify_signed_dual_pair import count, rank
from verify_twin_tour import orb


def data(a, b, c):
    u = prod(a, c)
    p = prod(b, u)
    j = prod(p, inv(a), inv(p), a)
    r = prod(p, inv(u), inv(p), u)
    t = prod(inv(j), r)
    i = prod(inv(a), p, a)
    assert t == prod(i, inv(c), inv(i), c)
    h = prod(j, c, inv(t), inv(j))
    v = prod(inv(r), b)
    assert prod(b, p) == prod(p, v) and prod(h, p) == prod(p, c)
    return p, j, r, t, h, v


def check(a, b, c, compare=False):
    n = len(a)
    if len(orb(a, b, c)) != 1:
        return
    p, j, r, t, h, v = data(a, b, c)
    A, B, C, F, H, W, q = [
        len(orb(*ps))
        for ps in ((a, j), (b, r), (c, t), (j, r), (c, j, r), (b, c, j, r), (v, c))
    ]
    assert q == len(orb(b, h))
    ds = [
        n + 2 * z - 2 * count(x) - count(y)
        for x, y, z in ((a, j, A), (b, r, B), (c, t, C))
    ]
    ds.append(n + 2 * F - count(j) - count(r) - count(t))
    e = count(t) + H - C - F
    assert e >= 0 and all(d >= 0 and d % 2 == 0 for d in ds)
    assert count(r) - B - H + W >= 0 and q - W + 1 >= 1
    u = (2, 4)
    bigp = (3,) + u
    words = [
        (2,),
        (3,),
        (4,),
        bigp + (-2,) + rev(bigp) + (2,),
        bigp + rev(u) + rev(bigp) + u,
    ]
    rows = presentation(words, [tuple(range(n)), a, b, c])
    assert len(rows) == sum(count(x) for x in (a, b, c, j, r))
    defects = e + sum(ds) // 2
    assert defects == 2 * n + A + B + H - len(rows)
    matrix = [
        [row.count(i) - row.count(-i) for i in range(1, 3 * n + 1)] for row in rows
    ]
    for prime in (2, 101):
        assert 2 * n + 1 - rank([row[:] for row in matrix], prime) >= defects
    if compare and not defects:
        check_gauge(a, b, c, p, r, h, rows, B, H)


def check_gauge(a, b, c, p, r, h, rows, B, H):
    n = len(a)

    def var(i):
        return n + 1 + i

    # x is R-constant, p labels are constant on h.
    short = [[i + 1, -r[i] - 1] for i in range(n)] + [
        [var(i), -var(h[i])] for i in range(n)
    ]

    def y(i):
        return [i + 1, var(i), -p[i] - 1]

    short.extend([y(i) + list(rev(y(b[i]))) for i in range(n)])
    short.extend(
        [[j for i in cyc for j in [-i - 1] + y(i) + [c[a[i]] + 1]] for cyc in cycles(a)]
    )
    # Full arrow assignments have n-H more gauges, the new parametrization
    # has B extra choices of left factors on x.
    assert hom(3 * n, rows, {}) * 6**B == hom(2 * n, short, {}) * 6 ** (n - H)


def main():
    for n in range(1, 4):
        for triple in product(permutations(range(n)), repeat=3):
            check(*triple, compare=True)
    rng = Random(74711)
    for n in (4, 7, 13, 21):
        for _ in range(16):
            a, b, c = (tuple(rng.sample(range(n), n)) for _ in range(3))
            check(a, b, c)
            check(a, b, tuple(range(n)))
    print(
        "Five-return defects and simultaneous conjugators checked over F2 and F101, gauge counts checked over S3."
    )


if __name__ == "__main__":
    main()
