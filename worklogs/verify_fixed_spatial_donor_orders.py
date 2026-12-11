"""Decode one write per reserved site using only the final ordinary permutation."""

from itertools import permutations, product
from math import factorial, prod
from random import Random


def sites_at(level, start, spacing):
    first = spacing.bit_length() - 1
    if level < first:
        return ()
    return tuple(range(start + level - first, start + (1 << level), spacing))


def windows(depth, spacing):
    assert spacing & (spacing - 1) == 0
    assert depth - (spacing.bit_length() - 1) + 1 <= spacing
    return {
        (level, start): sites_at(level, start, spacing)
        for level in range(spacing.bit_length() - 1, depth + 1)
        for start in range(0, 1 << depth, 1 << level)
    }


def encode(depth, order):
    def ranks(level, start):
        if level == 0:
            return [(start, 0)]
        half = 1 << (level - 1)
        joined = ranks(level - 1, start + half) + ranks(level - 1, start)
        for site in order.get((level, start), ()):
            joined.extend(((site, 1), (site, 2)))
        return joined

    rank = ranks(depth, 0)
    assert len(set(rank)) == len(rank)
    return tuple(r for _, r in sorted((token, r) for r, token in enumerate(rank)))


def decode(depth, spacing, permutation):
    result = {}

    def read(level, start, entries):
        if level == 0:
            ((chronological, _),) = entries
            return {chronological: start}
        positions = []
        sites = sites_at(level, start, spacing)
        maximum = max(rank for _, rank in entries)
        for _ in sites:
            k = next(i for i, (_, rank) in enumerate(entries) if rank == maximum - 1)
            assert k > 0 and entries[k + 1][1] == maximum
            positions.append(entries[k - 1][0])
            del entries[k : k + 2]
            maximum -= 2
        mid = len(entries) // 2
        assert 2 * mid == len(entries)
        assert min(v for _, v in entries[:mid]) > max(v for _, v in entries[mid:])
        base = read(level - 1, start, entries[:mid])
        base.update(read(level - 1, start + (1 << (level - 1)), entries[mid:]))
        if sites:
            history = tuple(base[i] for i in reversed(positions))
            assert sorted(history) == list(sites)
            result[level, start] = history
        return base

    read(depth, 0, list(enumerate(permutation)))
    return result


def check(depth, spacing, exhaustive, rng):
    reserved = windows(depth, spacing)
    slots = [s for row in reserved.values() for s in row]
    assert len(set(slots)) == len(slots)
    if exhaustive:
        choices = product(*(permutations(row) for row in reserved.values()))
    else:
        choices = (
            tuple(tuple(rng.sample(row, len(row))) for row in reserved.values())
            for _ in range(12)
        )
    outputs = set()
    for schedule in choices:
        order = dict(zip(reserved, schedule, strict=True))
        p = encode(depth, order)
        assert len(p) == (1 << depth) + 2 * len(slots)
        assert decode(depth, spacing, p) == order
        outputs.add(p)
    if exhaustive:
        assert len(outputs) == prod(factorial(len(row)) for row in reserved.values())
    return len(outputs)


if __name__ == "__main__":
    rng = Random(2026)
    small = check(4, 4, True, rng)
    large = sum(
        check(d, 1 << (2 * d - 1).bit_length(), False, rng) for d in (8, 9, 10, 11)
    )
    print(
        f"{small} schedules exhaustively distinguished, {large} larger orders decoded"
    )
