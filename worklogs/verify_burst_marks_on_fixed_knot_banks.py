"""Recover missing contact partners from the dyadic merge sums and surviving values."""

from itertools import permutations
from math import comb
from random import Random


def merge_rank(values):
    """Colexicographic rank of the positions occupied by the right child."""
    right = set(values[len(values) // 2 :])
    positions = [i for i, value in enumerate(sorted(values)) if value in right]
    return sum(comb(position, i) for i, position in enumerate(positions, 1))


def split_values(values, rank):
    right = set()
    position = len(values) - 1
    for count in range(len(values) // 2, 0, -1):
        while comb(position, count) > rank:
            position -= 1
        right.add(position)
        rank -= comb(position, count)
        position -= 1
    assert rank == 0
    return ([v for i, v in enumerate(values) if i not in right],
            [v for i, v in enumerate(values) if i in right])


def rows(k):
    block = 1 << (k - 1).bit_length()
    width = 2
    while width <= block:
        yield width, width, 1 + (k + width - 2) // width
        width *= 2
    yield 2 * block, block, 3


def padded(values, k):
    block = 1 << (k - 1).bit_length()
    size = len(values)
    return list(values) + list(range(size, size + (-size) % block))


def sums_and_words(values, row, inscription=None):
    width, stride, period = row
    modulus = comb(width, width // 2)
    totals = [0] * period
    words = []
    missing = []
    for i, start in enumerate(range(0, len(values) - width + 1, stride)):
        window = values[start : start + width]
        if None in window:
            missing.append(i)
            words.append(None)
        else:
            rank = merge_rank(window)
            words.append(rank)
            totals[i % period] = (totals[i % period] + rank) % modulus
    if inscription is not None:
        assert len({i % period for i in missing}) == len(missing)
        for i in missing:
            residue = i % period
            words[i] = (inscription[residue] - totals[residue]) % modulus
    return totals, words


def encode(permutation, k):
    if k == 1:
        return ()
    values = padded(permutation, k)
    return tuple(sums_and_words(values, row)[0] for row in rows(k))


def recover(survivors, k, inscription):
    if k == 1:
        absent = set(range(len(survivors))).difference(survivors)
        return tuple(next(iter(absent)) if v is None else v for v in survivors)
    values = padded(survivors, k)
    block = 1 << (k - 1).bit_length()
    levels = {}
    for row, residue_sums in zip(rows(k), inscription, strict=True):
        levels[row[0]] = sums_and_words(values, row, residue_sums)[1]
    damaged = [start for start in range(0, len(values), block)
               if None in values[start : start + block]]
    if not damaged:
        return tuple(survivors)
    start, end = damaged[0], damaged[-1] + block
    assert len(damaged) <= 2 and end - start == len(damaged) * block
    union = sorted(set(range(len(values))).difference(values[:start], values[end:]))
    blocks = [union]
    if len(damaged) == 2:
        blocks = split_values(union, levels[2 * block][start // block])
    width = block
    while width > 1:
        first = start // width
        blocks = [child for i, members in enumerate(blocks)
                  for child in split_values(members, levels[width][first + i])]
        width //= 2
    values[start:end] = [members[0] for members in blocks]
    return tuple(values[:len(survivors)])


def check(permutation, k, erased, inscription):
    survivors = list(permutation)
    for i in erased:
        survivors[i] = None
    # Neither the decoder nor the incidence-rank routine receives the lost values.
    assert recover(survivors, k, inscription) == permutation


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    cases = 0
    for n in range(1, 7):
        for permutation in permutations(range(n)):
            for k in range(1, n + 1):
                inscription = encode(permutation, k)
                for length in range(1, k + 1):
                    for start in range(n - length + 1):
                        check(permutation, k, range(start, start + length), inscription)
                        cases += 1
    rng = Random(617)
    for n in (9, 17, 33, 65):
        permutation = tuple(rng.sample(range(n), n))
        for k in (3, 5, 7, 8, n // 2, n):
            inscription = encode(permutation, k)
            for start in range(n - k + 1):
                check(permutation, k, range(start, start + k), inscription)
                check(permutation, k, range(start, start + k, 2), inscription)
                cases += 2
    print(f"{cases} blanked arrays recovered")


if __name__ == "__main__":
    main()
