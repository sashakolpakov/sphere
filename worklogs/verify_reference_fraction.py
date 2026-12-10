"""Check the spanning-tree fraction against actual reference-spliced contour permutations."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, lcm, prod

from verify_alternating_johansson_pairs import cycles
from verify_four_meridians_on_product_trees import determinant
from verify_reference_euler_tour_splices import (
    FORWARD,
    append_bead,
    beads,
    contour_step,
    read_contour,
)


def contour(rows):
    successors = []
    for v in range(len(rows[0])):
        for arrival in range(3):
            w, phase = contour_step(rows, (v, arrival))
            successors.append(3 * w + phase)
    return tuple(successors)


def tree_sum(rows, schedule):
    successors = contour(rows)
    n = len(successors)
    matrix = [[Fraction(j == target) for j in range(n)] for target in successors]
    for v, a, b, weight in reversed(schedule):
        i, j = 3 * v + a, 3 * v + b
        first, second = matrix[i], matrix[j]
        matrix[i] = [
            (x + weight * y) / (1 + weight) for x, y in zip(first, second, strict=True)
        ]
        matrix[j] = [
            (y + weight * x) / (1 + weight) for x, y in zip(first, second, strict=True)
        ]
    laplacian = [[int(i == j) - matrix[i][j] for j in range(1, n)] for i in range(1, n)]
    scales = [lcm(*(value.denominator for value in row)) for row in laplacian]
    integral = [
        [int(v * scale) for v in row]
        for row, scale in zip(laplacian, scales, strict=True)
    ]
    return Fraction(determinant(integral), prod(scales)) * prod(
        1 + w for _, _, _, w in schedule
    )


def enumerate_splices(rows, schedule):
    types = beads()
    weighted = 0
    sizes = Counter()
    records = set()
    original = contour(rows)
    for selected in product((False, True), repeat=len(schedule)):
        routing = list(original)
        final = rows
        weight = 1
        for (v, a, b, u), use in zip(
            reversed(schedule), reversed(selected), strict=True
        ):
            if use:
                i, j = 3 * v + a, 3 * v + b
                routing[i], routing[j] = routing[j], routing[i]
                weight *= u
        for (v, a, b, _), use in zip(schedule, selected, strict=True):
            if use:
                phase = list(FORWARD)
                phase[a], phase[b] = phase[b], phase[a]
                (bead,) = types[tuple(phase)]
                final = append_bead(final, v, bead)
        assert len(cycles(contour(final))) == len(cycles(routing))
        if len(cycles(routing)) == 1:
            _, y = read_contour(final)
            assert y not in records
            records.add(y)
            sizes[sum(selected)] += 1
            weighted += weight
    assert weighted == tree_sum(rows, schedule)
    return sizes, weighted


def main():
    for m in (3, 4, 5):
        shift = tuple((i + 1) % m for i in range(m))
        rows = (shift, shift, tuple(range(m)))
        schedule = [(v, 0, 1, Fraction(2 + v, 3 + v)) for v in range(m)]
        schedule.extend([(0, 1, 2, Fraction(4, 7)), (0, 0, 2, Fraction(3, 11))])
        sizes, total = enumerate_splices(rows, schedule)
        print(
            f"{m} pairs, {len(cycles(contour(rows)))} original circuits: {sum(sizes.values())} routings; exact weight {total}"
        )
    for m in (3, 5, 7):
        shift = tuple((i + 1) % m for i in range(m))
        schedule = [(v, 0, 1, Fraction(1)) for v in range(m)]
        sizes, total = enumerate_splices((shift, shift, tuple(range(m))), schedule)
        assert sizes == {k: comb(m, k) for k in range(0, m + 1, 2)}
        assert total == 2 ** (m - 1)
    print("All even subset sizes and native contours agree at 3, 5 and 7 pairs.")


if __name__ == "__main__":
    main()
