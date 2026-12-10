"""Exact outer-block factorization of the normalized clock switches.

Run: python3 -B worklogs/verify_clock_outer_blocks.py

Checks all switches through six three-bit blocks, compares the smaller
cases with the independently normalized literal flow, and implements the
fixed stable grouping order. These are combinatorial checks, not a
triangulation or sphere-recognition census.
"""

from __future__ import annotations

import argparse
from array import array
from collections import Counter

from verify_clock_weight_normalization import normalized_cycles

FROZEN = frozenset((0, 3, 6, 7))


def trim(word, blocks, extra):
    """Read the low frozen prefix, then the high frozen suffix."""
    prefix = []
    suffix = []
    while blocks and word & 7 in FROZEN:
        prefix.append(word & 7)
        word >>= 3
        blocks -= 1
    while blocks and word >> (3 * blocks + extra - 3) in FROZEN:
        suffix.append(word >> (3 * blocks + extra - 3))
        word &= (1 << (3 * blocks + extra - 3)) - 1
        blocks -= 1
    return tuple(prefix), tuple(suffix), blocks, word


def switches(blocks):
    """Yield phase and the actual P5,T1,T4,P10 cyclic slot order."""
    for phase in range(blocks):
        for low in range(1 << (3 * phase)):
            for high in range(1 << (3 * (blocks - phase - 1))):
                travellers = [
                    low | (digit << (3 * phase)) | (high << (3 * phase + 3))
                    for digit in (1, 4)
                ]
                parked = [
                    low | (digit << (3 * phase)) | (high << (3 * phase + 4))
                    for digit in (5, 10)
                ]
                yield (
                    phase,
                    (
                        (1, parked[0]),
                        (0, travellers[0]),
                        (0, travellers[1]),
                        (1, parked[1]),
                    ),
                )


def primitive_switches(blocks):
    return 1 if blocks == 1 else (blocks + 2) * 8 ** (blocks - 1) // 4


def primitive_slots(blocks):
    return 9 if blocks == 1 else 3 * 8**blocks // 4


def stable_register_groups(blocks, extra):
    """Execute the two recursive fixed packet groupings, retaining labels."""
    packets = {}
    work = 0

    def high(records, remaining, prefix, suffix):
        nonlocal work
        work += len(records)
        if not remaining:
            packets[prefix, suffix, 0] = sorted(records)
            return
        shift = 3 * remaining + extra - 3
        buckets = [[] for _ in range(8)]
        for word, original in records:
            buckets[word >> shift].append((word, original))
        stopped = []
        for digit, bucket in enumerate(buckets):
            if digit in FROZEN:
                if bucket:
                    high(
                        [
                            (word & ((1 << shift) - 1), original)
                            for word, original in bucket
                        ],
                        remaining - 1,
                        prefix,
                        suffix + (digit,),
                    )
            else:
                stopped.extend(bucket)
        if stopped:
            packets[prefix, suffix, remaining] = sorted(stopped)

    def low(records, remaining, prefix):
        nonlocal work
        work += len(records)
        if not remaining:
            high(records, remaining, prefix, ())
            return
        buckets = [[] for _ in range(8)]
        for word, original in records:
            buckets[word & 7].append((word, original))
        stopped = []
        for digit, bucket in enumerate(buckets):
            if digit in FROZEN:
                low(
                    [(word >> 3, original) for word, original in bucket],
                    remaining - 1,
                    prefix + (digit,),
                )
            else:
                stopped.extend(bucket)
        high(sorted(stopped), remaining, prefix, ())

    width = 1 << (3 * blocks + extra)
    low([(word, word) for word in range(width)], blocks, ())
    result = [
        (key, core, original)
        for key, records in sorted(packets.items())
        for core, original in records
    ]
    expected = sorted(
        (trim(word, blocks, extra)[:3], trim(word, blocks, extra)[3], word)
        for word in range(width)
    )
    assert result == expected
    assert work <= 6 * width
    return packets, work


def check(blocks, grouping_limit):
    width = 8**blocks
    parents = array("I", range(3 * width))
    sizes = array("I", [1]) * (3 * width)
    active = bytearray(3 * width)

    def root(x):
        while parents[x] != x:
            parents[x] = parents[parents[x]]
            x = parents[x]
        return x

    def join(x, y):
        x, y = root(x), root(y)
        if x == y:
            return
        if sizes[x] < sizes[y]:
            x, y = y, x
        parents[y] = x
        sizes[x] += sizes[y]

    counts = Counter()
    copies = Counter()
    literal_cycles = []
    total = 0
    for phase, cycle in switches(blocks):
        reduced = [trim(word, blocks, extra) for extra, word in cycle]
        key = reduced[0][:3]
        assert all(value[:3] == key for value in reduced)
        prefix, _suffix, remaining = key
        new_phase = phase - len(prefix)
        assert 0 <= new_phase < remaining
        local = [
            (value[3] >> (3 * new_phase)) & (15 if extra else 7)
            for (extra, _word), value in zip(cycle, reduced)
        ]
        assert local == [5, 1, 4, 10]
        low = reduced[1][3] & ((1 << (3 * new_phase)) - 1)
        high = reduced[1][3] >> (3 * new_phase + 3)
        expected_cores = [
            low | (digit << (3 * new_phase)) | (high << (3 * new_phase + 3 + extra))
            for (extra, _word), digit in zip(cycle, (5, 1, 4, 10))
        ]
        assert [value[3] for value in reduced] == expected_cores
        counts[remaining] += 1
        copies[key] += 1
        total += 1
        indices = [word + extra * width for extra, word in cycle]
        for index in indices:
            active[index] = 1
            join(indices[0], index)
        if blocks <= 4:
            literal_cycles.append(
                tuple(2 * word if extra else 4 * word + 1 for extra, word in cycle)
            )

    assert total == blocks * 8 ** (blocks - 1)
    for remaining in range(1, blocks + 1):
        multiplicity = (blocks - remaining + 1) * 4 ** (blocks - remaining)
        expected = primitive_switches(remaining)
        assert counts[remaining] == multiplicity * expected
        assert sum(key[2] == remaining for key in copies) == multiplicity
        assert all(
            value == expected for key, value in copies.items() if key[2] == remaining
        )

    if blocks <= 4:
        assert set(literal_cycles) == set(normalized_cycles(3 * blocks + 1))

    slot_counts = Counter()
    for extra in (0, 1):
        for word in range((1 << extra) * width):
            key = trim(word, blocks, extra)[:3]
            if key[2]:
                slot_counts[key] += 1
    assert set(slot_counts) == set(copies)
    assert all(value == primitive_slots(key[2]) for key, value in slot_counts.items())

    if blocks <= grouping_limit:
        for extra in (0, 1):
            stable_register_groups(blocks, extra)

    if blocks >= 2:
        assert root(1 + 2 * 8) == root(2 + 1 * 8)
        assert root(1 + 5 * 8) == root(5 + 1 * 8)
    if blocks >= 3:
        assert root(1 + 5 * 64) == root(2 + 1 * 8 + 1 * 64)

    components = Counter(root(x) for x, used in enumerate(active) if used)
    expected_components = (0, 1, 11, 90, 650, 4365, 27970)
    expected_largest = (0, 4, 12, 54, 330, 2190, 15458)
    if blocks <= 6:
        assert len(components) == expected_components[blocks]
        assert max(components.values()) == expected_largest[blocks]
    print(
        f"PASS blocks={blocks}: switches={total}, buckets={len(copies)}, "
        f"active_components={len(components)}, largest={max(components.values())}"
    )
    return total


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-blocks", type=int, default=6)
    parser.add_argument("--grouping-blocks", type=int, default=4)
    args = parser.parse_args()
    if not 1 <= args.max_blocks <= 7:
        parser.error("--max-blocks must be between 1 and 7")
    total = sum(
        check(blocks, args.grouping_blocks) for blocks in range(1, args.max_blocks + 1)
    )
    print(f"PASS {total} exact four-slot trim identifications")


if __name__ == "__main__":
    main()
