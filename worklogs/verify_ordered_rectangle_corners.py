"""Check rectangle corner matrices, ordered crossings and thin-strip ranks."""

from itertools import product

from verify_four_positions_per_site import inserted, inverse, metric, mul
from verify_two_order_crossing_price import variation


def parity(word):
    out = 0
    for a in word:
        out ^= 1 << (abs(a) - 1)
    return out


def rank(rows):
    pivots = {}
    for x in rows:
        while x and x.bit_length() in pivots:
            x ^= pivots[x.bit_length()]
        if x:
            pivots[x.bit_length()] = x
    return len(pivots)


def rectangle_test(r, c, sites, rectangles, full=True):
    points = list(product(range(r), range(c)))
    corners = dict.fromkeys(points, 0)
    vertical = dict.fromkeys(points, len(rectangles) + 1)
    horizontal = dict.fromkeys(points, 0)
    array = {p: [] for p in points}
    for letter, (a, b, l, h) in enumerate(rectangles, 1):
        assert 0 <= a < b <= r and 0 <= l < h <= c
        for p in product((a, b), (l, h)):
            if p in corners:
                assert p in sites
                corners[p] |= 1 << (letter - 1)
        for p in product((a, b), range(l + 1, h)):
            if p in horizontal:
                horizontal[p] = letter
        for p in product(range(a + 1, b), (l, h)):
            if p in vertical:
                vertical[p] = min(vertical[p], letter)
        for p in product(range(a, b), range(l, h)):
            array[p].append(letter)

    def at(i, j):
        return array.get((i, j), [])

    w = {}
    depth = 0
    for i, j in points:
        words = at(i, j - 1), at(i, j), at(i - 1, j), at(i - 1, j - 1)
        f = mul(inverse(words[0]), words[1], inverse(words[2]), words[3])
        assert parity(f) == corners[i, j]
        if (i, j) not in sites:
            assert horizontal[i, j] < vertical[i, j]
            assert not f
        else:
            w[i, j] = f
            depth += metric(words)
    time = sorted(sites, key=lambda p: (p[0], -p[1]))
    space = sorted(sites, key=lambda p: (p[1], -p[0]))
    index = {p: i for i, p in enumerate(space)}
    u = [index[p] for p in time]
    row = sorted(i for i, j in sites)
    col = sorted(j for i, j in sites)
    assert {(i, col[q]) for i, q in zip(row, u, strict=True)} == sites
    prices = [w[p] for p in time]
    prefixes = [at(i - 1, j - 1) for i, j in time]
    assert inserted(u, prices)[0] == prefixes
    cost = metric(prices) + variation(prefixes)
    assert cost <= 3 * depth
    dimension = rank(corners.values())
    if full:
        assert dimension == len(sites)
    return dimension, cost, w, array


def check(pi):
    n = len(pi)
    m = 2 * n
    sites = set()
    rows, columns, cells, rays = [], [], [], []
    for i, j in enumerate(pi):
        a, b = 2 * i, 2 * j
        sites.update(product((a, a + 1), (b, b + 1)))
        rows.append((a, a + 1, b, m))
        columns.append((a, m, b, b + 1))
        cells.append((a, a + 1, b, b + 1))
        rays.append((a, m, b, m))

    dim, _, _, table = rectangle_test(m, m, sites, rows + cells + columns, False)
    assert dim == 3 * n
    assert max(map(len, table.values())) == 3
    _, price, _, _ = rectangle_test(m, m, sites, rows + cells + rays[::-1] + columns)
    increases = sum(x < y for i, y in enumerate(pi) for x in pi[:i])
    assert price <= 48 * (4 * n + increases)


if __name__ == "__main__":
    for p in (
        [0],
        [2, 0, 1],
        [2, 4, 0, 3, 1],
        list(range(10)),
        list(reversed(range(9))),
    ):
        check(p)
    print(
        "Rectangle corner rank, ordered crossings, prefixes and strip completion passed."
    )
