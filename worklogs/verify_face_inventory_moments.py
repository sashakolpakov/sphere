"""Exact face-inventory sums and independent one-shore matching checks.

Default checks compare the inventories with all 162 one-tetrahedron matchings.
--two also exhausts all 918540 two-tetrahedron matchings for the binary checks.
Standard library only.
"""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial


def tetrahedron():
    """Order the flags in four consecutive triples, each in gamma order."""
    flags = []
    for corners in permutations(range(4)):
        parity = sum(x > y for x, y in combinations(corners, 2)) % 2
        if parity or corners in flags:
            continue
        a, b, c, d = corners
        flags.extend([corners, (c, a, b, d), (b, c, a, d)])
    matching = tuple(flags.index((b, a, d, c)) for a, b, c, d in flags)
    return flags, matching


FLAGS, LOCAL_MATCH = tetrahedron()
LOCAL_EDGES = list(combinations(range(4), 2))
EDGE_INDEX = {edge: i for i, edge in enumerate(LOCAL_EDGES)}


def face_type(colours):
    return min(colours, colours[1:] + colours[:1], colours[2:] + colours[:2])


def local_inventory(palette, group, subset=False):
    """Enumerate polygon colours and flat corner potentials on one tetrahedron.

    Group elements are permutations. Vertex 0 has the identity potential.
    """
    unit = tuple(range(len(group[0])))
    states = Counter()
    edge_ids = [EDGE_INDEX[tuple(sorted((a, b)))] for a, b, _, _ in FLAGS]
    for free_potentials in product(group, repeat=3):
        potentials = (unit, *free_potentials)
        inv = [tuple(p.index(v) for v in unit) for p in potentials]
        # Transport from b to a is p_b^{-1} p_a.
        transports = [tuple(inv[b][x] for x in potentials[a]) for a, b, _, _ in FLAGS]
        for colours in product(range(palette), repeat=6):
            if subset and any(colours[e] == 0 and t != unit for e, t in zip(edge_ids, transports)):
                continue
            readings = tuple((colours[e], t) for e, t in zip(edge_ids, transports))
            inventory = tuple(sorted(face_type(readings[i:i+3]) for i in range(0, 12, 3)))
            states[inventory] += 1
    return states


def raw_face_sum(local, m):
    inventories = {(): 1}
    for _ in range(m):
        combined = Counter()
        for first, count in inventories.items():
            for second, ways in local.items():
                combined[tuple(sorted(first + second))] += count * ways
        inventories = combined
    # Number of raw registrations sending one given reading to a second
    # reading in the same orbit is the stabilizer of the inventory.
    total = 0
    for inv, count in inventories.items():
        stabilizer = 1
        for triple, copies in Counter(inv).items():
            rotations = 3 if triple[0] == triple[1] == triple[2] else 1
            stabilizer *= factorial(copies) * rotations ** copies
        total += count * count * stabilizer
    return total


def connected_face_sum(local, m):
    """Root one left tetrahedron and subtract the proper component containing it."""
    raw = [raw_face_sum(local, k) for k in range(m+1)]
    connected = [0]
    for n in range(1, m+1):
        proper = sum(comb(n-1, k-1) * comb(n, k) * connected[k] * raw[n-k]
                     for k in range(1, n))
        connected.append(raw[n] - proper)
    return connected[m]


def local_matchings():
    result = set()
    for faces in permutations(range(4)):
        for phase in product(range(3), repeat=4):
            g = [3*faces[f] + (i+phase[f]) % 3 for f in range(4) for i in range(3)]
            other = [0]*12
            for i, j in enumerate(LOCAL_MATCH):
                other[g[i]] = g[j]
            result.add(tuple(other))
    assert len(result) == 162
    return sorted(result)


def matchings(m):
    """Return the connected records for m=1,2 with the first tetrahedron fixed."""
    options = local_matchings()
    if m == 1:
        yield from options
        return
    assert m == 2
    face_set = set(range(8))
    for subset in combinations(range(1, 8), 3):
        part = (0, *subset)
        if part == (0, 1, 2, 3):
            continue
        complement = sorted(face_set.difference(part))
        coordinates = [tuple(3*f+i for f in faces for i in range(3))
                       for faces in (part, complement)]
        embeddings = [[tuple(sites[j] for j in option) for option in options]
                      for sites in coordinates]
        for a, b in product(*embeddings):
            w = [0]*24
            for sites, images in zip(coordinates, (a, b)):
                for i, j in zip(sites, images):
                    w[i] = j
            yield w


def polygon_columns(u, w):
    seen = 0
    columns = []
    for start in range(len(u)):
        if seen & (1 << start):
            continue
        site = start
        column = 0
        while True:
            second = u[site]
            seen |= (1 << site) | (1 << second)
            column ^= (1 << (site//3)) ^ (1 << (second//3))
            site = w[second]
            if site == start:
                break
        columns.append(column)
    return columns


def binary_rank(columns):
    basis = {}
    for col in columns:
        while col:
            pivot = col.bit_length()
            if pivot not in basis:
                basis[pivot] = col
                break
            col ^= basis[pivot]
    return len(basis)


def binary_histogram(m):
    u = [12*t + j for t in range(m) for j in LOCAL_MATCH]
    hist = Counter()
    bases = 0
    for w in matchings(m):
        columns = polygon_columns(u, w)
        rank = binary_rank(columns)
        hist[len(columns), rank] += 1
        if rank == 2*m+1:
            bases += sum(binary_rank(choice) == rank for choice in combinations(columns, rank))
    return hist, bases


def local_connections(group):
    """Solve the four face equations via three corner potentials, explicitly."""
    unit = tuple(range(len(group[0])))
    for free in product(group, repeat=3):
        p = (unit, *free)
        inv = [tuple(q.index(k) for k in unit) for q in p]
        yield tuple(tuple(inv[b][k] for k in p[a]) for a, b, _, _ in FLAGS)


def binary_mean(m):
    coefficients = [1]
    for _ in range(m):
        row = [0] * (len(coefficients) + 4)
        for i, ways in enumerate(coefficients):
            row[i] += ways
            row[i+3] += 4 * ways
            row[i+4] += 3 * ways
        coefficients = row
    return sum(Fraction(ways**2, comb(4*m, k) * 3**k)
               for k, ways in enumerate(coefficients) if ways)


def main(two):
    trivial = [(0,)]
    binary = [(0, 1), (1, 0)]
    symmetric = list(permutations(range(3)))
    for m in range(1, 3 if two else 2):
        hist, bases = binary_histogram(m)
        print('m and total binary column bases at the required rank:', m, bases)
        enough = sum(n for (c, _), n in hist.items() if c >= 2*m+1)
        full = sum(n for (_, h), n in hist.items() if h == 2*m+1)
        print('m, connected, enough polygons, full binary rank:', m, sum(hist.values()), enough, full)
        expected = (162, 26, 9) if m == 1 else (892296, 21192, 2772)
        assert (sum(hist.values()), enough, full) == expected
        denominator = 12**m * factorial(m)
        for palette, group in ((1, trivial), (2, trivial), (1, binary), (2, binary)):
            weighted = sum(n * palette**c * len(group)**(c-h) for (c, h), n in hist.items())
            assert connected_face_sum(local_inventory(palette, group), m) == denominator * weighted

    # Verify the polynomial for arbitrary subsets of polygons.
    for colours, group in ((1, binary), (2, binary)):
        total = 0
        for w in matchings(1):
            columns = polygon_columns(LOCAL_MATCH, w)
            for k in range(len(columns)+1):
                total += sum(colours**k * len(group)**(k-binary_rank(part))
                             for part in combinations(columns, k))
        assert raw_face_sum(local_inventory(colours+1, group, subset=True), 1) == 12*total

    binary_states = local_inventory(1, binary)
    for m in range(1, 7):
        registrations = 3**(4*m) * factorial(4*m)
        assert raw_face_sum(binary_states, m) == registrations * binary_mean(m)
    for m in (16, 64, 128):
        print('m and scaled binary excess:', m, float(18*m*(binary_mean(m)-1)))

    states = list(local_connections(symmetric))
    inverse = {p: tuple(p.index(i) for i in range(3)) for p in symmetric}
    directly = sum(all(labels[j] == inverse[labels[i]] for i, j in enumerate(w))
                   for w in matchings(1) for labels in states)
    raw = raw_face_sum(local_inventory(1, symmetric), 1)
    assert raw == 12 * directly
    print('S3-valued flat states, one-shore mean:', Fraction(directly, 162))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--two', action='store_true')
    main(parser.parse_args().two)
