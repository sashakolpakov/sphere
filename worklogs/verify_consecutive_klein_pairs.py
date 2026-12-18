"""Check interval substitutions, signed region presentations and the circuit deficit."""

from itertools import accumulate
from random import Random

from verify_neutral_schreier_rows import inverse as inverse_word, reduce_word
from verify_offset_prefix_registers import binary_rank, canonical, macro_rows
from verify_two_stem_rotation_transfers import circuits


def substitute(word, words):
    result = []
    for letter in word:
        value = words[abs(letter) - 1]
        result.extend(value if letter > 0 else inverse_word(value))
    return tuple(reduce_word(result))


def chord_rows(partners, letters):
    n = len(partners)
    # L_i has circle position i, B_i has position 2n−1−i.
    mate = list(range(2 * n))
    weights = [()] * (2 * n)
    for j in range(n - 1):
        tail = 2 * n - 1 - partners[j]
        head = partners[j + 1]
        mate[tail], mate[head] = head, tail
        weights[tail] = inverse_word(letters[j]) + letters[j + 1]
        weights[head] = inverse_word(weights[tail])
    face = [mate[(i - 1) % (2 * n)] for i in range(2 * n)]
    rows = set()
    for cycle in circuits(face):
        word = tuple(x for i in cycle for x in weights[(i - 1) % (2 * n)])
        rows.add(canonical(word))
    return rows - {()}


def check(partners, lengths, phases):
    n = len(partners)
    starts = list(accumulate(lengths, initial=0))[:-1]
    block = [i for i in range(n) for _ in range(lengths[i])]
    rotation, matching = [], []
    for i, length in enumerate(lengths):
        for j in range(length):
            rotation.append(starts[i] + (j + 1) % length)
            matching.append(starts[partners[i]] + (phases[i] - j) % length)
    assert all(matching[matching[i]] == i != matching[i] for i in range(len(block)))
    rows = macro_rows(matching, rotation)
    regions = []
    cuts = [0]
    for i, length in enumerate(lengths):
        regions.append(len(cuts))
        if phases[i] != length - 1:
            cuts.append(i + 1)
    if cuts[-1] < n:
        cuts.append(n)
    words = [(regions[i], -regions[partners[i]]) for i in block]
    assert all(not substitute(row, words) for row in rows)
    if any(regions[i] != regions[j] for i, j in enumerate(partners)):
        return

    letters = []
    for i, j in enumerate(partners):
        if i == j:
            letters.append(())
        else:
            letters.append((i + 1,) if i < j else (-j - 1,))
    site_names = [letters[i] for i in block]
    actual = {canonical(substitute(row, site_names)) for row in rows} - {()}
    predicted = set()
    for left, right in zip(cuts, cuts[1:]):
        local = [j - left for j in partners[left:right]]
        local_rows = chord_rows(local, letters[left:right])
        predicted.update(local_rows)
        size = len(local)
        s = sum(i < j for i, j in enumerate(local))
        if binary_rank(local_rows) == s:
            w = [local[(local[(i - 1) % size] - 1) % size] for i in range(size)]
            assert sum(w[(i + 1) % size] != (w[i] + 1) % size for i in range(size)) <= 4
    assert actual == predicted


if __name__ == '__main__':
    random = Random(61)
    for n in range(1, 45):
        for pairs in {0, n // 4, n // 2}:
            order = list(range(n))
            random.shuffle(order)
            partners = list(range(n))
            lengths = [2 * random.randrange(1, 4) for _ in range(n)]
            phases = [random.randrange(1, size, 2) for size in lengths]
            for i, j in zip(order[:2 * pairs:2], order[1:2 * pairs:2]):
                partners[i], partners[j] = j, i
                lengths[i] = lengths[j] = random.randrange(1, 7)
                phases[i] = phases[j] = random.randrange(lengths[i])
            check(partners, lengths, phases)
            check(partners, lengths, [size - 1 for size in lengths])
        # Concatenate independently permuted regions at fixed inactive sites.
        partners = list(range(n))
        lengths = [4] * n
        phases = [3] * n
        for first in range(0, n, 7):
            region = list(range(first, min(first + 6, n)))
            random.shuffle(region)
            for i, j in zip(region[::2], region[1::2]):
                partners[i], partners[j] = j, i
            if first + 6 < n:
                phases[first + 6] = 1
        check(partners, lengths, phases)
    print('Free region substitutions, signed interval factors and the circuit deficit agree.')
