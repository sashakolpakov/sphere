"""Check the joined inversions, ordered group rows and the tree decoder."""

from functools import cache
from math import comb

from verify_nested_squares import verify
from verify_paired_orbits import free
from verify_residue_complements import clock, cycles, inv, length, mul, prefix


@cache
def trees(s):
    if s == 1:
        return ((),)
    return tuple((x, y) for i in range(1, s) for x in trees(i) for y in trees(s - i))


def test(tree, s):
    data = (
        ((0, 2, 5, 1, 4, 3), (0, 4, 2, 3, 1, 5), (5, 3, 2, 4, 1, 0)),
        ((0, 5, 4, 1, 2, 3), (1, 0, 5, 4, 3, 2), clock(6)),
    )
    n = 12 * s
    a, p, d, t = [], [], [], []
    swap = list(range(n))

    def put(node, port=None):
        base = len(a)
        for z, row in zip((a, p, d, t), (*data[not node], clock(6)), strict=True):
            z.extend(i + base for i in row)
        if port is not None:
            here = base + bool(node)
            swap[here], swap[port] = port, here
        for j, child in enumerate(node):
            put(child, base + (4 if not j else 0))

    put((tree,))
    assert len(a) == n
    c = mul(d, a)
    tau = mul(a, swap, inv(a))
    aa, pp, dd, tt = mul(a, swap), mul(p, tau), mul(d, tau), mul(t, swap)
    assert prefix(pp, dd) and prefix(dd, tt)
    assert mul(pp, aa, aa) == mul(c, c, tt) and mul(dd, aa) == c
    assert not aa[0] and length(dd) + length(mul(inv(pp), dd)) - n + 1 == 2 * s
    (order,) = cycles(tt)
    size = {i: len(row) for row in cycles(c) for i in row}

    def read(j):
        if size[order[j]] == 2:
            return (), j + 6
        assert size[order[j]] == 5
        left, j = read(j + 3)
        right, j = read(j + 2)
        return (left, right), j + 1

    assert read(5) == (tree, n - 1)
    back = inv(order)
    if s <= 3:
        verify(*(mul(back, x, order) for x in (aa, pp, dd)))
    words = []
    for i in range(1, n):
        j = swap[i]
        old = (j, a[i], c[t[i]], t[i])
        assert old == (j, aa[j], c[tt[j]], tt[j])
        words.append((j + 1, a[i] + 1, -c[t[i]] - 1, -t[i] - 1))
    known = {1}
    while len(known) < n:
        newly = set()
        for row in words:
            w = free(tuple(x for x in row if abs(x) not in known))
            while len(w) > 1 and w[0] == -w[-1]:
                w = w[1:-1]
            if len(w) == 1:
                newly.add(abs(w[0]))
        assert newly
        known.update(newly)
    return tuple(size[i] for i in order)


if __name__ == "__main__":
    for s in range(1, 9):
        assert len({test(tree, s) for tree in trees(s)}) == comb(2 * s - 2, s - 1) // s
    print(
        "Verified the joining rule, rank, nonabelian elimination and ordered tree decoder."
    )
