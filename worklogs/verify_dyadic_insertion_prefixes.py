"""Check dyadic-rectangles-for-the-insertion-prefixes.md."""

from itertools import count, product
from random import Random

from verify_four_positions_per_site import inserted, inverse, metric, mul


def valuation(i):
    return (i & -i).bit_length() - 1


def rank(words):
    pivots = {}
    for word in words:
        row = 0
        for x in word:
            row ^= 1 << (abs(x) - 1)
        while row:
            i = row.bit_length()
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return len(pivots)


def check(d, mode, rng):
    n = 1 << d
    points = list(product(range(n + 1), repeat=2))
    sites = [(i, j) for i, j in points if i * j % n == 0]
    excess = {(i, j): valuation(i) + valuation(j) - d for i, j in sites if i * j}
    s = len(excess)
    assert 2 * s == (d + 2) * n and len(sites) == s + 2 * n + 1
    for r in range(d + 1):
        assert 2 * sum(u >= r for u in excess.values()) == (d - r + 2) * (n >> r)
    labels = count(1)
    row = [[next(labels)] for _ in range(n + 1)]
    col = [[next(labels)] for _ in range(n)] + [[]]
    costs = [0, 0]
    tiles = {p: {} for p in points}
    rect = {}
    for (i, j), u in excess.items():
        if mode == "best":
            t = min(u, u // 2 + 1)
            assert (1 << t) + 3 * (1 << (u - t)) == min(
                (1 << k) + 3 * (1 << (u - k)) for k in range(u + 1)
            )
        elif mode == "balanced":
            t = (u + 1) // 2
        else:
            t = rng.randrange(u + 1)
        a, b = valuation(i) - t, valuation(j) - (u - t)
        assert a + b == d
        costs[0] += 1 << t
        costs[1] += 1 << (u - t)
        z = next(labels)
        rect[i, j] = z
        for p in range(i - (1 << a), i):
            for q in range(j - (1 << b), j):
                assert a not in tiles[p, q]
                tiles[p, q][a] = z
    assert next(labels) == len(sites) + 1
    array = {
        (i, j): row[i] + [cell[a] for a in sorted(cell)] + col[j]
        for (i, j), cell in tiles.items()
    }
    assert max(map(len, array.values())) <= d + 3

    def value(i, j):
        return array.get((i, j), [])

    w = {}
    prefix = {}
    for i, j in points:
        word = mul(
            inverse(value(i, j - 1)),
            value(i, j),
            inverse(value(i - 1, j)),
            value(i - 1, j - 1),
        )
        assert bool(word) == (i * j % n == 0)
        if word:
            w[i, j] = word
            prefix[i, j] = value(i - 1, j - 1)
    assert rank(w.values()) == len(sites)
    assert metric(prefix.values()) == s + sum(costs)
    assert metric(w.values()) == 4 * s + 2 * costs[1] + 4 * n + 1
    if mode == "best":
        assert 4 * (metric(prefix.values()) + metric(w.values()) - 4 * n - 1) <= 45 * s
    if mode == "balanced":
        assert (
            2 * metric(prefix.values()) <= 9 * s
            and metric(w.values()) <= 7 * s + 4 * n + 1
        )

    # Recover the table solely from the occupied words. Check the
    # decreasing-sum inverse on letters, including both exterior guards.
    table = {}
    for i, j in points:
        table[i, j] = mul(
            table.get((i, j - 1), []),
            w.get((i, j), []),
            inverse(table.get((i - 1, j - 1), [])),
            table.get((i - 1, j), []),
        )
    assert table == array
    known = {table[i, n][0] for i in range(n + 1)}
    for j in range(n):
        known.update(mul(inverse(table[n, n]), table[n, j]))
    assert len(known) == 2 * n + 1
    for i, j in sorted(rect, key=sum, reverse=True):
        sample = table[i - 1, j - 1]
        assert [a for a in sample if a not in known] == [rect[i, j]]
        known.add(rect[i, j])
    assert known == set(range(1, len(sites) + 1))

    order = sorted(sites, key=lambda p: (p[0], -p[1]))
    spatial = {p: k for k, p in enumerate(sorted(sites, key=lambda p: (p[1], -p[0])))}
    if d <= 4:
        measured, _ = inserted([spatial[p] for p in order], [w[p] for p in order])
        assert measured == [prefix[p] for p in order]
    return len(sites)


def main():
    rng = Random(1849)
    runs = [
        check(d, mode, rng)
        for d in range(7)
        for mode in ("best", "balanced", "random", "random")
    ]
    print(f"{len(runs)} dyadic arrays passed, including {sum(runs)} occupied sites.")


if __name__ == "__main__":
    main()
