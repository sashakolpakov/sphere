"""Check the barbell genus and binary-rank estimates after erasing long cycles."""

from functools import lru_cache
from itertools import permutations
from math import factorial

from verify_four_comparisons_for_paired_doublets import binary_rank, components, compose, cycles, inverse


def barbell(clock, reading):
    transport = compose(inverse(clock), reading)
    page = compose(inverse(transport), compose(reading, transport))
    rows = [(i + 1, transport[i] + 1, page[i] + 1) for i in range(len(clock))]
    nullity = len(clock) - binary_rank(rows)
    euler_defect = len(clock) + 1 - len(cycles(page)) - len(cycles(compose(page, clock)))
    assert euler_defect >= 0 and euler_defect % 2 == 0
    return transport, page, euler_defect // 2, nullity


@lru_cache(maxsize=None)
def involution_bound(reading):
    degree = len(reading)
    clock = [(i + 1) % degree for i in range(degree)]
    transport, page, source_genus, nullity = barbell(clock, reading)
    a = compose(reading, page)
    b = compose(clock, page)
    c = compose(page, compose(inverse(b), page))
    p = compose(a, compose(b, inverse(a)))
    cube = compose(a, compose(a, a))
    assert compose(p, c) == cube
    assert compose(reading, compose(c, reading)) == inverse(p)

    maps = len(set(components(p, c)))
    nodes = len(set(components(c, reading)))
    joins = len(set(components(a, reading)))
    ports = len(set(components(cube, reading)))
    cycle_rank = ports - nodes - joins + 1
    twice_genus = 2 * maps + degree - len(cycles(p)) - len(cycles(c)) - len(cycles(cube))
    assert twice_genus >= 0 and twice_genus % 2 == 0
    map_genus = twice_genus // 2
    assert cycle_rank >= 0 and cycle_rank + map_genus <= nullity + 2 * source_genus
    return transport, page, source_genus, nullity, cycle_rank + map_genus


def check(clock, reading):
    changed = sum(reading[reading[i]] != i for i in range(len(clock)))
    shortened = tuple(
        image if reading[image] == i else i for i, image in enumerate(reading)
    )
    t, z, genus, nullity = barbell(clock, reading)
    t0, z0, genus0, nullity0, complexity = involution_bound(shortened)
    different_rows = sum((i, j) != (k, l) for i, j, k, l in zip(t, z, t0, z0))
    assert different_rows <= 4 * changed and abs(nullity0 - nullity) <= different_rows
    assert abs(genus0 - genus) <= 3 * changed
    assert complexity <= nullity + 2 * genus + 10 * changed
    return genus == 0 and nullity == 0


if __name__ == '__main__':
    for degree in range(1, 9):
        clock = [(i + 1) % degree for i in range(degree)]
        passing_binary = sum(check(clock, reading) for reading in permutations(range(degree)))
        print(f'degree {degree}, {factorial(degree)} readings, {passing_binary} planar with zero binary nullity')
