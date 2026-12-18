"""Check variable positive runs against counts of lifts to S3."""

from itertools import permutations, product
from math import gcd

S3 = tuple(permutations(range(3)))
MULT = tuple(tuple(S3.index(tuple(left[i] for i in right)) for right in S3)
             for left in S3)


def parameters(lengths):
    d = len(lengths)
    end = [(i + ell) % d for i, ell in enumerate(lengths)]
    seen = set()
    cycles = []
    for start in range(d):
        trail = {}
        i = start
        while i not in seen and i not in trail:
            trail[i] = len(trail)
            i = end[i]
        if i in trail:
            cycle = tuple(trail)[trail[i]:]
            total = sum(lengths[j] for j in cycle)
            assert total % d == 0
            cycles.append(total // d)
        seen.update(trail)
    return len(cycles), gcd(*cycles)


def predicted_count(lengths):
    components, exponent = parameters(lengths)
    torsion = 0
    for g in range(6):
        result = 0
        for _ in range(exponent):
            result = MULT[result][g]
        torsion += result == 0
    return 6 ** (components - 1) * torsion


def actual_count(lengths):
    d = len(lengths)
    total = 0
    for assignment in product(range(6), repeat=d):
        for start, ell in enumerate(lengths):
            word = 0
            for step in range(1, ell + 1):
                word = MULT[word][assignment[(start + step) % d]]
            if word:
                break
        else:
            total += 1
    return total


if __name__ == "__main__":
    checked = 0
    for degree, max_length in ((1, 8), (2, 6), (3, 4), (4, 3)):
        for lengths in product(range(1, max_length + 1), repeat=degree):
            assert actual_count(lengths) == predicted_count(lengths)
            checked += 1
    print(f"Verified the winding formula on {checked} length profiles using S3.")
