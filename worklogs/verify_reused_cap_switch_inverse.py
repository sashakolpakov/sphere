"""Endpoint test for repeated middle-cap welds in a balanced binary tree."""

from itertools import product
from random import Random


def potential_switches(height):
    bank_size = 1 << height
    return [
        (level, group, bank)
        for level in range(height)
        for group in range(bank_size >> (level + 1))
        for bank in range(1 << level)
    ]


def weld(height, flips):
    seed_count = 1 << height
    groups = [[((seed, 0), (seed, 1))] for seed in range(seed_count)]
    for level in range(height):
        result = []
        for pair in range(0, len(groups), 2):
            merged = []
            for bank, (left, right) in enumerate(zip(groups[pair], groups[pair + 1])):
                source_flip = (level, pair, bank) in flips
                target_flip = (level, pair + 1, bank) in flips
                for daughter in (0, 1):
                    merged.append((left[daughter ^ source_flip], right[daughter ^ target_flip]))
            result.append(merged)
        groups = result
    return frozenset(frozenset(ends) for ends in groups[0])


def recover(height, arcs):
    seed_count = 1 << height
    result = set()
    for ends in arcs:
        left, right = sorted(ends)
        seed, seed_side = left
        fixed_seed, fixed_side = right
        assert seed < seed_count // 2 <= fixed_seed
        bank = 0
        for level in range(height):
            old_side = (seed >> (level - 1)) & 1 if level else seed_side
            daughter = (fixed_seed >> (level - 1)) & 1 if level else fixed_side
            if daughter != old_side:
                result.add((level, seed >> level, bank))
            bank = 2 * bank + daughter
    return result


def check(height, flips):
    arcs = weld(height, flips)
    assert recover(height, arcs) == flips
    return arcs


if __name__ == "__main__":
    total = 0
    for height in (1, 2, 3):
        slots = potential_switches(height)
        records = set()
        for bits in product((False, True), repeat=len(slots)):
            flips = {slot for slot, bit in zip(slots, bits) if bit}
            records.add(check(height, flips))
        assert len(records) == 1 << len(slots)
        total += len(records)
    random = Random(817)
    trials = 0
    for height in range(4, 10):
        slots = potential_switches(height)
        size = 1 << height
        for _ in range(100):
            check(height, set(random.sample(slots, size)))
            trials += 1
    print(f"Decoded {total:,} exhaustive and {trials} larger sparse endpoint records.")


def check_freeze_tree(levels, width, random):
    initial = [
        [((seed, i, 0), (seed, i, 1)) for i in range(width)]
        for seed in range(1 << levels)
    ]

    def merge(left, right, omit):
        return [
            (ends_left[side], ends_right[side])
            for i, (ends_left, ends_right) in enumerate(zip(left, right))
            if i not in omit
            for side in (0, 1)
        ]

    groups = initial
    frozen = set()
    expected = []
    for level in range(levels):
        new_groups = []
        for left, right in zip(groups[::2], groups[1::2]):
            omit = set(random.sample(range(len(left)), (len(left) + level) // 4))
            expected.append(omit)
            for i in omit:
                frozen.add(frozenset(left[i]))
                frozen.add(frozenset(right[i]))
            new_groups.append(merge(left, right, omit))
        groups = new_groups
    matching = frozen | {frozenset(ends) for ends in groups[0]}
    assert len(matching) == (1 << levels) * width

    groups = initial
    recovered = []
    while len(groups) > 1:
        new_groups = []
        for left, right in zip(groups[::2], groups[1::2]):
            omit = {i for i, ends in enumerate(left) if frozenset(ends) in matching}
            assert omit == {i for i, ends in enumerate(right) if frozenset(ends) in matching}
            recovered.append(omit)
            new_groups.append(merge(left, right, omit))
        groups = new_groups
    assert expected == recovered


if __name__ == "__main__":
    generator = Random(927)
    for height in range(1, 8):
        for trial in range(25):
            check_freeze_tree(height, 2 + trial % 5, generator)
    print("Decoded synchronized frozen ranks in 175 additional merger trees.")
