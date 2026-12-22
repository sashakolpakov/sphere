"""Check joint alternating factors, tuple blocks, and return deficits."""

from itertools import product
from math import factorial, gcd
from random import Random

from verify_two_hub_rotations import c, cyc, orbs


def coset_check():
    # The diagonal S5 and one additional pair of distinct even permutations.
    d = 5
    e = tuple(range(d))
    t = cyc(d, tuple(range(d)))
    r = cyc(d, (0, 1))
    gens = [(t, t), (r, r), (e, t)]
    generators = [(bytes(a) + bytes(251), bytes(b) + bytes(251)) for a, b in gens]
    start = (bytes(e), bytes(e))
    queue = [start]
    seen = {start}
    for x, y in queue:
        for g, h in generators:
            z = (x.translate(g), y.translate(h))
            if z not in seen:
                seen.add(z)
                queue.append(z)
    assert len(queue) == factorial(d) ** 2 // 2
    assert len({(a[0], b[0]) for a, b in queue}) == d * d
    # A block through (0,0) is a union of stabilizer orbits.
    sets = {pattern: [] for pattern in product([False, True], repeat=2)}
    for i, j in product(range(d), repeat=2):
        sets[bool(i), bool(j)].append((i, j))
    assert len({(a[1], b[1]) for a, b in queue if a[0] == b[0] == 0}) == (d - 1) ** 2
    sizes = []
    for mask in range(1, 16, 2):
        block = {
            pair for k, L in enumerate(sets.values()) if mask >> k & 1 for pair in L
        }
        if all(
            (a[0], b[0]) not in block or all((a[i], b[j]) in block for i, j in block)
            for a, b in queue
        ):
            sizes.append(len(block))
    assert sorted(sizes) == [1, d, d, d * d]


def loss(g):
    lengths = list(map(len, orbs(g)))
    N = len(g)
    deficit = sum(
        x + y - 2 * gcd(x, y) for i, x in enumerate(lengths) for y in lengths[:i]
    )
    squares = sum(gcd(x, y) for x in lengths for y in lengths)
    assert deficit == N * c(g) - squares
    if N <= 31:
        assert squares == c(tuple(N * x + y for x in g for y in g))
    return deficit


def main():
    coset_check()
    rng = Random(327)
    for d in (7, 11, 23, 31, 263, 283):
        Y = cyc(d, *[(i, i + 1) for i in range(1, d, 2)])
        assert 2 * loss(Y) == d - 1
        for _ in range(15):
            i = 5
            parts = [tuple(range(5))]
            while i < d:
                j = min(d, i + rng.randint(1, 3))
                parts.append(tuple(range(i, j)))
                i = j
            Z = cyc(d, *parts)
            assert loss(Z) >= 2 * (d - 5)
            assert 2 * (loss(Y) + loss(Z) - 2 * d) >= d - 21
    print("Joint signed product, intermediate blocks and diagonal cycle deficits agree")


if __name__ == "__main__":
    main()
