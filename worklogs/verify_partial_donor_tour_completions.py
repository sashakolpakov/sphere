"""Exhaustively compare full donor tours and their contracted completions."""

from fractions import Fraction
from itertools import combinations, permutations
from math import factorial


def successor(tour):
    result = list(tour)
    for index, site in enumerate(tour):
        result[site] = tour[(index + 1) % len(tour)]
    return tuple(result)


def is_one_cycle(mapping):
    site = 0
    for length in range(1, len(mapping) + 1):
        site = mapping[site]
        if site == 0:
            return length == len(mapping)
    return False


def returns_on(tour, free_sites):
    # The true donor matching names the two sets of sites in the same order.
    return successor(tuple(free_sites.index(site) for site in tour if site in free_sites))


def check_stock(maximum_size):
    trials = 0
    for size in range(1, maximum_size + 1):
        first = tuple(range(size))
        first_map = successor(first)
        for tail in permutations(first[1:]):
            second = (0,) + tail
            second_map = successor(second)
            for width in range(1, size + 1):
                for free in combinations(first, width):
                    red, blue = returns_on(first, free), returns_on(second, free)
                    difference = [0] * width
                    for start, end in enumerate(red):
                        difference[end] = blue[start]
                    valid = 0
                    for matching in permutations(range(width)):
                        whole = list(first)
                        for site, index in zip(free, matching):
                            whole[site] = free[index]
                        full_tours = tuple(
                            is_one_cycle(tuple(turn[target] for target in whole))
                            for turn in (first_map, second_map)
                        )
                        h = tuple(red[target] for target in matching)
                        contracted = is_one_cycle(h), is_one_cycle(tuple(difference[i] for i in h))
                        if full_tours != contracted:
                            raise ValueError((size, second, free, matching))
                        valid += all(full_tours)
                        trials += 1
                    moved = sum(i != j for i, j in enumerate(difference))
                    cycles = factorial(width - 1)
                    lower = Fraction(2 * cycles, moved + 2)
                    upper = min(cycles, Fraction(58 * cycles, 29 * moved + 19))
                    if not lower <= valid <= upper:
                        raise ValueError((difference, valid, lower, upper))
    return trials


if __name__ == "__main__":
    count = check_stock(6)
    print(f"Verified both tour decisions on {count:,} partial-matching completions.")
