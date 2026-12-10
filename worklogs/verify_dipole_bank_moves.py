"""Check marked two-hexagon insertions in an alternating cycle of cubes."""

from itertools import combinations, product

from verify_alternating_johansson_pairs import compose, inverse
from verify_embedded_dipole_cube import ORDERS, seed, triangulate
from verify_marked_hexagon_replacement import (
    SPHERE_PHASES,
    boundary_pairs,
    cross_maps,
    cut_pair,
    relabel_pairs,
)

IDENTITY = (0, 1, 2)


def cycle_table(p):
    """The U-shaped three-face patch and its complementary patch alternate."""
    assert p >= 4 and p % 2 == 0
    table = {}
    for cube in range(p):
        for axis, bit in product(range(3), range(2)):
            first_patch = axis == 0 or (axis, bit) == (1, 0)
            direction = 1 if (cube % 2 == 0) == first_patch else -1
            table[cube, axis, bit] = (cube + direction) % p, IDENTITY
    return table


def insert(host, pair, charts, phases):
    """Join the two links separately and register the two orphan half-cubes."""
    donor, _ = seed()
    result, survivors, _ = insert_donor(
        host, pair, charts, phases, donor, (0, 1), (IDENTITY, IDENTITY)
    )
    return result, survivors


def insert_donor(host, pair, charts, phases, donor, donor_ports, donor_charts):
    """Return the splice, the surviving host indices, and all donor half registrations."""
    tables = (host, donor)
    sizes = tuple(len(t) // 6 for t in tables)
    i, j = pair
    maps = cross_maps(phases)
    charts_to_donor = {
        (p, bit): compose(inverse(donor_charts[d]), compose(direction, charts[p]))
        for (p, bit), (d, _, direction) in maps.items()
    }
    # A lower or upper link triangle is indexed by (summand, old cube).
    side_tables = []
    for bit in range(2):
        holes = (pair[bit], donor_ports[bit])
        bridge = charts_to_donor[bit, bit]
        side = {}
        for summand, old in enumerate(tables):
            other = 1 - summand
            across_hole = bridge if summand == 0 else inverse(bridge)
            for c in range(sizes[summand]):
                if c == holes[summand]:
                    continue
                for axis in range(3):
                    n, turn = old[c, axis, bit]
                    if n == holes[summand]:
                        to_other = compose(across_hole, turn)
                        n, turn = tables[other][holes[other], to_other[axis], bit]
                        side[(summand, c), axis] = (other, n), compose(turn, to_other)
                    else:
                        side[(summand, c), axis] = (summand, n), turn
        side_tables.append(side)

    first, second = donor_ports
    lower = [(s, c) for s in range(2) for c in range(sizes[s]) if c != (i, first)[s]]
    matching = {key: (key, IDENTITY) for key in lower}
    matching[0, j] = (1, first), charts_to_donor[1, 0]
    matching[1, second] = (0, i), inverse(charts_to_donor[0, 1])
    upper_to_lower = {target: old for old, (target, _) in matching.items()}
    index = {key: n for n, key in enumerate(lower)}
    result = {}
    for key, n in index.items():
        upper, to_upper = matching[key]
        for axis in range(3):
            neighbour, turn = side_tables[0][key, axis]
            result[n, axis, 0] = index[neighbour], turn
            neighbour, turn = side_tables[1][upper, to_upper[axis]]
            other = upper_to_lower[neighbour]
            to_lower = inverse(matching[other][1])
            result[n, axis, 1] = (
                index[other],
                compose(to_lower, compose(turn, to_upper)),
            )
    survivors = {c: index[0, c] for c in range(sizes[0]) if c not in pair}
    donor_indices = {c: index[1, c] for c in range(sizes[1]) if c != first}
    donor_indices[first] = index[0, j]
    return result, survivors, donor_indices


def interface(table, pair):
    cut, exposed = cut_pair(table, pair)
    if not cut.isValid() or cut.isIdeal():
        return None
    return boundary_pairs(exposed)


def canonical_interfaces():
    base, _ = seed()
    standard = interface(base, (0, 1))
    assert standard is not None
    targets = {}
    for charts in product(ORDERS, repeat=2):
        actual = relabel_pairs(standard, tuple(inverse(c) for c in charts))
        targets[actual] = charts
    return targets


def main():
    compatible = canonical_interfaces()
    for p in (6, 8, 12):
        host = cycle_table(p)
        assert triangulate(host).isSphere()
        pairs = {}
        for i, j in combinations(range(p), 2):
            charts = compatible.get(interface(host, (i, j)))
            if charts is not None:
                pairs[i, j] = charts
        expected = {
            (i, j)
            for i, j in combinations(range(p), 2)
            if (i - j) % 2 == 1 and j - i not in (1, p - 1)
        }
        assert pairs.keys() == expected
        assert len(pairs) == p * (p - 4) // 4
        pair = (0, 3)
        for phases in SPHERE_PHASES:
            new, survivors = insert(host, pair, pairs[pair], phases)
            tri = triangulate(new)
            assert len(survivors) == p - 2 and tri.size() == 6 * (p + 4)
            assert tri.isValid() and tri.isClosed() and tri.isSphere()
            if p == 12:
                for a, b in combinations(sorted(survivors), 2):
                    marked = (survivors[a], survivors[b])
                    crosses = a < pair[1] < b
                    assert (interface(new, marked) in compatible) == (
                        (a, b) in pairs and not crosses
                    )
        print(
            f"{p} cubes: {len(pairs)} compatible unordered pairs, all three plugs checked at {pair}"
        )


if __name__ == "__main__":
    main()
