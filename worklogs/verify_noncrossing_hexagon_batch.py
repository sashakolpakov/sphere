"""Recover simultaneous off-diagonal attachments from their final ranked cube tables."""

from collections import Counter
from itertools import product

from verify_dipole_bank_moves import (
    IDENTITY,
    SPHERE_PHASES,
    cycle_table,
    insert,
    interface,
    relabel_pairs,
    seed,
    triangulate,
)
from verify_marked_hexagon_replacement import ORDERS, cross_maps, cut_pair

CHARTS = ((0, 2, 1), IDENTITY)
PHASES = (SPHERE_PHASES[0], SPHERE_PHASES[2])


def matchings(sites):
    if not sites:
        yield ()
        return
    for k in range(1, len(sites), 2):
        for left in matchings(sites[1:k]):
            for right in matchings(sites[k + 1 :]):
                yield ((sites[0], sites[k]), *left, *right)


def batch(size, pairs, choices, fixed_interface):
    table = cycle_table(size)
    stock = {c: c for c in range(size)}
    for (a, b), bit in zip(pairs, choices, strict=True):
        even, odd = (a, b) if a % 2 == 0 else (b, a)
        pair = stock[even], stock[odd]
        actual = interface(table, pair)
        assert actual is not None and relabel_pairs(actual, CHARTS) == fixed_interface
        table, survivors = insert(table, pair, CHARTS, PHASES[bit])
        stock = {c: survivors[i] for c, i in stock.items() if i in survivors}
    return table, stock[1]


def recover(table, first_neighbour):
    cubes = range(len(table) // 6)
    faces = tuple(product(range(3), (0, 1)))
    adjacent = {c: Counter(table[c, j, h][0] for j, h in faces) for c in cubes}
    stock = {c for c in cubes if max(adjacent[c].values()) >= 3}
    orphan_pairs = []
    remaining = set(cubes) - stock
    while remaining:
        queue = [remaining.pop()]
        for c in queue:
            for n in set(adjacent[c]) & remaining:
                remaining.remove(n)
                queue.append(n)
        counts = {c: sum(adjacent[c][n] for n in stock) for c in queue}
        assert sorted(counts.values()) == [1, 1, 1, 1, 4, 4]
        orphan_pairs.append(tuple(c for c in queue if counts[c] == 4))
    orphans = {c for pair in orphan_pairs for c in pair}
    circle = {c: set(adjacent[c]) & stock for c in orphans}
    for c in stock:
        singles = set(adjacent[c]) & orphans
        triples = {n for n in stock if adjacent[c][n] == 3}
        assert len(singles) == len(triples) == 1
        circle[c] = singles | triples
    assert all(len(neighbours) == 2 for neighbours in circle.values())
    (start,) = circle[first_neighbour] & orphans
    walk = [start, first_neighbour]
    while True:
        (successor,) = circle[walk[-1]] - {walk[-2]}
        if successor == start:
            break
        assert successor not in walk
        walk.append(successor)
    assert len(walk) == len(circle)
    where = {c: i for i, c in enumerate(walk)}
    decoded = {}
    for pair in orphan_pairs:
        i, j = sorted(where[c] for c in pair)
        even = i if i % 2 == 0 else j
        assert i % 3 == j % 3 == 0 and (i - j) % 2 == 1
        after = walk[(even + 1) % len(walk)]
        toward = [
            (axis, h) for axis, h in faces if table[after, axis, h][0] == walk[even]
        ]
        assert len(toward) == 2
        decoded[i, j] = int(toward[0][0] != toward[1][0])
    return decoded


def check_vertices(block):
    cut, exposed = cut_pair(block, (0, 1))
    assert cut.isValid()
    original = triangulate(block)
    for phases in SPHERE_PHASES:
        maps = cross_maps(phases)
        identifications = {}
        for (c, h, i), (source, _) in exposed.items():
            d, k, axes = maps[c, h]
            order = tuple(axes[j] for j in ORDERS[i])
            target, _ = exposed[d, k, ORDERS.index(order)]
            for a in (1, 2):
                vertices = (0, source.vertex(a).index()), (1, target.vertex(a).index())
                for x, y in (vertices, vertices[::-1]):
                    identifications.setdefault(x, set()).add(y)
        components = {}
        for start in identifications:
            if start in components:
                continue
            components[start] = start
            queue = [start]
            for x in queue:
                for y in identifications[x]:
                    if y not in components:
                        components[y] = start
                        queue.append(y)
        result = {}
        for (c, _, i), (source, _) in exposed.items():
            for a in (1, 2):
                old = original.tetrahedron(6 * c + i).vertex(a).index()
                new = components[0, source.vertex(a).index()]
                assert result.setdefault(old, new) == new
        assert len(result) == len(set(result.values())) == 6


def main():
    block, _ = seed()
    check_vertices(block)
    fixed = interface(block, (0, 1))
    for m in (1, 2, 3, 4):
        count = 0
        for pairs in matchings(tuple(range(0, 6 * m, 3))):
            for bits in product(range(2), repeat=m):
                table, first = batch(6 * m, pairs, bits, fixed)
                actual = recover(table, first)
                expected = {
                    tuple(sorted(pair)): bit
                    for pair, bit in zip(pairs, bits, strict=True)
                }
                assert actual == expected and len(table) // 6 == 10 * m
                assert triangulate(table).isSphere()
                count += 1
        assert count == {1: 2, 2: 8, 3: 40, 4: 224}[m]
        print(
            f"{m} simultaneous attachments: all {count} matchings with phase bits recovered"
        )


if __name__ == "__main__":
    main()
