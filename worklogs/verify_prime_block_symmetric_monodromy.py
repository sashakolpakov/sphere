"""Check the prime symmetric-block construction on the boundary of a 4-simplex."""

from collections import Counter
from itertools import combinations, permutations
from math import isqrt


def simplex_chambers():
    """Return four black-to-white matchings between maximal flags."""
    shores = [[], []]
    for flag in permutations(range(5)):
        parity = sum(a > b for i, a in enumerate(flag) for b in flag[i + 1 :]) % 2
        shores[parity].append(flag)
    white_index = {flag: i for i, flag in enumerate(shores[1])}
    matchings = []
    for colour in range(4):
        matching = []
        for flag in shores[0]:
            adjacent = list(flag)
            adjacent[colour], adjacent[colour + 1] = adjacent[colour + 1], adjacent[colour]
            matching.append(white_index[tuple(adjacent)])
        matchings.append(matching)
    return matchings


def insert_melon(matchings, colour, black):
    fresh = len(matchings[0])
    white = matchings[colour][black]
    for matching in matchings:
        matching.append(fresh)
    matchings[colour][black] = fresh
    matchings[colour][fresh] = white


def recover(matchings):
    """Detect inserted pairs without knowing their indices or insertion order."""
    pairs = {}
    missing_colours = Counter()
    for black in range(len(matchings[0])):
        ends = [matching[black] for matching in matchings]
        for white, multiplicity in Counter(ends).items():
            if multiplicity == 3:
                missing = next(colour for colour, other in enumerate(ends) if other != white)
                pairs[white] = black, missing
                missing_colours[missing] += 1
    removed_black = {black for black, _ in pairs.values()}
    survivor_order = sorted(set(range(len(matchings[0]))) - removed_black)
    recovered = []
    for colour, matching in enumerate(matchings):
        restored = []
        for black in survivor_order:
            white = matching[black]
            while white in pairs:
                partner, missing = pairs[white]
                assert colour == missing
                white = matching[partner]
            restored.append(white)
        recovered.append(restored)
    return missing_colours, recovered


def two_colour_return(matchings, first, second):
    back = {white: black for black, white in enumerate(matchings[second])}
    return [back[white] for white in matchings[first]]


def cycle_type(permutation):
    remaining = set(range(len(permutation)))
    profile = Counter()
    while remaining:
        point = start = next(iter(remaining))
        length = 0
        while point in remaining:
            remaining.remove(point)
            point = permutation[point]
            length += 1
        assert point == start
        profile[length] += 1
    return profile


def signs_of_two_colour_returns(matchings):
    signs = []
    for i, j in combinations(range(4), 2):
        word = two_colour_return(matchings, i, j)
        signs.append((len(word) - sum(cycle_type(word).values())) % 2)
    return signs


def main():
    original = simplex_chambers()
    m = len(original[0])
    p = next(i for i in range(m + 7, 2 * (m + 6)) if all(i % q for q in range(2, isqrt(i) + 1)))
    assert recover(original)[0] == {}
    assert cycle_type(two_colour_return(original, 0, 2)) == {2: m // 2}
    assert signs_of_two_colour_returns(original) == [0, 0, 0, 0, 0, 0]
    matchings = [matching.copy() for matching in original]
    counts = {0: 1, 1: 2, 3: p - m - 3}
    for colour, count in counts.items():
        for _ in range(count):
            insert_melon(matchings, colour, 0)
    assert all(sorted(matching) == list(range(p)) for matching in matchings)
    observed_counts, restored = recover(matchings)
    assert observed_counts == counts
    assert restored == original
    assert signs_of_two_colour_returns(matchings) == [1, 1, 1, 0, 0, 0]
    signatures = {tuple(observed_counts[c] for c in order) for order in permutations(range(4))}
    assert len(signatures) == 24
    word = two_colour_return(matchings, 0, 2)
    assert cycle_type(word) == {3: 1, 2: m // 2 - 1, 1: p - m - 1}
    assert cycle_type([word[x] for x in word]) == {3: 1, 1: p - 3}
    generators = [two_colour_return(matchings, i, 0) for i in range(1, 4)]
    orbit = {0}
    frontier = [0]
    while frontier:
        x = frontier.pop()
        for generator in generators:
            y = generator[x]
            if y not in orbit:
                orbit.add(y)
                frontier.append(y)
    assert len(orbit) == p
    print(f"{m} sheets expanded to prime {p}; squared return is one 3-cycle; full table recovered.")


if __name__ == "__main__":
    main()
