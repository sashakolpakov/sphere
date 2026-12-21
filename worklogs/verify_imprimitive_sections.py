"""Fibre lifts, naming by the actual clock, and the positive path words."""

from itertools import permutations, product

from verify_positive_sequence import check
from verify_signed_dual_pair import mul


def verify(d):
    n = 4 * d
    pi = (0, 3, 1, 2)
    g = (1, 2, 3, 0)
    base = (pi, mul((1, 0, 2, 3), pi), mul(g, pi), mul(g, pi))
    x = tuple(-t % d for t in range(d))
    y = tuple((1 - t) % d for t in range(d))
    assert d <= 2 or mul(x, y) != mul(y, x)
    maps = (x, y, y, y)

    def index(i, t):
        return (4 * (t - (i > 0)) + i) % n

    unlabel = [None] * n
    for i, t in product(range(4), range(d)):
        unlabel[index(i, t)] = (i, t)
        assert index(g[i], t + (i == 0)) == (index(i, t) + 1) % n
    seq = tuple(
        tuple(index(p[i], maps[i][t] + (h > 0 and i == 0)) for i, t in unlabel)
        for h, p in enumerate(base)
    )
    rows = check(seq)
    assert [
        tuple(unlabel[seq[0][index(i, t)]][1] for t in range(d)) for i in range(4)
    ] == list(maps)
    for t in range(d):
        words = [
            [(0, t), (0, x[t]), (1, (t + 1) % d), (0, x[t])],
            [(1, t), (3, y[t]), (2, t), (2, y[t])],
            [(2, t), (1, y[t]), (3, t), (3, y[t])],
            [(3, t), (2, y[t]), (0, t), (1, y[t])],
        ]
        for i, w in enumerate(words):
            if i or t:
                assert [unlabel[v] for v in rows[index(i, t)]] == w
    if d <= 4:
        delta = tuple((i + 1) % d for i in range(d))
        ident = tuple(range(d))
        for aa, bb, cc, dd in product(permutations(range(d)), repeat=4):
            if (
                not aa[0]
                and mul(aa, bb, delta, aa, aa) == ident
                and mul(cc, cc, dd, bb) == ident
                and mul(dd, dd, bb, cc) == ident
                and mul(bb, delta, aa, cc, dd) == ident
            ):
                assert (aa, bb, cc, dd) == maps


if __name__ == "__main__":
    for size in range(1, 41):
        verify(size)
    print("Verified sections, clock, recovery, four path words and small uniqueness.")
