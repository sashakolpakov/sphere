"""Check the matching fibres, linking readouts and majority tradeoff on small banks."""

from collections import Counter
from itertools import permutations
from math import comb, factorial


def read_linking_numbers(matching, width, depth):
    # A path has two continuations in each diamond.
    weights = [1]
    for _ in range(1, len(matching)):
        weights.append(weights[-1] + weights[-1])

    readings = []
    for shift in reversed(range(width - depth, width)):
        selected = [weights[t] for t, partner in enumerate(matching) if partner >> shift & 1]
        readings.append(sum(selected))
    return tuple(readings)


def prefix_columns(readings, target_count):
    return tuple(
        sum(((reading >> t) & 1) << d for d, reading in enumerate(reversed(readings)))
        for t in range(target_count)
    )


def majority_masks(words, count, block_size, block_count):
    counts = Counter()
    fits = 0
    block_mask = (1 << block_size) - 1
    for position, word in enumerate(words):
        label = 0
        for block in range(block_count):
            block_value = (word >> (block_size * block)) & block_mask
            ones = block_value.bit_count()
            label |= (2 * ones > block_size) << block
            fits += max(ones, block_size - ones)
        counts[label] |= 1 << position
    tie_count = comb(block_size - 1, (block_size - 1) // 2)
    assert fits * (1 << block_size) == count * block_size * block_count * (
        (1 << (block_size - 1)) + tie_count
    )
    return counts


def check_bank(width):
    size = 1 << width
    fibres = [Counter() for _ in range(width)]
    majority_fibres = Counter()
    for matching in permutations(range(size)):
        for depth, counts in enumerate(fibres, 1):
            readings = read_linking_numbers(matching, width, depth)
            assert prefix_columns(readings, size) == tuple(i >> (width - depth) for i in matching)
            assert all(value.bit_count() == size // 2 for value in readings)
            counts[readings] += 1
        odd_depth = width if width % 2 else width - 1
        words = [partner >> (width - odd_depth) for partner in matching]
        masks = majority_masks(words, size, odd_depth, 1)
        majority_fibres[masks[1]] += 1
    for depth, counts in enumerate(fibres, 1):
        letters = 1 << depth
        fibre_size = factorial(size // letters) ** letters
        assert set(counts.values()) == {fibre_size}
        assert len(counts) * fibre_size == factorial(size)
    assert len(majority_fibres) == comb(size, size // 2)
    assert set(majority_fibres.values()) == {factorial(size // 2) ** 2}


if __name__ == "__main__":
    for width in (1, 2, 3):
        check_bank(width)
    for block_size, block_count in ((1, 4), (3, 2), (5, 2), (7, 1)):
        size = 1 << (block_size * block_count)
        masks = majority_masks(range(size), size, block_size, block_count)
        assert len(masks) == 1 << block_count
        assert {mask.bit_count() for mask in masks.values()} == {size >> block_count}
    print("40,346 permutations checked, with all prefix fibres and recovered digits.")
    print("Four balanced majority-block configurations checked.")
