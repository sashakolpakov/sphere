"""Recover joint 224-ary inscriptions from renamed sheet actions and physical combs."""

from itertools import permutations
from math import factorial, perm
from random import Random

from verify_forward_path_cuts_in_knot_covers import (
    modules,
    native_path,
    old_forward_cuts,
    read_comb,
    rename,
    unweld,
)


DIGITS = [(a, f, r) for a in range(1, 9) for f in range(1, 8) for r in range(f + 1, 9)]
INDEX = {triple: i for i, triple in enumerate(DIGITS)}


def rank_targets(assignment, k):
    choices = [t for t in range(len(assignment)) if t != assignment[0]]
    rank = 0
    for target in assignment[1 : k + 1]:
        rank = rank * len(choices) + choices.index(target)
        choices.remove(target)
    return rank


def unrank_targets(j, first, k, rank):
    choices = [t for t in range(j) if t != first]
    places = []
    for i in reversed(range(1, k + 1)):
        rank, digit = divmod(rank, j - i)
        places.append(digit)
    assert rank == 0
    return (first, *(choices.pop(digit) for digit in reversed(places)))


def sheet_order(action):
    _, _, _, distinguished = modules(action)
    _, b, c = action
    tripod = b[c[b[distinguished]]]
    ordered = [tripod]
    seen = {tripod}
    for sheet in ordered:
        for involution in action:
            other = involution[sheet]
            if other not in seen:
                ordered.append(other)
                seen.add(other)
    assert len(ordered) == len(action[0])
    return ordered


def physical_round_trip(assignment, k, limit, rng, flag_digit=False):
    j = len(assignment)
    rank = rank_targets(assignment, k)
    quotient, digits = divmod(rank // limit, 224**j)
    by_target = []
    for _ in range(j):
        digits, digit = divmod(digits, 224)
        by_target.append(DIGITS[digit])
    assert digits == 0
    m = 4 * j + 4
    slots = [by_target[target] for target in assignment]
    initial = rename(native_path(m, assignment, slots, True), rng)
    cuts, _, contacts = old_forward_cuts(initial, m, j, True)
    comb = unweld(initial, cuts)
    assert len(comb[0]) == 104 * j + 108
    assert all(comb[2][a] == b for a, b in contacts)
    if flag_digit:
        quotient, ordinal_sheet = divmod(quotient, len(comb[0]))
        flag = sheet_order(comb)[ordinal_sheet]
        # Replay this uniform renaming to carry the marked sheet with the action.
        transport = Random()
        transport.setstate(rng.getstate())
        names = list(range(len(comb[0])))
        transport.shuffle(names)
    scrambled = rename(comb, rng)
    first, tags, observed = read_comb(scrambled)
    assert not tags and first == assignment[0]
    ordinal = (quotient * len(comb[0]) + sheet_order(scrambled).index(names[flag])
               if flag_digit else quotient)
    for triple in reversed(observed):
        ordinal = 224 * ordinal + INDEX[triple]
    start = limit * ordinal
    stop = min(start + limit, perm(j - 1, k))
    assert start <= rank < stop <= start + limit
    assert unrank_targets(j, first, k, rank) == tuple(assignment[: k + 1])
    if limit == 1:
        assert start == rank
    return quotient


def main():
    assert len(INDEX) == 224
    assert factorial(610) <= 224**611 and factorial(611) > 224**612
    assert factorial(621) <= (104 * 622 + 108) * 224**622
    assert factorial(622) > (104 * 623 + 108) * 224**623
    rng = Random(20261212)
    count = 0
    for j in range(1, 6):
        for assignment in permutations(range(j)):
            assert physical_round_trip(assignment, j - 1, 1, rng) == 0
            count += 1
    for j, k, limit in ((611, 610, 1), (612, 611, 1), (612, 611, 3), (1024, 888, 1)):
        # Lexicographically last suffix forces a nonzero donor digit at the first failing width.
        assignment = (0, *range(j - 1, 0, -1))
        quotient = physical_round_trip(assignment, k, limit, rng)
        assert quotient > 0 if j == 612 and limit == 1 else quotient == 0
        count += 1
    assert perm(1023, 888) <= 224**1024 < perm(1023, 889)
    for j in (622, 623):
        assignment = (0, *range(j - 1, 0, -1))
        quotient = physical_round_trip(assignment, j - 1, 1, rng, flag_digit=True)
        assert (quotient == 0) == (j == 622)
        count += 1
    print(f"{count} renamed native comb round trips, including 611, 612, 622, 623 and 1,024 contacts")


if __name__ == "__main__":
    main()
