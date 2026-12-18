"""Verify the clock factorization and its spanning-tree iteration in native rows."""

from itertools import permutations, product
from math import prod
from random import Random

from regina import engine as regina

from verify_complementary_packet_returns import component_count, exchange
from verify_permutation_cycle_splits import native_table
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def length(row):
    return len(row) - len(cycles(row))


def preceding(row, end):
    return length(row) + length(compose(inverse(row), end)) == length(end)


def orbit_names(row):
    names = [None] * len(row)
    for index, block in enumerate(cycles(row)):
        for site in block:
            names[site] = index
    return names


def count_trees(rotation, involution):
    blocks = cycles(rotation)
    if len(blocks) == 1:
        return 1
    vertices = orbit_names(rotation)
    entries = [[0] * len(blocks) for _ in blocks]
    for edge in cycles(involution):
        assert len(edge) <= 2
        source, target = vertices[edge[0]], vertices[edge[-1]]
        if source != target:
            entries[source][source] += 1
            entries[target][target] += 1
            entries[source][target] -= 1
            entries[target][source] -= 1
    cofactor = regina.MatrixInt([row[:-1] for row in entries[:-1]])
    return int(str(cofactor.det()))


def check_small_cases():
    rng = Random(894120)
    checked = 0
    for n in range(1, 7):
        named = list(permutations(range(n)))
        clocks = [row for row in named if len(cycles(row)) == 1]
        prefixes = [row for row in named if preceding(row, clocks[0])]
        trials = product(prefixes, repeat=2) if n <= 4 else (
            (rng.choice(prefixes), rng.choice(prefixes)) for _ in range(32)
        )
        for rotation, other in trials:
            if component_count(cycles(rotation) + cycles(other), n) != 1:
                continue
            comparison = compose(inverse(rotation), other)
            direct = {z for z in clocks if preceding(rotation, z) and preceding(other, z)}
            trees = {
                compose(rotation, u) for u in named
                if len(cycles(rotation)) + len(cycles(u)) == n + 1
                and preceding(u, comparison)
                and component_count(cycles(rotation) + cycles(u), n) == 1
            }
            assert direct == trees
            if n <= 5:
                fixed_row = inverse(other)
                second_rotation = compose(rotation, fixed_row)
                for clock in clocks:
                    q = inverse(clock)
                    small = native_table(fixed_row, second_rotation, compose(other, q))
                    assert small.isSphere() == (clock in direct)
            if all(len(block) <= 2 for block in cycles(comparison)):
                assert len(direct) == count_trees(rotation, comparison)
            checked += 1
    return checked


def doubled_path(r):
    darts = list(range(4 * r))
    rotation = darts.copy()
    for vertex in range(r + 1):
        order = []
        if vertex:
            order.extend((4 * vertex - 1, 4 * vertex - 3))
        if vertex < r:
            order.extend((4 * vertex, 4 * vertex + 2))
        for site, successor in zip(order, order[1:] + order[:1]):
            rotation[site] = successor
    rotation = tuple(rotation)
    involution = tuple(site ^ 1 for site in darts)
    return rotation, compose(rotation, involution)


def one_clock(rotation, other):
    current = rotation
    while len(cycles(current)) > 1:
        groups = orbit_names(current)
        remainder = compose(inverse(current), other)
        i = next(i for i, j in enumerate(remainder) if groups[i] != groups[j])
        j = remainder[i]
        updated = list(current)
        updated[i], updated[j] = updated[j], updated[i]
        current = tuple(updated)
    assert preceding(rotation, current) and preceding(other, current)
    return current


def check_iteration(r, levels):
    rotation, other = doubled_path(r)
    q = tuple(range(len(rotation)))
    expected = 2 ** r
    results = []
    for level in range(levels):
        comparison = compose(inverse(rotation), other)
        distinct = count_trees(rotation, comparison)
        assert distinct == expected
        results.append(distinct)
        clock = one_clock(rotation, other)
        expected = prod(map(len, cycles(rotation)))
        clock_back = inverse(clock)
        a = exchange(tuple(range(len(q))), compose(rotation, clock_back))
        b = exchange(clock, clock_back)
        w = exchange(compose(clock, q), compose(other, clock_back))
        if level == 0:
            assert native_table(a, b, w).isSphere()
        rotation = inverse(compose(a, inverse(b)))
        other = inverse(a)
        q = compose(a, w)
    return results


if __name__ == "__main__":
    print(f"Verified the exact common-clock set on {check_small_cases()} transitive pairs.")
    for size in (1, 2, 3, 4, 5):
        print(f"{size} doubled links, successive clock multiplicities: {check_iteration(size, 5)}")
