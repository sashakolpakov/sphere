"""Construct the seven-site station table and compare its links and native group."""

from collections import Counter
from itertools import permutations

from verify_full_wreath_native_doubling import triangulation
from verify_growing_common_power_roots import cycles, orbit_names, relative


def from_cycles(size, parts):
    row = [None] * size
    for part in parts:
        for index, site in enumerate(part):
            assert row[site] is None
            row[site] = part[(index + 1) % len(part)]
    assert None not in row
    return tuple(row)


def station_table(order):
    count = len(order)
    m = 3 * count
    p = list(range(m))
    t = list(range(m))
    for i, j in enumerate(order):
        a, b, c = 3 * i, 3 * j + 1, 3 * j + 2
        p[a], p[b], p[c] = b, c, a
        t[a], t[c] = c, a
    inverse_p = [p.index(i) for i in range(m)]
    prev = [p[(inverse_p[i] - 1) % m] for i in range(m)]
    h0, h1, k0, k1, u, v, w = range(7)

    def site(i, role):
        return 7 * i + role

    a_parts, b_parts, c_parts = [], [], []
    b_hub, c_hub = [], []
    for i in range(m):
        predecessor = (i - 1) % m
        a_parts.extend(
            (
                [site(i, h0), site(i, h1)],
                [site(i, k0), site(i, k1)],
                [site(i, u), site(i, v), site(t[i], w)],
            )
        )
        b_parts.extend(
            (
                [site(prev[i], k1), site(i, k0), site(i, u)],
                [site(i, v), site(i, w)],
            )
        )
        c_parts.extend(
            (
                [site(predecessor, h1), site(i, h0), site(i, v)],
                [site(i, u), site(inverse_p[i], w)],
            )
        )
        b_hub.extend([site(predecessor, h1), site(i, h0)])
        c_hub.extend([site(p[predecessor], k1), site(p[i], k0)])
    b_parts.append(b_hub)
    c_parts.append(c_hub)
    return tuple(from_cycles(7 * m, parts) for parts in (a_parts, b_parts, c_parts))


def verify(order, native=False):
    rows = station_table(order)
    degree = len(rows[0])
    identity = tuple(range(degree))
    triples = (
        (identity, rows[0], rows[1]),
        (identity, rows[0], rows[2]),
        (identity, rows[1], rows[2]),
        rows,
    )
    for expected, (first, second, third) in zip((2, 2, 1, 3), triples):
        u, v = relative(first, second), relative(first, third)
        components = orbit_names(u, v)
        assert len(set(components.values())) == expected
        counts = Counter(components.values())
        chi = Counter()
        for row in (u, v, relative(u, v)):
            for cycle in cycles(row):
                chi[components[cycle[0]]] += 1
        assert all(chi[key] - counts[key] == 2 for key in counts)
    if native:
        tri = triangulation((identity, *rows))
        assert tri.isConnected() and tri.isValid() and not tri.isIdeal()
        assert tri.homology().rank() == len(order)
        group = tri.fundamentalGroup()
        assert group.countGenerators() == len(order) and group.countRelations() == 0


if __name__ == "__main__":
    for k in range(1, 8):
        total = 0
        for order in permutations(range(k)):
            verify(order, native=k <= 4)
            total += 1
        print(f"{k} triples, {total} passing rotation systems.")
