"""Check the rank-one inverse against actual middle-monodromy disk cycles.

Dependencies: Python standard library only. No rail-formula helper is imported.
The input permutation builds the geometric monodromy tables; the decoder sees
only the positive lengths of the resulting rank-indexed even-rail words.
"""

from __future__ import annotations

import argparse
import json
from itertools import permutations
from math import factorial, gcd
from pathlib import Path


def compose(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    """Compose permutations right to left."""
    return tuple(left[image] for image in right)


def inverse(permutation: tuple[int, ...]) -> tuple[int, ...]:
    result = [0] * len(permutation)
    for source, target in enumerate(permutation):
        result[target] = source
    return tuple(result)


def cycle_through(permutation: tuple[int, ...], start: int) -> tuple[int, ...]:
    cycle = [start]
    current = permutation[start]
    while current != start:
        assert current not in cycle, "Malformed permutation cycle"
        cycle.append(current)
        current = permutation[current]
    return tuple(cycle)


def extract_disk_cycle_rails(targets: tuple[int, ...]) -> list[list[int]]:
    """Record crossings of the chosen middle disk on every physical sheet.

    The odd anchor is sheet 1, rank r has odd sheet 2r+1 and even sheet 2r.
    For prefix Y, the second row monodromy is w c w^-1, w=c^-1 Y c.
    The selected middle disk is the cycle of t (w c w^-1) through sheet 1.
    """
    size = len(targets)
    sheet_count = 2 * size + 3
    identity = tuple(range(sheet_count))
    clock = tuple((sheet + 1) % sheet_count for sheet in identity)
    clock_inverse = inverse(clock)
    prefix = identity
    rail_words: list[list[int]] = [[] for _ in identity]

    for event, target in enumerate(targets, start=1):
        shifted_prefix = compose(clock_inverse, compose(prefix, clock))
        second = compose(shifted_prefix, compose(clock, inverse(shifted_prefix)))
        assert len(cycle_through(second, 1)) == sheet_count

        target_sheet = 2 * target + 1
        transposition = list(identity)
        transposition[1], transposition[target_sheet] = target_sheet, 1
        swap = tuple(transposition)
        middle = compose(swap, second)
        selected_disk = cycle_through(middle, 1)
        other_disk = cycle_through(middle, target_sheet)
        assert set(selected_disk).isdisjoint(other_disk)
        assert len(selected_disk) + len(other_disk) == sheet_count
        for sheet in selected_disk:
            rail_words[sheet].append(event)
        prefix = compose(prefix, swap)

    assert not rail_words[-1], "The spare rail must miss all disks"
    return rail_words


def decode_exponents(exponents: tuple[int, ...]) -> tuple[int, ...]:
    """Recover a target order using only the rank-indexed exponent vector."""
    size = len(exponents)
    first_target = sum(exponents) - size * (size - 1) // 2
    assert 1 <= first_target <= size
    remaining = list(range(1, size + 1))
    target = first_target
    suffix_length = size - first_target
    recovered = []

    while remaining:
        assert target in remaining
        assert sum(rank > target for rank in remaining) == suffix_length
        recovered.append(target)
        remaining.remove(target)
        suffix_length += exponents[target - 1] - (size - target + 1)
        if remaining:
            assert 0 <= suffix_length < len(remaining)
            target = remaining[-1 - suffix_length]
        else:
            assert suffix_length == 0
    return tuple(recovered)


def check_order(targets: tuple[int, ...]) -> tuple[int, ...]:
    size = len(targets)
    rail_words = extract_disk_cycle_rails(targets)
    odd_words = [rail_words[2 * rank + 1] for rank in range(size + 1)]
    even_words = [rail_words[2 * rank] for rank in range(size + 1)]
    exponents = tuple(len(word) for word in even_words[1:])

    # The all-a exponent map sends every consecutive cuff b_r to one.
    for rank in range(size + 1):
        expected_odd = [
            event
            for event, target in enumerate(targets, start=1)
            if target > rank
        ]
        assert odd_words[rank] == expected_odd
        if rank:
            assert len(odd_words[rank - 1]) - len(odd_words[rank]) == 1

    suffix_lengths = [
        sum(later > target for later in targets[index + 1 :])
        for index, target in enumerate(targets)
    ] + [0]
    assert len(even_words[0]) == suffix_lengths[0]
    for index, target in enumerate(targets):
        expected_exponent = (
            size - target + 1 - suffix_lengths[index] + suffix_lengths[index + 1]
        )
        assert exponents[target - 1] == expected_exponent
    assert all(1 <= exponent <= size for exponent in exponents)
    assert decode_exponents(exponents) == targets
    return exponents


def verify(max_size: int) -> dict[str, object]:
    assert check_order((3, 1, 2)) == (2, 2, 2)
    results = []
    for size in range(1, max_size + 1):
        images: set[tuple[int, ...]] = set()
        normal_generating = 0
        fixed_last = 0
        for targets in permutations(range(1, size + 1)):
            exponents = check_order(targets)
            assert exponents not in images, "Two distinct orders have one output"
            images.add(exponents)
            normal_generating += gcd(*exponents) == 1
            if targets[-1] == size:
                assert exponents[-1] == 1
                fixed_last += 1
        assert len(images) == factorial(size)
        assert fixed_last == factorial(size - 1)
        result = {
            "n": size,
            "orders": factorial(size),
            "distinct_indexed_vectors": len(images),
            "gcd_one_vectors": normal_generating,
            "last_target_n_vectors": fixed_last,
        }
        results.append(result)
        print(
            f"n={size}: {len(images)} distinct disk-cycle vectors; "
            f"{normal_generating} have gcd 1; {fixed_last} end at rank n",
            flush=True,
        )
    return {
        "method": "Actual middle-monodromy disk cycles, then rank-indexed inverse",
        "max_n": max_size,
        "orders_checked": sum(factorial(size) for size in range(1, max_size + 1)),
        "all_checks_passed": True,
        "sizes": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-size", type=int, default=8)
    parser.add_argument("--output", type=Path, help="Optional small JSON summary")
    arguments = parser.parse_args()
    if arguments.max_size < 1:
        parser.error("--max-size must be positive")
    summary = verify(arguments.max_size)
    if arguments.output is not None:
        arguments.output.parent.mkdir(parents=True, exist_ok=True)
        arguments.output.write_text(json.dumps(summary, indent=2) + "\n")
    print(f"All {summary['orders_checked']} target orders passed.")


if __name__ == "__main__":
    main()
