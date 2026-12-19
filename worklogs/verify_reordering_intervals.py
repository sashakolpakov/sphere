"""Check the interval return permutations and their tree on three fixed fixtures."""

from itertools import accumulate

from verify_commuting_port_rigidity import first, rotate
from verify_three_moved_letters import cycles, inverse, mul, orbit_labels, word_group


def returns(perm, ends):
    induced = first(perm, ends)
    return tuple(ends.index(induced[i]) for i in ends)


def fixture(lengths, pairs, passing_order, failing_order, routings=None):
    ends = tuple(n - 1 for n in accumulate(lengths))
    starts = (0,) + tuple(i + 1 for i in ends[:-1])
    size = sum(lengths)
    count = len(ends)
    matching = list(range(size))
    for i, j in pairs:
        assert i not in ends and j not in ends
        assert matching[i] == i and matching[j] == j and i != j
        matching[i], matching[j] = j, i

    def close(external):
        clock = list(range(1, size + 1))
        for j, end in enumerate(ends):
            clock[end] = starts[external[j]]
        y = mul(clock, mul(matching, inverse(clock)))
        z = mul(matching, clock)
        assert word_group(size, clock, z).countGenerators() == 0
        return clock, y, z, mul(y, z)

    clock, fixed_y, z, w = close(tuple(range(count)))
    p, q = returns(z, ends), returns(w, ends)
    d = mul(q, inverse(p))
    internal = sum(set(ends).isdisjoint(c) for f in (z, w) for c in cycles(f))
    tiles, tile_count = orbit_labels(clock, matching)

    # The P^-1 closure maximizes the two return counts on every tile.
    _, local_y, local_z, local_w = close(inverse(p))
    assert local_y == fixed_y
    assert returns(local_z, ends) == tuple(range(count))
    assert returns(local_w, ends) == d
    assert orbit_labels(local_y, local_z)[0] == tiles
    for g in range(tile_count):
        tile_cycles = sum(
            tiles[c[0]] == g for f in (local_y, local_z, local_w) for c in cycles(f)
        )
        assert tile_cycles == tiles.count(g) + 2

    for order, expected in ((passing_order, True), (failing_order, False)):
        external = rotate(count, order)
        _, y, z, w = close(external)
        u, v = mul(p, external), mul(q, external)
        assert y == fixed_y
        assert (returns(z, ends), returns(w, ends)) == (u, v)
        assert len(cycles(z)) + len(cycles(w)) == internal + len(cycles(u)) + len(
            cycles(v)
        )
        assert (sum(len(cycles(f)) for f in (y, z, w)) == size + 2) == expected

        orbits, orbit_count = orbit_labels(u, v)
        # A D-cycle is one edge, even if two such edges have the same ends.
        edges = []
        for c in cycles(d):
            endpoints = {(tiles[ends[i]], tile_count + orbits[i]) for i in c}
            assert len(endpoints) == 1
            edges.append(endpoints.pop())
        reached = {0}
        for _ in range(len(edges)):
            for a, b in edges:
                if a in reached or b in reached:
                    reached.update((a, b))
        vertices = tile_count + orbit_count
        assert len(reached) == vertices
        tree = len(edges) == vertices - 1
        planar = sum(len(cycles(f)) for f in (u, v, d)) == count + 2 * orbit_count
        assert (tree and planar) == expected
        if expected and tile_count == 1:
            for c in cycles(d):
                sites = set(c)
                assert {u[i] for i in c} == sites
                restricted = sum(a[0] in sites for f in (u, v) for a in cycles(f))
                assert restricted == len(c) + 1

        if routings is not None:
            assert (p, q) == routings
            assert all(p[i] != i or q[i] != i for i in range(count))
            # For an involution, each paired chord must split the full circle.
            noncrossing = all(
                len(cycles(mul(f, external))) == 1 + sum(i < j for i, j in enumerate(f))
                for f in (p, q)
            )
            assert noncrossing == expected


def main():
    star = [(0, 6), (2, 8), (4, 10)]
    fixture([6, 2, 2, 2], star, [0, 3, 2, 1], [0, 1, 2, 3])
    # Add a separate pair and a singleton interval to the four-interval tile.
    fixture(
        [6, 2, 2, 2, 2, 2, 1],
        star + [(12, 14)],
        [0, 3, 2, 4, 5, 1, 6],
        [0, 1, 2, 3, 4, 5, 6],
    )
    # The three tiles exchange their ends in P only, Q only, and both.
    # The first two pairs cross each other in the passing external circle.
    fixture(
        [2, 2, 2, 5, 4, 5],
        [(0, 2), (4, 7), (6, 9), (11, 15), (12, 16), (13, 18)],
        [0, 2, 1, 3, 4, 5],
        [0, 1, 2, 4, 3, 5],
        ((1, 0, 2, 3, 5, 4), (0, 1, 3, 2, 5, 4)),
    )
    print(
        "Verified the connected bound, incidence tree, and both noncrossing matchings."
    )


if __name__ == "__main__":
    main()
