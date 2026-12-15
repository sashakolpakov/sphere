"""Compare every rotation and leaf bijection with the Catalan–Motzkin formula."""

from collections import Counter
from itertools import permutations
from math import comb


def cycles(permutation):
    unseen = set(range(len(permutation)))
    total = 0
    while unseen:
        vertex = next(iter(unseen))
        total += 1
        while vertex in unseen:
            unseen.remove(vertex)
            vertex = permutation[vertex]
    return total


def is_noncrossing(permutation):
    n = len(permutation)
    inverse = [0] * n
    for x, y in enumerate(permutation):
        inverse[y] = x
    complement = [inverse[(x + 1) % n] for x in range(n)]
    return cycles(permutation) + cycles(complement) == n + 1


def catalan(m):
    return comb(2 * m, m) // (m + 1)


def check(p):
    m = p - 2
    expected_overlap = sum(comb(m, 2 * k) * catalan(k) for k in range(m // 2 + 1))
    successful = set()
    by_shift = Counter()
    for leaf_images in permutations(range(2, p)):
        for shift in range(p):
            row = [(i - shift) % p for i in (0, 1, *leaf_images)]
            reversed_row = [row[1], row[0], *row[2:]]
            if is_noncrossing(row) and is_noncrossing(reversed_row):
                successful.add(leaf_images)
                by_shift[shift] += 2  # Both phases exchange these same tests.
    assert by_shift == {0: 2 * catalan(m), p - 1: 2 * catalan(m)}
    assert len(successful) == 2 * catalan(m) - expected_overlap
    return len(successful)


if __name__ == "__main__":
    for size in range(3, 10):
        print(size, check(size))
