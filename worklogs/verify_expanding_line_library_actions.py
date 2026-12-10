#!/usr/bin/env python3
"""Small exact checks for the protected-line expander construction.

Dependencies: standard library and verify_line_cover_welds.py in this directory.
No files are written. Expansion and symmetric monodromy use the all-size
proof; this checks its finite certificates, not a sphere triangulation.
"""

import random
from collections import Counter
from itertools import permutations, product
from math import factorial, isqrt

from verify_line_cover_welds import (
    compose,
    cycle_permutation,
    cycles,
    grid,
    line_table,
    orbit_components,
)


def foata_weld(permutation):
    representatives = tuple(sorted(max(orbit) for orbit in cycles(permutation)))
    splice = cycle_permutation(len(permutation), representatives)
    result = compose(splice, permutation)
    assert len(cycles(result)) == 1
    return result, representatives


def margulis_permutations(size):
    identity = tuple(range(size))
    if size < 4:
        return (identity,) * 4
    width = isqrt(size)
    extra_count = size - width**2
    old_sites = tuple(range(0, 2 * extra_count, 2)) + tuple(
        range(2 * extra_count, size)
    )
    assert len(old_sites) == width**2
    result = []
    for axis, shift in product(range(2), repeat=2):
        permutation = list(identity)
        for old_index, source in enumerate(old_sites):
            x, y = divmod(old_index, width)
            if axis == 0:
                target = ((x + 2 * y + shift) % width) * width + y
            else:
                target = x * width + (y + 2 * x + shift) % width
            permutation[source] = old_sites[target]
        result.append(tuple(permutation))
    return tuple(result)


def donor_cycles(size):
    numerical = cycle_permutation(size, tuple(range(size)))
    donors = [numerical]
    rim_load = [1] * size
    for old in margulis_permutations(size):
        new, representatives = foata_weld(old)
        local_load = [0] * size
        for source, old_target in enumerate(old):
            current = new[source]
            if old_target not in representatives:
                assert current == old_target
            while current != old_target:
                previous = (current - 1) % size
                local_load[previous] += 1
                current = previous
        assert max(local_load, default=0) <= 1
        rim_load = [first + second for first, second in zip(rim_load, local_load)]
        donors.append(new)
    assert max(rim_load, default=0) <= 5
    assert all(len(cycles(donor)) == 1 for donor in donors)
    return tuple(donors)


def inflate(donor, block_size):
    size = len(donor) * block_size
    return tuple(
        value + 1
        if value % block_size < block_size - 1
        else block_size * donor[value // block_size]
        for value in range(size)
    )


def random_cycle(size, rng):
    word = list(range(size))
    rng.shuffle(word)
    return cycle_permutation(size, tuple(word))


def build_action(block_size, coarse_size, rng):
    q = block_size * coarse_size
    donors = donor_cycles(coarse_size)
    inflated = tuple(inflate(donor, block_size) for donor in donors)
    contexts = tuple(product(range(q), repeat=2))
    tables = []
    free_count = 0
    protected_counts = []
    for axis in range(3):
        choices = {}
        protected = 0
        for context in contexts:
            first, second = (value % block_size for value in context)
            if axis == 0:
                donor = first if second == 0 and first < 5 else 0
            elif axis == 1 and first == 1:
                donor = second if second < 5 else 0
            elif axis == 2 and second == 0 and 1 <= first <= 5:
                donor = first - 1
            else:
                donor = None
            if donor is not None:
                choices[context] = inflated[donor]
                protected += 1
            elif context == (0, 0):
                assert axis in (1, 2)
                choices[context] = cycle_permutation(q, tuple(range(1, q)))
            else:
                choices[context] = random_cycle(q, rng)
                free_count += 1
        protected_counts.append(protected)
        tables.append(line_table(q, axis, choices))
    expected_free = (2 * block_size**2 - block_size - 5) * coarse_size**2 - 2
    assert free_count == expected_free
    assert protected_counts == [q**2, block_size * coarse_size**2, 5 * coarse_size**2]
    return tuple(tables), donors, free_count


def check_cluster_and_quotient(generators, donors, block_size, coarse_size):
    q = block_size * coarse_size
    _, index = grid(q)
    witnessed_edges = set()
    for coarse in product(range(coarse_size), repeat=3):
        tree = {offset: [] for offset in product(range(block_size), repeat=3)}
        for offset, neighbours in tree.items():
            enabled = (
                offset[0] < block_size - 1,
                offset[0] == 1 and offset[1] < block_size - 1,
                offset[:2] == (1, 0) and offset[2] < block_size - 1,
            )
            source = tuple(block_size * high + low for high, low in zip(coarse, offset))
            for axis, use_edge in enumerate(enabled):
                if not use_edge:
                    continue
                target_offset = list(offset)
                target_offset[axis] += 1
                target_offset = tuple(target_offset)
                target = tuple(
                    block_size * high + low for high, low in zip(coarse, target_offset)
                )
                assert generators[axis][index[source]] == index[target]
                neighbours.append(target_offset)
                tree[target_offset].append(offset)
        assert sum(map(len, tree.values())) == 2 * (block_size**3 - 1)
        seen = {(0, 0, 0)}
        queue = [(0, 0, 0)]
        for vertex in queue:
            for neighbour in tree[vertex]:
                if neighbour not in seen:
                    seen.add(neighbour)
                    queue.append(neighbour)
        assert len(seen) == block_size**3
        for axis, donor_number in product(range(3), range(5)):
            offsets = (
                (block_size - 1, donor_number, 0),
                (1, block_size - 1, donor_number),
                (donor_number + 1, 0, block_size - 1),
            )[axis]
            source = tuple(
                block_size * high + low for high, low in zip(coarse, offsets)
            )
            target = list(source)
            target[axis] = block_size * donors[donor_number][coarse[axis]]
            assert generators[axis][index[source]] == index[tuple(target)]
            witnessed_edges.add((axis, index[source], index[tuple(target)]))
    assert len(witnessed_edges) == 15 * coarse_size**3


def check_foliations_and_symmetric_certificate(generators, q):
    sites, index = grid(q)
    for axis, generator in enumerate(generators):
        observed = [set(orbit) for orbit in cycles(generator)]
        if axis != 0:
            fixed = next(orbit for orbit in observed if len(orbit) == 1)
            exceptional = next(orbit for orbit in observed if len(orbit) == q - 1)
            assert fixed == {index[(0, 0, 0)]}
            observed.remove(fixed)
            observed.remove(exceptional)
            observed.append(fixed | exceptional)
        expected = {}
        for number, site in enumerate(sites):
            expected.setdefault(site[:axis] + site[axis + 1 :], set()).add(number)
        assert {frozenset(orbit) for orbit in observed} == {
            frozenset(line) for line in expected.values()
        }
    origin, neighbour = index[(0, 0, 0)], index[(1, 0, 0)]
    assert generators[0][origin] == neighbour
    assert generators[1][origin] == generators[2][origin] == origin
    assert len(next(orbit for orbit in cycles(generators[0]) if origin in orbit)) == q
    assert len(orbit_components(generators)) == 1


def main():
    for size in range(1, 25):
        donor_cycles(size)
    print("Donor full cycles and five-track congestion: b=1..24 PASS")
    for size in range(1, 8):
        fibres = Counter(
            foata_weld(permutation)[0] for permutation in permutations(range(size))
        )
        assert len(fibres) == factorial(size - 1)
        assert set(fibres.values()) == {size}
    print("Exact Foata fibre q: all permutations through q=7 PASS")
    rng = random.Random(20261209)
    for block_size, coarse_size in ((6, 1), (6, 2), (6, 3), (7, 2)):
        q = block_size * coarse_size
        generators, donors, free_count = build_action(block_size, coarse_size, rng)
        check_cluster_and_quotient(generators, donors, block_size, coarse_size)
        check_foliations_and_symmetric_certificate(generators, q)
        print(
            f"k={block_size}, b={coarse_size}, q={q}, n={q**3}: "
            f"{free_count} free lines; cluster, quotient, foliation and symmetric certificates PASS"
        )


if __name__ == "__main__":
    main()
