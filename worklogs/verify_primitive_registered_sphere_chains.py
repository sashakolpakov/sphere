#!/usr/bin/env python3
"""Literal vertex sums, six-face branch chain, and source inverse.

The all-size topology and four-cut proofs are in the companion note.  These
checks exercise adjacent ports, shared seam faces, nonidentical block sizes,
and the exact coloured quotient inverse.  Regina is optional.
"""

from itertools import combinations
from math import gcd
import sys

from verify_cyclic_seed_integral_cut_certificate import seed_constants
from verify_octahedral_edge_star_reflections import components, link_eulers


PLUS = (1, 3, 2, 0)
MINUS = (0, 2, 3, 1)
LEFT_END = (0, 2, 3, 1)
RIGHT_END = (2, 0, 1, 3)


def verify_port_transport():
    rows, voltages = seed_constants()
    expected = {
        (0, 1): (0, 1), (0, 2): (0, 0), (0, 3): (0, 0),
        (1, 2): (None, 0), (1, 3): (0, 0), (2, 3): (None, 0),
    }
    for palette in combinations(range(4), 2):
        adjacency = [[] for _ in range(20)]
        for colour in palette:
            for a in range(10):
                b, voltage = 10 + rows[colour][a], voltages[colour][a]
                adjacency[a].append((b, voltage))
                adjacency[b].append((a, -voltage))
        potential, pending, image = {0: 0}, [0], 0
        while pending:
            a = pending.pop()
            for b, voltage in adjacency[a]:
                if b not in potential:
                    potential[b] = potential[a] + voltage
                    pending.append(b)
                else:
                    image = gcd(image, potential[a] + voltage - potential[b])
        assert (potential.get(10), image) == expected[palette]


def block(degree):
    base, voltages = seed_constants()
    n = degree * len(base[0])
    matchings = [[degree * base[c][a] + (s + voltages[c][a]) % degree
                  for a in range(10) for s in range(degree)] for c in range(4)]
    rows = {a: [n + matchings[c][a] for c in range(4)] for a in range(n)}
    for b in range(n):
        rows[n + b] = [matchings[c].index(b) for c in range(4)]
    assert link_eulers(rows) == ((2,),) * 4
    common = []
    for palette in combinations(range(4), 2):
        labels, _ = components(rows, palette)
        if labels[0] == labels[n]:
            common.append(tuple(c for c in range(4) if c not in palette))
    assert set(common) == {(0, 2), (1, 2), (1, 3), (2, 3)}
    return rows, n


def build_chain(variable_degrees):
    specifications = [(2, LEFT_END), (2, PLUS)]
    specifications += [(degree, PLUS) for degree in variable_degrees]
    specifications += [(2, MINUS), (2, RIGHT_END)]
    rows, weights, white_offsets = {}, {}, []
    for piece, (degree, colour_map) in enumerate(specifications):
        original, n = block(degree)
        white_offsets.append(n)
        for a, row in original.items():
            chamber = (piece, a)
            rows[chamber], weights[chamber] = [None] * 4, [0] * 4
            for c, b in enumerate(row):
                rows[chamber][colour_map[c]] = (piece, b)
    original_rows = {a: row[:] for a, row in rows.items()}
    last = len(specifications) - 1
    # Two end bigons, and two cap triangles spanning the reference square.
    marks = [((0, 0), 2), ((0, white_offsets[0]), 2),
             ((0, 0), 1), ((0, 0), 3),
             ((last, 0), 0), ((last, white_offsets[last]), 0)]
    for a, colour in marks:
        b = rows[a][colour]
        weights[a][colour] ^= 1
        weights[b][colour] ^= 1
    for left in range(last):
        a = (left, 0 if left == 0 else white_offsets[left])
        b = (left + 1, 0)
        for colour in range(4):
            x, y = rows[a][colour], rows[b][colour]
            assert x not in (a, b) and y not in (a, b)
            value = weights[a][colour] ^ weights[b][colour]
            rows[x][colour], rows[y][colour] = y, x
            weights[x][colour] = weights[y][colour] = value
        del rows[a], rows[b], weights[a], weights[b]
    assert len(rows) == 154 + sum(20 * d - 2 for d in variable_degrees)
    assert all(len(set(row)) == 4 for row in rows.values())
    assert link_eulers(rows) == ((2,),) * 4

    # The full seam system may share edges.  Every seam has its four colours.
    shared_count = {}
    for seam in range(last):
        crossing = []
        for a, row in rows.items():
            for colour, b in enumerate(row):
                if a < b and (a[0] <= seam) != (b[0] <= seam):
                    crossing.append(colour)
                    key = (a, b, colour)
                    shared_count[key] = shared_count.get(key, 0) + 1
        assert sorted(crossing) == list(range(4))
    assert max(shared_count.values()) >= 2

    # Recover each missing port and expand each long shared seam edge.
    restored = {a: [None] * 4 for a in original_rows}
    def put(a, b, colour):
        assert restored[a][colour] is None and restored[b][colour] is None
        restored[a][colour], restored[b][colour] = b, a
    def outgoing(piece):
        return (piece, 0 if piece == 0 else white_offsets[piece])
    for a, row in rows.items():
        for colour, b in enumerate(row):
            if a > b:
                continue
            first, final = a[0], b[0]
            if first == final:
                put(a, b, colour)
                continue
            assert first < final
            put(a, outgoing(first), colour)
            for piece in range(first + 1, final):
                put((piece, 0), outgoing(piece), colour)
            put((final, 0), b, colour)
    assert restored == original_rows

    # Check exact physical branch-edge occurrences, including the two end stars.
    expected_sites = {
        (2, 3): (0, white_offsets[0]),
        (0, 3): (0, white_offsets[0]),
        (1, 2): (0, white_offsets[0]),
        (0, 1): (last, white_offsets[last]),
    }
    curved = []
    for palette in combinations(range(4), 2):
        for circuit in components(rows, palette)[1]:
            value = sum(weights[a][c] for a in circuit for c in palette) // 2 % 2
            if value:
                assert palette in expected_sites and expected_sites[palette] in circuit
                if palette == (2, 3):
                    assert all(a[0] == 0 for a in circuit)
                if palette == (0, 1):
                    assert all(a[0] == last for a in circuit)
                curved.append((palette, len(circuit)))
    assert len(curved) == 4
    lifted = {(a, s): [(rows[a][c], s ^ weights[a][c]) for c in range(4)]
              for a in rows for s in range(2)}
    assert link_eulers(lifted) == ((2,),) * 4
    assert all(len(set(row)) == 4 for row in lifted.values())
    return rows, lifted, curved, max(shared_count.values())


def main():
    verify_port_transport()
    try:
        sys.path.insert(0, '/tmp/tetra-regina-runtime')
        import regina.engine as regina
        from verify_octahedral_edge_star_reflections import regina_triangulation
    except ImportError:
        regina = None
    for degrees in ((), (2, 3)):
        base, lifted, curved, shared = build_chain(degrees)
        print(f'variables={degrees}: base={len(base)}, double={len(lifted)}, '
              f'branch-circuits={curved}, maximum seams sharing a face={shared}', flush=True)
        if regina is not None:
            triangulation = regina_triangulation(lifted, regina)
            assert triangulation.isValid() and triangulation.isClosed()
            assert triangulation.isOrientable() and triangulation.isSphere()
            print('Regina: S^3; exact block inverse and all native edge charts passed.', flush=True)


if __name__ == '__main__':
    main()
