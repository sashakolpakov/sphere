"""Check normalized clock four-cycles and stable weight-grading orders.

Standard library.  Imports the independently implemented literal stack
flow.  Exhausts all square bits through depth six, and checks three fixed
patterns at depths seven and eight.  Checks the exact grading order
through fourteen bits.  No topology or tetrahedron counts are tested.
Run: python3 -B worklogs/verify_clock_weight_normalization.py
"""

from __future__ import annotations

import json
from functools import cache
from itertools import product
from math import comb, prod

from verify_clock_flow_ribbon import gate_list, two_token_execute, two_token_squares


def falling(x, length):
    return prod(x - i for i in range(length))


def normalized_cycles(depth):
    gates = gate_list(depth)
    result = []
    for square in two_token_squares(depth):
        j, first, _ = gates[next(iter(square))]
        outside = first & ~(15 << j)

        def traveller(x, j=j):
            return ((x & ((1 << j) - 1)) << 1) | 1 | (x & ~((1 << (j + 1)) - 1))

        cycle = (
            outside | (5 << j),
            traveller(outside | (3 << j)),
            traveller(outside | (9 << j)),
            outside | (10 << j),
        )
        assert len(set(cycle)) == 4
        assert len({x.bit_count() for x in cycle}) == 1
        assert cycle[0] % 2 == cycle[3] % 2 == 0
        assert cycle[1] % 4 == cycle[2] % 4 == 1
        result.append(cycle)
    return result


def verify_normalization():
    cases = 0
    for depth in range(4, 9):
        width = 1 << (depth + 1)
        cycles = normalized_cycles(depth)
        baseline, _ = two_token_execute(depth, (0,) * len(cycles))
        for weight in range(depth + 2):
            actual = sum(c[0].bit_count() == weight for c in cycles)
            expected = (
                ((depth - 1) // 3) * comb(depth - 4, weight - 2)
                if 0 <= weight - 2 <= depth - 4
                else 0
            )
            assert actual == expected
            if depth >= 4:
                assert actual * falling(depth + 1, 5) == (
                    ((depth - 1) // 3)
                    * comb(depth + 1, weight)
                    * falling(weight, 2)
                    * falling(depth + 1 - weight, 3)
                )
        codes = (
            list(product((0, 1), repeat=len(cycles)))
            if depth <= 6
            else [
                (0,) * len(cycles),
                (1,) * len(cycles),
                tuple(i % 2 for i in range(len(cycles))),
            ]
        )
        for code in codes:
            image = list(range(width))
            for bit, cycle in zip(code, cycles):
                if bit:
                    old = [image[x] for x in cycle]
                    for i, x in enumerate(cycle):
                        image[x] = old[(i + 1) % 4]
            literal, _ = two_token_execute(depth, code)
            assert literal == tuple(image[x] for x in baseline)
            assert all(image[x].bit_count() == x.bit_count() for x in range(width))
            cases += 1
    return cases


@cache
def grading(bits):
    if bits <= 1:
        return tuple(range(1 << bits))
    a, b = bits // 2, bits - bits // 2
    left, right = grading(a), grading(b)
    # The first two recursive ports and within-high-weight transposes.
    packets = {}
    for i in range(a + 1):
        for j in range(b + 1):
            packets[i, j] = tuple(
                (x, y)
                for x in left
                if x.bit_count() == i
                for y in right
                if y.bit_count() == j
            )
            assert len(packets[i, j]) == comb(a, i) * comb(b, j)
    output = []
    for weight in range(bits + 1):
        # Coarse weight-pair reordering, followed by cabled P_a^{-1}.
        high_packets = {}
        for i in range(a + 1):
            j = weight - i
            if not 0 <= j <= b:
                continue
            for x, y in packets[i, j]:
                high_packets.setdefault(x, []).append(y)
        for x in range(1 << a):
            ys = high_packets.get(x, [])
            j = weight - x.bit_count()
            assert len(ys) == (comb(b, j) if 0 <= j <= b else 0)
            assert ys == sorted(ys)
            output.extend((x << b) | y for y in ys)
    assert output == sorted(range(1 << bits), key=lambda x: (x.bit_count(), x))
    return tuple(output)


def main():
    cases = verify_normalization()
    for bits in range(1, 15):
        grading(bits)
    print(
        json.dumps(
            {
                "literal_flow_comparisons": cases,
                "grading_widths_checked": 14,
                "largest_grading_population": 1 << 14,
                "scope": "Permutation identities only; no mesh or sphere tests.",
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
