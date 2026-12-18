"""Verify the modular ranks after reducing the nine returns to four interval rules."""

from collections import defaultdict
from itertools import combinations
from math import gcd
from random import Random


def inverse(permutation):
    result = [0] * len(permutation)
    for i, j in enumerate(permutation):
        result[j] = i
    return result


def cycles(permutation):
    seen = set()
    for first in range(len(permutation)):
        if first in seen:
            continue
        cycle = []
        i = first
        while i not in seen:
            seen.add(i)
            cycle.append(i)
            i = permutation[i]
        yield cycle


def sparse_rank(rows, prime):
    basis = {}
    for original in rows:
        row = {i: n % prime for i, n in original.items() if n % prime}
        while row:
            pivot = min(row)
            leading = row[pivot]
            if pivot not in basis:
                scale = pow(leading, -1, prime)
                basis[pivot] = {i: (n * scale) % prime for i, n in row.items()}
                break
            for i, n in basis[pivot].items():
                coefficient = (row.get(i, 0) - leading * n) % prime
                if coefficient:
                    row[i] = coefficient
                else:
                    row.pop(i, None)
    return len(basis)


def original_return_dimensions(block_map, offset):
    m = 4 * len(block_map)
    strip_size = 2 * m
    delta = 2 + 2 * offset
    f = [4 * block_map[i // 4] + i % 4 for i in range(m)]
    matching = [0] * strip_size
    for i, image in enumerate(f):
        partner = m + (delta - 1 - image) % m
        matching[i] = partner
        matching[partner] = i

    sites = [(j, i) for j in range(2) for i in range(m)]
    h = [j * m + (i + 1) % m for j, i in sites]
    b = [j * m + (-i) % m for j, i in sites]
    c = [(1 - j) * m + (delta - i) % m for j, i in sites]
    d = [c[h[b[i]]] for i in range(strip_size)]
    identity = list(range(strip_size))
    voltage = [[identity for _ in range(3)] for _ in range(3)]
    voltage[1][1], voltage[1][2], voltage[2][1], voltage[2][2] = map(
        inverse, (matching, b, c, d)
    )
    template = [(0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (1, 0, 2)]
    rows = [
        [p[i] * strip_size + image for i in range(3) for image in voltage[i][p[i]]]
        for p in template
    ]
    gauge = inverse(rows[0])
    rows = [[gauge[site] for site in row] for row in rows]
    degree = 3 * strip_size
    relators = []
    for left, right in combinations(range(5), 2):
        if (left, right) == (3, 4):
            continue
        backwards = inverse(rows[right])
        comparison = [backwards[site] for site in rows[left]]
        for cycle in cycles(comparison):
            word = defaultdict(int)
            for site in cycle:
                if left:
                    word[left, site] += 1
                word[right, comparison[site]] -= 1
            relators.append(word)
    return tuple(3 * degree + 1 - sparse_rank(relators, p) for p in (2, 3, 5))


def reduced_dimensions(block_map, offset):
    k = len(block_map)
    backwards = inverse(block_map)
    relators = [{i: 1 for i in cycle} for cycle in cycles(block_map)]
    pairs = [
        ([(i + 1) % k for i in range(k)], [backwards[(j - 1) % k] for j in block_map])
    ]
    for source_axis in (0, -1):
        target_axis = source_axis + offset
        pairs.append(
            (
                [(source_axis - i) % k for i in range(k)],
                [backwards[(target_axis - j) % k] for j in block_map],
            )
        )
    for left, right in pairs:
        for cycle in cycles([left[i] for i in right]):
            word = defaultdict(int)
            for i in cycle:
                word[i] += 1
                word[right[i]] -= 1
            relators.append(word)
    return tuple(k - sparse_rank(relators, p) for p in (2, 3, 5))


def parity_dimensions(p, axis):
    m = len(p)
    backwards = inverse(p)
    relators = []
    for permutation in (p, [(j + 2) % m for j in p], [(axis - j) % m for j in p]):
        for cycle in cycles(permutation):
            relators.append({i: 1 for i in cycle})
    other = [backwards[(-2 - j) % m] for j in p]
    for cycle in cycles([(-j) % m for j in other]):
        word = defaultdict(int)
        for i in cycle:
            word[i] += 1
            word[other[i]] -= 1
        relators.append(word)
    return tuple(m - sparse_rank(relators, prime) for prime in (2, 3, 5))


if __name__ == "__main__":
    rng = Random(1234)
    for k in (1, 2, 3, 4, 5, 7, 8, 11):
        block_map = list(range(k))
        for trial in range(4):
            if trial:
                rng.shuffle(block_map)
            offset = rng.randrange(-2 * k, 2 * k + 1)
            assert original_return_dimensions(block_map, offset) == reduced_dimensions(
                block_map, offset
            ), (block_map, offset)
    print("Original and reduced ranks agree in 32 cases over the primes 2, 3, 5.")
    for m in (1, 3, 5, 7, 9, 15, 25):
        for axis in range(m):
            if gcd(axis + 1, m) != 1:
                continue
            p = list(range(m))
            rng.shuffle(p)
            block_map = []
            for i in range(m):
                block_map.extend((2 * ((axis - p[i]) % m), 2 * ((axis - i) % m) + 1))
            assert reduced_dimensions(block_map, 4 * (axis + 1)) == parity_dimensions(
                p, axis
            ), (m, axis, p)
    print("The three positive partitions and one difference family agree at every tested axis.")
