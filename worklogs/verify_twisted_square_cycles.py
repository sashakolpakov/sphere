"""Trace the arbitrary D substitution through the original three positive systems."""

from random import Random

from verify_complementary_positive_systems import positive_group
from verify_cube_identifications import length, prefix, tree
from verify_three_block_twisted_square import (
    anchor,
    cycles,
    word_rows,
)
from verify_three_block_twisted_square import inverse as iv
from verify_three_block_twisted_square import product as mul


def check(y, k, z, d):
    n = len(d)
    v = tuple(range(1, n)) + (0,)
    assert prefix(y, k) and prefix(k, v) and prefix(z, v)
    a = iv(d)
    c = mul(d, iv(k))
    first = mul(mul(d, z), a)
    second = mul(mul(d, v), a)
    t, u = anchor(n)
    t = first + t[n:]
    u = u[: 2 * n] + tuple(i + 2 * n for i in second)
    p = tuple(i + n for i in y) + tuple(i + 2 * n for i in c) + a
    tp, up = mul(t, p), mul(u, p)
    assert length(t) + length(u) + length(mul(u, iv(t))) == 6 * n - 2
    tree(p, up, n, 2 * n)
    labels = (
        [(i + 1, -1 - y[i]) for i in range(n)]
        + [(i + 1,) for i in range(n)]
        + [(-a[i] - 1,) for i in range(n)]
    )
    assert not word_rows(p, labels) and not word_rows(up, labels)
    m = mul(first, mul(a, y))
    w = [(i + 1, -1 - y[i], -1 - a[y[i]]) for i in range(n)]
    words = word_rows(c, labels[n : 2 * n]) + word_rows(m, w)
    assert words == word_rows(tp, labels)
    assert mul(c, k) == d
    assert mul(mul(a, first), d) == z and mul(mul(a, second), d) == v
    return (p, tp, up), c, m


def shorten(g, rng):
    p = list(g)
    while True:
        parts = [row for row in cycles(p) if len(row) > 1]
        if not parts or rng.randrange(len(p)) == 0:
            return tuple(p)
        i, j = rng.sample(rng.choice(parts), 2)
        p[i], p[j] = p[j], p[i]


if __name__ == "__main__":
    rng = Random(348165)
    for n in range(3, 24):
        v = tuple(range(1, n)) + (0,)
        for _ in range(25):
            k = shorten(v, rng)
            y, z = shorten(k, rng), shorten(v, rng)
            check(y, k, z, tuple(rng.sample(range(n), n)))
    y, k, z, d = (0, 1, 2, 4, 3), (1, 2, 0, 4, 3), (4, 2, 1, 3, 0), (1, 3, 2, 4, 0)
    for key, free in [(k, 0), (y, 1)]:
        rows, c, m = check(y, key, z, d)
        assert m == (4, 1, 3, 2, 0)
        group = positive_group(rows)
        group.simplify()
        assert group.countGenerators() == free and group.countRelations() == 0
    print(
        "525 checks of the original ordered relations. The two five-site groups are trivial and free cyclic."
    )
