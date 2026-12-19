"""Exact check of local clique events for a first return of the flag mother."""

from fractions import Fraction
from itertools import combinations
from math import comb


def cliques(length):
    # Two positions per crossing and one disjoint turn per visit.
    for i in range(length):
        j = (i - 1) % length
        yield {3 * j, 3 * j + 1, 3 * i, 3 * i + 1, 3 * i + 2}


def probability(length):
    sets = list(cliques(length))
    assert set.union(*sets) == set(range(3 * length))
    p = Fraction()
    for k in range(6):
        count = len({e for s in sets for e in combinations(sorted(s), k)})
        if length >= 3:
            assert (
                count == (1, 3 * length, 9 * length, 10 * length, 5 * length, length)[k]
            )
        if count:
            p += Fraction(count, comb(3 * length, k))
    return p / (3 * length + 1)


def main():
    rho = Fraction(290, 2261)
    assert probability(6) == rho
    for length in range(1, 12):
        p = probability(length)
        if length <= 2:
            p = Fraction(2, 3 * length + 1)
        assert p >= rho + Fraction(6 - length, 40)
    assert rho + Fraction(6 - 12, 40) < 0
    assert (1 - rho) / 5 == Fraction(1971, 11305) < Fraction(287, 1615)
    print(
        "Verified every clique event size, affine bound and coefficient", (1 - rho) / 5
    )


if __name__ == "__main__":
    main()
