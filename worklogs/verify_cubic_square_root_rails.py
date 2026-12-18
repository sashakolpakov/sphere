"""Check cubic square-root registrations from the literal sheet permutations."""

from fractions import Fraction
from itertools import permutations
from math import comb, factorial

from verify_modular_corner_returns import cycles


def inverse(table):
    result = [0] * len(table)
    for i, j in enumerate(table):
        result[j] = i
    return result


def product(left, right):
    return [left[i] for i in right]


def distance(left, right):
    return len(left) - len(cycles(product(left, inverse(right))))


def check(first, second):
    h = len(first)
    macro = list(first) + [h + j for j in second]
    n = 18 * h

    def site(rail, index, phase):
        return 9 * index + 3 * (phase % 3) + rail

    root = [None] * n
    weight = [0] * n
    for i, j in enumerate(macro):
        value = i + 1 if i < h else -second[i - h] - 1
        for t in range(3):
            source = site(0, i, t)
            target = site(1, j, t + 2)
            root[source] = target
            root[target] = site(0, i, t + 1)
            weight[source] = value
            weight[target] = -value
    for j in range(3 * h):
        source = 3 * j + 2
        target = 3 * (3 * h + (j + 2) % (3 * h)) + 2
        root[source] = target
        root[target] = 3 * ((j + 1) % (3 * h)) + 2

    clock = [(i + 1) % n for i in range(n)]
    half_clock = [(i // (9 * h)) * 9 * h + (i + 1) % (9 * h)
                  for i in range(n)]
    cuts = [(j - 3) % n for j in product(root, root)]
    half_cuts = list(range(n))
    for i in range(2 * h):
        for rail in (0, 1):
            half_cuts[site(rail, i, 2)] = site(
                rail, (i // h) * h + (i - 1) % h, 2)

    assert distance(cuts, list(range(n))) == 4 * h - 1
    assert distance(cuts, half_cuts) == 3 and distance(clock, half_clock) == 1
    conjugate = product(inverse(clock), root)
    head = product(conjugate, inverse(cuts))
    assert conjugate == product(clock, product(
        product(clock, inverse(head)), inverse(clock)))
    half_conjugate = product(inverse(half_clock), root)
    half_head = product(half_conjugate, inverse(half_cuts))
    assert len(cycles(half_conjugate)) == 4 * h + 1
    assert len(cycles(half_head)) == h + 4
    assert len(cycles(conjugate)) in (4 * h, 4 * h + 2)
    assert len(cycles(head)) >= h

    first_back = inverse(first)
    second_back = inverse(second)
    for successor, weight_at, is_head in (
        (half_conjugate, weight, False),
        (half_head, [weight[i] for i in inverse(half_cuts)], True),
    ):
        for i in range(h):
            for t in range(3):
                delta = int(t == 0)
                advance = int(is_head and t == 2)
                first_tail = first_back[(i + advance) % h]
                second_tail = (first_tail + delta + advance) % h
                end = (second_back[second_tail] + delta - 1) % h
                x = site(1, i, t)
                signs = []
                for _ in range(4):
                    if weight_at[x]:
                        signs.append(weight_at[x])
                    x = successor[x]
                assert x == site(1, end, t)
                assert signs == [-first_tail - 1, second_tail + 1]

    # The rational proof allows an arbitrary x. Check the actual binary
    # constraints on all h independent x-coordinates, without pre-filling
    # any macro rows. Signs become immaterial in this characteristic.
    pivots = {}
    for successor, values in (
        (conjugate, weight), (head, [weight[i] for i in inverse(cuts)]),
    ):
        for orbit in cycles(successor):
            row = 0
            for j in orbit:
                if values[j]:
                    row ^= 1 << (abs(values[j]) - 1)
            while row:
                column = row.bit_length() - 1
                if column not in pivots:
                    pivots[column] = row
                    break
                row ^= pivots[column]
    assert h - len(pivots) >= h + 1 - len(cycles(first)) - len(cycles(second)) - 5


def class_count(h):
    u = h // 3
    hook_sum = sum(Fraction((-1) ** r * comb(u - 1, r // 3) ** 2,
                            comb(h - 1, r)) for r in range(h))
    return Fraction(factorial(h), 3 ** (2 * u) * factorial(u) ** 2) * hook_sum


if __name__ == '__main__':
    total = 0
    for h in (1, 3, 5, 7, 9):
        cubic_count = 0
        for first in permutations(range(h)):
            if any(first[first[first[i]]] != i for i in range(h)):
                continue
            back = inverse(first)
            second = [back[(i - 1) % h] for i in range(h)]
            if any(second[second[second[i]]] != i for i in range(h)):
                continue
            check(first, second)
            total += 1
            if all(first[i] != i and second[i] != i for i in range(h)):
                cubic_count += 1
        if h % 3 == 0:
            assert cubic_count == class_count(h)
    print(f'Checked {total} cubic clock pairs through h=9.')
