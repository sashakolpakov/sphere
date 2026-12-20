"""Check interlaced-rows-and-transposed-gap-products.md in free words."""

from itertools import chain
from random import Random


def inverse(word):
    return tuple(-x for x in reversed(word))


def product(words):
    result = []
    for a in chain.from_iterable(words):
        if result and result[-1] == -a:
            result.pop()
        else:
            result.append(a)
    return tuple(result)


def image(word, table):
    return product(table[a] if a > 0 else inverse(table[-a]) for a in word)


def array(height, width, rng):
    counts = [0] * (height + 2)
    ranks = {}
    for i in range(1, height * width + 1):
        choices = [
            r
            for r in range(1, height + 1)
            if counts[r] < width
            and (r == 1 or counts[r] < counts[r - 1])
            and (r == height or counts[r] == counts[r + 1])
        ]
        r = rng.choice(choices)
        counts[r] += 1
        ranks[r, counts[r]] = i
    return ranks


def scan(order, blocks, table):
    live = list(order)
    steps = []
    for label in live:
        steps.append(product(table[i] for i in live[: label - 1]))
    for block in blocks:
        for label in block:
            k = live.index(label)
            steps.append(product(table[i] for i in live[:k]))
            live.pop(k)
    assert not live
    cost = sum(len(table[i]) for i in order)
    for i in range(1, len(steps)):
        cost += len(product((inverse(steps[i - 1]), steps[i])))
    return cost


def check(height, width, rng, mode):
    x = array(height, width, rng)
    n = len(x)
    order = range(1, n + 1)
    rows = range(1, height + 1)
    cols = range(1, width + 1)
    gaps = range(width + 1)
    q, d, e, tail = {}, {}, {}, {}
    for r in rows:
        for j in gaps:
            lo = x.get((r, j), 0)
            hi = x.get((r, j + 1), n + 1)
            q[r, j] = tuple(
                sorted(i for (a, _), i in x.items() if a < r and lo < i < hi)
            )
            if r == height:
                tail[j] = tuple(i for i in order if i > lo)
                continue
            mid = x.get((r + 1, j), 0)
            d[r, j] = tuple(
                sorted(i for (_, b), i in x.items() if b > j and lo < i < mid)
            )
            e[r, j] = tuple(i for i in q[r, j] if i > mid)
            assert d[r, j] + e[r, j] == q[r, j]
    factors, coords = {}, {}
    selected = set()
    halves = 0
    for r in rows:
        for j in cols:
            k = x[r, j]
            if r == height:
                factors[k] = coords[k] = (k,)
                continue
            assert q[r + 1, j - 1] == e[r, j - 1] + (k,) + d[r, j]
            left, right = image(e[r, j - 1], factors), image(d[r, j], factors)
            halves += len(left) + len(right)
            if mode == "cuts":
                a, b = rng.randrange(len(left) + 1), rng.randrange(len(right) + 1)
            elif mode == "all" or (mode == "mixed" and rng.randrange(2)):
                a, b = 0, len(right)
                selected.add((r, j))
            else:
                a, b = len(left), 0
            coords[k] = product(
                (image(left[a:], coords), (k,), image(right[:b], coords))
            )
            factors[k] = inverse(left[a:]) + (k,) + inverse(right[:b])
            assert image(q[r + 1, j - 1], factors) == left[:a] + (k,) + right[b:]
    for k in order:
        assert image(coords[k], factors) == image(factors[k], coords) == (k,)
    inventory = sum(map(len, factors.values()))
    price = inventory + sum(len(image(w, factors)) for w in q.values())
    assert price == 2 * n - width + halves
    other = sum(len(image(w, factors)) for w in d.values())
    boundary = sum(len(image(tail[j], factors)) for j in cols)
    row_blocks = [[x[r, j] for j in cols] for r in reversed(rows)]
    col_blocks = [[x[r, j] for r in rows] for j in cols]
    assert scan(order, row_blocks, factors) <= 3 * price
    assert scan(order, col_blocks, factors) <= 3 * (inventory + other + boundary)
    if mode != "cuts":
        paid = 0
        for r in range(1, height):
            for j in cols:
                if (r, j) in selected:
                    paid += len(image(d[r, j - 1], factors)) + len(
                        image(d[r, j], factors)
                    )
                else:
                    paid += 2 * len(image(q[r + 1, j - 1], factors))
        assert price <= 3 * n + paid
    if mode == "all":
        assert price <= 3 * n - 2 * width + 2 * other
        alt = factors.copy()
        for j in cols:
            old = image(q[height, j - 1], factors)
            new = (x[height, j],)
            end = (-x[height, j + 1],) if j < width else ()
            alt[x[height, j]] = inverse(old) + new + end
        for j in cols:
            assert image(tail[j - 1], alt) == (x[height, j],)
        assert sum(map(len, alt.values())) <= inventory + 2 * width


def main():
    rng = Random(121)
    count = 0
    for height, width in [(1, 1), (1, 5), (4, 1), (3, 7), (7, 4), (8, 8), (11, 5)]:
        for mode in ("all", "none", "mixed", "cuts"):
            for _ in range(6):
                check(height, width, rng, mode)
                count += 1
    print(f"Verified {count} interlaced arrays and coordinate choices")


if __name__ == "__main__":
    main()
