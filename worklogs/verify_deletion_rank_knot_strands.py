"""Check both bank sorts, exact deletion inventories and inscription in unwelded sheets."""

from itertools import permutations
from math import factorial, prod
from random import Random

from verify_burst_marks_in_sheet_actions import (
    check_monodromy, check_plat, orbits, pack, read_action, rename, unpack, unweld, welded_action,
)


def radices(bounds):
    return [min(len(bounds) - i, 2 * b) for i, b in enumerate(bounds)]


def encode(permutation, bounds):
    waiting = list(range(len(bounds)))
    digits = []
    for p, b, q in zip(permutation, bounds, radices(bounds), strict=True):
        offset = waiting.index(p)
        gap = len(waiting) - q
        if gap and b <= offset < b + gap:
            return None
        digits.append(offset - gap if offset >= b + gap else offset)
        waiting.pop(offset)
    return pack(digits, radices(bounds))


def decode(numeral, bounds):
    waiting = list(range(len(bounds)))
    moduli = radices(bounds)
    permutation = []
    for digit, b, q in zip(unpack(numeral, moduli), bounds, moduli, strict=True):
        offset = digit + len(waiting) - q if digit >= b else digit
        permutation.append(waiting.pop(offset))
    return tuple(permutation)


def check_port(permutation):
    j = len(permutation)
    left = [1 + sum(v < p for v in permutation[i+1:]) for i, p in enumerate(permutation)]
    right = [j-i+1-r for i, r in enumerate(left)]
    side = [a <= b for a, b in zip(left, right)]
    colours = [0] * j
    for i in reversed(range(j)):
        colours[i] = 1 + max((colours[k] for k in range(i+1, j) if side[k] == side[i]
                              and (permutation[k] < permutation[i]) == side[i]), default=0)
        assert colours[i] <= min(left[i], right[i])
    target_class = {p: (side[i], colours[i]) for i, p in enumerate(permutation)}
    result = [None] * j
    for cls in set(target_class.values()):
        sources = [i for i in range(j) if (side[i], colours[i]) == cls]
        targets = [p for p in range(j) if target_class[p] == cls]
        if not cls[0]:
            targets.reverse()
        for i, p in zip(sources, targets, strict=True):
            result[i] = p
    assert tuple(result) == permutation


def native_case(j, width, rng):
    bounds = [width] * j
    allowed = prod(radices(bounds))
    bank = [28] * (2*j-2)
    assert allowed <= prod(bank)
    numeral = rng.randrange(allowed)
    expected = decode(numeral, bounds)
    check_port(expected)
    action, modules = welded_action(unpack(numeral, bank), expected, None, ())
    renamed = rename(action, rng)
    *_, before, cuts = read_action(renamed, j)
    assert before == expected and len(cuts) == j
    after = rename(unweld(renamed, cuts), rng)
    seen, chain, marks, remaining, cuts = read_action(after, j)
    assert chain is None and not marks and remaining is None and not cuts
    assert decode(pack(seen, bank), bounds) == expected
    assert len(after[0]) == 26*(4*j-2)+4
    if j <= 128:
        check_monodromy(after, modules, 0)
        check_plat(after)
    else:
        # Test the orders fixing the long braid boxes by a linear orbit pass.
        # Equal-colour boxes fix their tuples directly.
        a, b, c = after
        assert len(orbits(after)) == 1
        assert all(sum(i < v for i, v in enumerate(row)) == 9*modules+1 for row in after)
        for first, second, power in ((a, b, 9), (b, c, 105)):
            product = tuple(first[v] for v in second)
            lengths = [len(orbit) for orbit in orbits((product,))]
            assert all(power % length == 0 for length in lengths)
            if power == 105:
                assert lengths.count(7) == 1 and set(lengths) <= {1, 3, 5, 7}


def main():
    total = 0
    for j in range(1, 9):
        schedules = ([1]*j, [2]*j, [1+i%3 for i in range(j)], [j]*j)
        ranked = [set() for _ in schedules]
        deadlines = [min(j, i + 1 + i//3) for i in range(j)]
        ferrers = 0
        for p in permutations(range(j)):
            total += 1
            check_port(p)
            ferrers += all(v < limit for v, limit in zip(p, deadlines))
            for bounds, numerals in zip(schedules, ranked):
                n = encode(p, bounds)
                if n is not None:
                    assert n not in numerals and decode(n, bounds) == p
                    numerals.add(n)
        assert ferrers == prod(limit-i for i, limit in enumerate(deadlines))
        assert all(len(nums) == prod(radices(bounds)) for bounds, nums in zip(schedules, ranked))
    assert factorial(2048) < 784**2047 and factorial(4096) > 784**4095
    rng = Random(38149)
    native_case(128, 8, rng)
    native_case(1024, 392, rng)
    print(f'{total} permutations checked; native 128- and 1024-contact matches recovered with no added modules')


if __name__ == '__main__':
    main()
