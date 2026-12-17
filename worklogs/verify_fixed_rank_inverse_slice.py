"""Independent finite checks for the bridge estimate and monogon-tree inventory."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, factorial, perm

from verify_inverse_slice_core_states import (
    cap_costs, concatenate, face_frame, matching_edges, trace,
)


def check_switches():
    faces, turns = face_frame()
    folds = [cap for cap, cost in cap_costs(faces, turns).items() if cost == 0]
    steps = []
    for left, right in product(folds, repeat=2):
        edges = turns + matching_edges(left, faces[2]) + matching_edges(right, faces[3])
        for phase in range(3):
            far = [faces[1][(phase-i) % 3] for i in range(3)]
            steps.append(trace(12, edges, list(faces[0]) + far))
    blocked = sum(max(concatenate(a, b)[:3]) < 3 for a, b in product(steps, repeat=2))
    assert (len(steps), blocked) == (27, 90)
    turn = dict(turns + [(b, a) for a, b in turns])
    for a, b in product(faces, repeat=2):
        if a == b:
            continue
        count = sum(any(turn[i] == b[(phase-j) % 3] for j, i in enumerate(a))
                    for phase in range(3))
        assert count == 1
    return blocked


def monogon_mass(n, r):
    return Fraction(36 * 9**n * comb(n, r) * comb(3*n - 2*r, n - 2),
                    (n - 1) * 3**r)


def by_labelled_trees(n):
    # Enumerate actual Prüfer words. The local polynomial chooses a loop or leaves
    # the spare slots folded, after reserving the ordered incident tree faces.
    stocks = Counter()
    for word in product(range(n), repeat=n-2):
        coefficients = [1]
        for vertex in range(n):
            degree = 1 + word.count(vertex)
            if degree > 4:
                coefficients = []
                break
            spare = 4 - degree
            plain = perm(4, degree) * 3**spare
            loop = perm(4, degree) * comb(spare, 2) * 3**(spare-2) if spare >= 2 else 0
            new = [0] * (len(coefficients) + 1)
            for r, count in enumerate(coefficients):
                new[r] += count * plain
                new[r+1] += count * loop
            coefficients = new
        for r, count in enumerate(coefficients):
            stocks[r] += count * 3**(n-1)
    centralizer = 12**(n-1) * factorial(n-1)
    return [Fraction(stocks[r], centralizer) for r in range(n+1)]


if __name__ == '__main__':
    print('Zero-through pairs among 729 ordered bare steps:', check_switches())
    for n in range(2, 7):
        masses = by_labelled_trees(n)
        assert masses == [monogon_mass(n, r) for r in range(n+1)]
        assert all(m.denominator == 1 for m in masses)
        print(n, [int(m) for m in masses])
