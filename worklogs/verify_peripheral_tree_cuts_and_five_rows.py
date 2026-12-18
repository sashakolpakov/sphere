"""Test boundary edge recognition and the rank left by five bicoloured returns."""

from itertools import combinations
from random import Random

from verify_folded_double_star_packets import count, mul, parts
from verify_two_step_matching_rotation import cycles, inverse, mod_two_rank


def check_cuts(stages, rng):
    # Each vertex represents a cone, named by its address at the preceding split.
    addresses = [(k,) for k in range(4)]
    edges = set(combinations(addresses, 2))
    historical = set(addresses)
    for _ in range(stages):
        old = rng.choice(addresses)
        adjacent = sorted(y if x == old else x for x, y in edges if old in (x, y))
        assert len(adjacent) == 3
        fresh = [old + (k,) for k in range(3)]
        edges = {pair for pair in edges if old not in pair}
        edges.update(tuple(sorted((a, b))) for a, b in zip(adjacent, fresh))
        edges.update(combinations(fresh, 2))
        addresses = [x for x in addresses if x != old] + fresh
        historical.update(fresh)
    size = len(addresses)
    index = {x: i for i, x in enumerate(addresses)}
    expected = set()
    full = (1 << size) - 1
    for prefix in historical:
        cut = sum(1 << i for x, i in index.items() if x[:len(prefix)] == prefix)
        expected.update((cut, full ^ cut))
    masks = [(1 << index[x]) | (1 << index[y]) for x, y in edges]
    actual = set()
    for cut in range(1, full):
        crossings = sum((edge & cut).bit_count() == 1 for edge in masks)
        assert crossings >= 3
        if crossings == 3:
            actual.add(cut)
    assert actual == expected


def check_rows(rows):
    n = len(rows[0])
    ident, a, b, c = rows
    if parts(a, b, c) != 1:
        return False
    vectors = []
    for i, j in combinations(range(4), 2):
        if (i, j) == (2, 3):
            continue
        rotation = mul(inverse(rows[j]), rows[i])
        for orbit in cycles(rotation):
            support = sum(1 << x for x in orbit)
            vectors.append((support << (n * i)) | (support << (n * j)))
    actual = 2 * n + 1 - mod_two_rank(vectors)
    left, right = parts(a, b), parts(a, c)
    genus_left_doubled = 2 * left + n - count(a) - count(b) - count(mul(inverse(b), a))
    genus_right_doubled = 2 * right + n - count(a) - count(c) - count(mul(inverse(c), a))
    defect = count(a) - left - right + 1
    assert actual == defect + genus_left_doubled + genus_right_doubled
    return True


if __name__ == '__main__':
    rng = Random(92417)
    for expansions in range(6):
        check_cuts(expansions, rng)
    checked = 0
    for _ in range(700):
        size = rng.randrange(1, 26)
        ident = tuple(range(size))
        checked += check_rows([ident] + [rng.sample(ident, size) for _ in range(3)])
    print(f'All minimum cuts verified on six subtree expansions; checked {checked} connected five-row ranks.')
