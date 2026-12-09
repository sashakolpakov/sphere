"""Exact check of the base-interval formulas against the existing packet generator.

This enumerates complete pivot arrays, reads only the generator's slot birth
heights, and reconstructs their interval trees. It is not a growth fit.
"""
from collections import Counter
from fractions import Fraction
from itertools import product

from complementary_packet_cuts import generate


def check(height, siblings):
    _, _, gates = generate(height, siblings=siblings)
    free = [(lo, depth, address) for lo, depth, address, _ in gates
            if siblings == 'free' or not lo & (1 << depth)]
    domains = [range(1, height-depth+2) for _, depth, _ in free]
    counts = Counter()
    total_cost = arrays = 0
    bases = 1 << height
    for values in product(*domains):
        code = dict(zip(free, values))
        _, levels, _ = generate(height, siblings=siblings,
                                choose=lambda lo, d, a, r: code[lo, d, a])
        for b in range(bases):
            todo = [levels[b*height:(b+1)*height]]
            while todo:
                interval = todo.pop()
                if not interval:
                    continue
                first = min(interval)
                assert interval.count(first) == 1
                pivot = interval.index(first)
                counts[len(interval)] += 1
                total_cost += len(interval)
                todo.extend((interval[:pivot], interval[pivot+1:]))
        arrays += 1
    harmonic = sum((Fraction(1, k) for k in range(1, height+1)), Fraction())
    expected = bases * (2*(height+1)*harmonic - 3*height)
    assert Fraction(total_cost, arrays) == expected
    for k in range(1, height):
        assert Fraction(counts[k], arrays) == Fraction(2*bases*(height+1),
                                                     (k+1)*(k+2))
    assert counts[height] == bases*arrays
    return dict(height=height, siblings=siblings, arrays=arrays,
                mean_width_sum=str(expected),
                mean_interval_counts={k: str(Fraction(counts[k], arrays))
                                      for k in range(1, height+1)})


if __name__ == '__main__':
    for height in (1, 2, 3):
        for convention in ('free', 'equal', 'opposite'):
            print(check(height, convention))
