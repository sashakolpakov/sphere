#!/usr/bin/env python3
"""Check the ternary coset parity identity at degrees three and nine."""

from collections import Counter
from itertools import permutations
from math import factorial


def full_cycle(permutation):
    point = permutation[0]
    length = 1
    while point:
        point = permutation[point]
        length += 1
    return length == len(permutation)


def inverse(permutation):
    result = [0] * len(permutation)
    for index, target in enumerate(permutation):
        result[target] = index
    return tuple(result)


def cycle_from_word(word):
    result = [0] * len(word)
    for index, point in enumerate(word):
        result[point] = word[(index + 1) % len(word)]
    return tuple(result)


def coset_key(permutation):
    # For H acting on the left, the input triples which map onto the
    # three output blocks determine the coset. At degree 3, H is S3.
    blocks = [[] for _ in range(len(permutation) // 3)]
    for point, target in enumerate(permutation):
        blocks[target // 3].append(point)
    return tuple(sorted(tuple(block) for block in blocks))


def check_degree(size, references):
    counts = [Counter() for _ in references]
    inverse_refs = [inverse(gamma) for _, gamma in references]
    coset_sizes = Counter()
    full_counts = Counter()
    for permutation in permutations(range(size)):
        key = coset_key(permutation)
        coset_sizes[key] += 1
        if not full_cycle(permutation):
            continue
        full_counts[key] += 1
        for counter, gamma_inverse in zip(counts, inverse_refs):
            if full_cycle(tuple(gamma_inverse[y] for y in permutation)):
                counter[key] += 1
    tree_size = 6 ** ((size - 1) // 2)
    assert set(coset_sizes.values()) == {tree_size}
    assert len(coset_sizes) * tree_size == factorial(size)
    assert all(full_counts[key] == tree_size // size for key in coset_sizes)
    for (name, gamma), counter in zip(references, counts):
        values = [counter[key] for key in coset_sizes]
        expected_parity = int(full_cycle(gamma))
        assert all(n % 2 == expected_parity for n in values)
        if expected_parity:
            assert sum(values) == 2 * factorial(size - 1) // (size + 1)
        print(
            f"h={size}, {name}: {len(values)} cosets, "
            f"parity {expected_parity}, counts {min(values)}..{max(values)}"
        )


def main():
    check_degree(3, [(str(gamma), gamma) for gamma in permutations(range(3))])
    check_degree(
        9,
        [
            ("numerical cycle", cycle_from_word(tuple(range(9)))),
            ("odometer", cycle_from_word((0, 3, 6, 1, 4, 7, 2, 5, 8))),
            ("identity", tuple(range(9))),
            ("three 3-cycles", (1, 2, 0, 4, 5, 3, 7, 8, 6)),
            ("5-cycle and 4-cycle", (1, 2, 3, 4, 0, 6, 7, 8, 5)),
        ],
    )


if __name__ == "__main__":
    main()
