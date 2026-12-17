"""Check the binary defect inequalities and a mixed facial-selection witness."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_four_comparisons_for_paired_doublets import (
    components, compose, cycles, first_return, trivial_by_elimination,
)
from verify_mirror_station_permutation_criterion import binary_rank, random_noncrossing


def vector(letters):
    result = 0
    for letter in letters:
        result ^= 1 << (abs(letter) - 1)
    return result


def table(pairs, flips):
    size = 4 * len(pairs)
    partner = list(range(size))
    visible_partner = list(range(size))
    heights = [0] * size
    for label, ((left, right), flip) in enumerate(zip(pairs, flips), 1):
        for lane in (0, 1):
            i, j = 2 * left + lane, 2 * right + (lane ^ flip)
            partner[i], partner[j] = j, i
            if flip:
                visible_partner[i], visible_partner[j] = j, i
            heights[i], heights[j] = label, -label
    return partner, visible_partner, heights


def rows(permutation, weights):
    return [[weights[i] for i in cycle] for cycle in cycles(permutation)]


def rank(words):
    return binary_rank(map(vector, words))


def check_straight(pairs, page):
    h = len(pairs)
    partner, _, heights = table(pairs, [0] * h)
    adjacent = [i ^ 1 for i in range(4 * h)]
    b = len(cycles(page))
    faces = cycles(compose(page, partner))
    m = len(set(components(page, partner)))
    p = len(set(components(page, adjacent)))
    q_components = len(set(components(page, adjacent, partner)))
    tracks = [2 * (abs(x) - 1) + i % 2 + 1 for i, x in enumerate(heights)]
    y = rank(rows(compose(page, partner), tracks))
    defect = h - rank(rows(compose(page, partner), heights))
    twice_genus = 2 * m - b + 2 * h - len(faces)
    assert twice_genus % 2 == 0
    assert 0 <= twice_genus // 2 <= h - y <= defect
    q_rank = h - m + q_components
    face_rank = rank(rows(compose(page, adjacent), heights))
    beta = q_rank - face_rank
    assert 0 <= beta and 0 <= p - q_components
    assert beta + p - q_components <= defect


def check_erasure(pairs, flips, page):
    h = len(pairs)
    partner, guards, heights = table(pairs, flips)
    visible = {i + 1 for i in range(h) if flips[i]}
    restricted_heights = [x if abs(x) not in visible else 0 for x in heights]
    initial = rows(compose(page, partner), restricted_heights)
    retained = [i for i, x in enumerate(restricted_heights) if x]
    shortened = first_return(page, retained)
    straight = first_return(partner, retained)
    final = rows(compose(shortened, straight), [heights[i] for i in retained])
    def compact_rank(words):
        return binary_rank(vector([x for x in w if x]) for w in words)
    assert compact_rank(initial) - rank(final) <= 2 * len(visible)
    return first_return(compose(page, guards), retained), retained


def mixed_example():
    pairs = [(0, 5), (1, 3), (2, 4)]
    flips = [0, 1, 0]
    page = [0, 2, 3, 4, 11, 6, 7, 8, 5, 10, 9, 1]
    partner, _, heights = table(pairs, flips)
    k = list(range(1, 12)) + [0]
    full = rows(compose(k, partner), heights) + rows(compose(page, partner), heights)
    assert trivial_by_elimination(full, 3)
    rotation, retained = check_erasure(pairs, flips, page)
    adjacent = [i ^ 1 for i in range(len(retained))]
    signed_edges = [abs(heights[i]) * (-1 if i % 2 else 1) for i in retained]
    faces = rows(compose(rotation, adjacent), signed_edges)
    assert faces == [[1, 3, 1, -1], [3], [-3, -1, -3]]
    assert rank(faces) == 2
    for size in range(len(faces) + 1):
        for subset in combinations(faces, size):
            counts = Counter(abs(x) for row in subset for x in row)
            assert max(counts.values(), default=0) > 2 or rank(subset) < 2
    assert rank([[1, 3], [3]]) == 2


if __name__ == '__main__':
    mixed_example()
    rng = Random(28161)
    for _ in range(6000):
        h = rng.randint(1, 10)
        names = rng.sample(range(2 * h), 2 * h)
        pairs = list(zip(names[::2], names[1::2]))
        page = random_noncrossing(4 * h, rng)
        check_straight(pairs, page)
        check_erasure(pairs, [rng.randrange(2) for _ in pairs], page)
    print('Verified the mixed example and 6,000 straight/mixed defect comparisons.')
