"""Restore all contacts from their two-ended sweep code after a full native unweld."""

from itertools import permutations
from math import prod
from random import Random

from verify_burst_marks_in_sheet_actions import (
    check_monodromy, check_plat, pack, read_action, rename, unpack, unweld, welded_action,
)


def encode(permutation):
    j = len(permutation)
    partner = {}
    for source, target in enumerate(permutation):
        a, b = 2 * source, 2 * target + 1
        partner[a], partner[b] = b, a
    pattern, symbols, waiting = [], [], []
    for v in range(2 * j):
        if partner[v] > v:
            pattern.append("1")
            waiting.append(v)
        else:
            pattern.append("0")
            offset = waiting.index(partner[v])
            oldest, newest = offset + 1, len(waiting) - offset
            rank = min(oldest, newest)
            digits = format(rank, "b")
            symbols.append(("1" if newest < oldest else "0")
                           + "0" * (len(digits) - 1) + digits)
            waiting.pop(offset)
    return "".join(pattern + symbols)


def decode(bits, j):
    waiting, result = [], [None] * j
    position = 2 * j
    for v, flag in enumerate(bits[:2 * j]):
        if flag == "1":
            waiting.append(v)
            continue
        from_newest = bits[position] == "1"
        position += 1
        first_one = bits.index("1", position)
        end = first_one + (first_one - position) + 1
        rank = int(bits[first_one:end], 2)
        position = end
        other = waiting.pop(-rank if from_newest else rank - 1)
        source, target = (other, v) if other % 2 == 0 else (v, other)
        assert source % 2 == 0 and target % 2 == 1
        result[source // 2] = target // 2
    assert not waiting and None not in result and "1" not in bits[position:]
    return tuple(result)


def native_round_trip(permutation, rng):
    j = len(permutation)
    bits = encode(permutation)
    bank_bases = [28] * (2 * j - 2)
    capacity = 28 ** len(bank_bases)
    t = 0
    while capacity < 1 << len(bits):
        capacity *= 8 if t == 0 else 64
        t += 2
    bases = bank_bases + [8] * max(0, t - 1)
    width = capacity.bit_length() - 1
    digits = unpack(int(bits.ljust(width, "0"), 2), bases)
    bank_digits = digits[:len(bank_bases)]
    chain = () if t else None
    for digit in reversed(digits[len(bank_bases):]):
        chain = ((digit + 1, chain),)
    welded, modules = welded_action(bank_digits, permutation, chain, ())
    welded = rename(welded, rng)
    *_, before, cuts = read_action(welded, j)
    assert before == permutation and len(cuts) == j
    repaired = rename(unweld(welded, cuts), rng)
    check_monodromy(repaired, modules, 0)
    check_plat(repaired)
    seen, chain, marks, after, cuts = read_action(repaired, j)
    assert after is None and cuts == [] and not marks
    recovered = list(seen)
    recovered_bases = [28] * len(seen)
    while chain:
        (slot, chain), = chain
        recovered.append(slot - 1)
        recovered_bases.append(8)
    numeral = pack(recovered, recovered_bases)
    read_width = prod(recovered_bases).bit_length() - 1
    assert decode(format(numeral, f"0{read_width}b"), j) == permutation
    assert len(repaired[0]) == 26 * (4 * j - 2 + t) + 4
    return t


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    count = 0
    for j in range(1, 9):
        for permutation in permutations(range(j)):
            assert decode(encode(permutation) + "0000", j) == permutation
            count += 1

    rng = Random(913)
    j = 128
    simple = tuple((i + j // 2) % j for i in range(j))
    half = j // 2
    high = list(range(half, j))
    low = list(range(half))
    rng.shuffle(high)
    rng.shuffle(low)
    complex_order = tuple(high + low)
    assert all(i != t for i, t in enumerate(complex_order))
    assert native_round_trip(simple, rng) == 0
    added = native_round_trip(complex_order, rng)
    assert added > 0
    print(f"{count} sweep inscriptions decoded; both {j}-contact sphere actions "
          f"fully unwelded and recovered, using 0 and {added} extra modules.")


if __name__ == "__main__":
    main()
