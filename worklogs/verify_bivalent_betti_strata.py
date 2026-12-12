"""Check mixed native Betti strata directly, including the padded lower family."""

from collections import Counter
from itertools import permutations, product
from math import comb, factorial, prod

if not __debug__:
    raise RuntimeError("This verifier uses assertions. Run without Python optimization.")


def cycles(successor):
    unseen = set(successor)
    output = []
    while unseen:
        start = next(iter(unseen))
        point = start
        orbit = []
        while point in unseen:
            unseen.remove(point)
            orbit.append(point)
            point = successor[point]
        assert point == start
        output.append(orbit)
    return output


def parity_column(labels):
    value = 0
    for generator in labels:
        value ^= 1 << generator
    return value


def rank(columns):
    pivots = {}
    for column in columns:
        while column:
            bit = column.bit_length()
            if bit not in pivots:
                pivots[bit] = column
                break
            column ^= pivots[bit]
    return len(pivots)


def registrations(plus, minus):
    """All opposite cyclic port identifications on spots of a single valence."""
    degree = len(plus[0]) if plus else 1
    for targets in permutations(plus):
        for offsets in product(range(degree), repeat=len(minus)):
            yield {
                edge: target[(offset - index) % degree]
                for source, target, offset in zip(minus, targets, offsets, strict=True)
                for index, edge in enumerate(source)
            }


def frozen_circuits(plus, minus, cubic, generator, m):
    mate = {}
    for edge, target in cubic.items():
        mate[m + edge] = target
        mate[target] = m + edge
    for offset, spots in ((0, plus), (m, minus)):
        for left, right in (spot for spot in spots if len(spot) == 2):
            mate[offset + left] = offset + right
            mate[offset + right] = offset + left
    unseen = set(mate)
    circuits = []
    while unseen:
        start = next(iter(unseen))
        current = start
        turns, cubic_labels, signs = [], [], []
        while current in unseen:
            other = mate[current]
            unseen.remove(current)
            unseen.remove(other)
            if current // m == other // m:
                signs.append(current // m)
            else:
                cubic_labels.append(generator[min(current, other)])
            turns.append(other % m)
            current = (other + m) % (2 * m)
        assert current == start
        assert all(sign != signs[(i + 1) % len(signs)] for i, sign in enumerate(signs))
        circuits.append((turns, parity_column(cubic_labels), len(signs) // 2))
    assert sorted(t for turns, _, _ in circuits for t in turns) == list(range(m))
    return circuits


def normalized_betti(faces, bivalent_pairs, circuits, generator, g):
    """Glue polygon disks along bivalent pairs only, then trace the merged boundaries."""
    face_id = {edge: i for i, face in enumerate(faces) for edge in face}
    regions = list(range(len(faces)))

    def root(face):
        while face != regions[face]:
            face = regions[face]
        return face

    for a, b in bivalent_pairs:
        regions[root(face_id[a])] = root(face_id[b])
    face_counts = Counter(root(i) for i in range(len(faces)))
    arc_counts = Counter(root(face_id[a]) for a, _ in bivalent_pairs)
    j = sum(arc_counts[r] - face_counts[r] + 1 for r in face_counts)
    merged = dict.fromkeys(face_counts, 0)
    for turns, column, _ in circuits:
        touching = {root(face_id[t]) for t in turns}
        assert len(touching) == 1
        merged[touching.pop()] ^= column
    from_faces = dict.fromkeys(face_counts, 0)
    for i, face in enumerate(faces):
        from_faces[root(i)] ^= parity_column(generator[t] for t in face if generator[t] < g)
    assert from_faces == merged
    return j, rank(merged.values())


def subdivide(plus, minus, old_edges):
    """Replace each chosen plus-to-minus edge by an alternating three-edge path."""
    minus = list(minus)
    plus = list(plus)
    edge_count = sum(map(len, plus))
    for edge in old_edges:
        target = next(i for i, spot in enumerate(minus) if edge in spot)
        minus[target] = tuple(edge_count + 1 if e == edge else e for e in minus[target])
        minus.append((edge, edge_count))
        plus.append((edge_count, edge_count + 1))
        edge_count += 2
    return plus, minus


def check_chart(name, plus, minus):
    m = sum(map(len, plus))
    rotations = [{e: spot[(i + 1) % len(spot)] for spot in side for i, e in enumerate(spot)}
                 for side in (plus, minus)]
    plane_faces = cycles({e: rotations[0][rotations[1][e]] for e in range(m)})
    assert len(plus) + len(minus) - m + len(plane_faces) == 2
    generator = {e: i for i, spot in enumerate(plus) for e in spot}
    g = sum(len(spot) == 3 for spot in plus)
    k = len(plus) - g
    cuts = Counter()
    seen_minima = Counter()
    rank_drops = total = 0
    for cubic in registrations(plus[:g], minus[:g]):
        circuits = frozen_circuits(plus, minus, cubic, generator, m)
        r0 = rank(column for _, column, _ in circuits)
        b0 = g - r0
        seen_minima[b0] += 1
        minimum_count = prod(comb(2 * n, n) // (n + 1) for _, _, n in circuits)
        histogram = Counter()
        for extension in registrations(plus[g:], minus[g:]):
            faces = cycles(cubic | extension)
            b = g + k - rank(parity_column(generator[t] for t in face) for face in faces)
            j, r = normalized_betti(faces, plus[g:], circuits, generator, g)
            assert b == g - r + j and 0 <= r0 - r <= j
            assert (b == b0) == (j == 0)
            rank_drops += int(r < r0)
            cuts[j] += 1
            histogram[b] += 1
        assert sum(histogram.values()) == 2**k * factorial(k)
        assert histogram[b0] == minimum_count
        for b in range(g + k + 1):
            bound = sum(comb(k, j)**2 * factorial(j) * 2**j * 4**(k - j)
                        for j in range(min(k, b - b0) + 1))
            assert sum(count for value, count in histogram.items() if value <= b) <= bound
        total += sum(histogram.values())
    print(f"{name}: {total} completions, cubic minima {dict(sorted(seen_minima.items()))}, "
          f"j from {min(cuts)} to {max(cuts)}, {rank_drops} rank drops")
    return total, rank_drops, max(seen_minima)


def padded_sharpness(max_width):
    count = 0
    for h in range(1, max_width + 1, 2):
        accepted = 0
        for rest in permutations(range(1, h)):
            word = (0, *rest)
            inv = dict(zip(word, word[-1:] + word[:-1], strict=True))
            if len(cycles({i: (inv[i] - 1) % h for i in range(h)})) != 1:
                continue
            accepted += 1
            for k in range(h, max_width + 1):
                u = {i: inv.get(i, i) for i in range(k)}
                v = {i: (u[i] - 1) % k for i in range(k)}
                first, second = cycles(u), cycles(v)
                assert (len(first), len(second)) == (1 + k - h, 1)
                words = first + [[(i + 1) % k for i in cycle] for cycle in second]
                assert k - rank(parity_column(w) for w in words) == h - 1
                count += 1
        assert accepted * (h + 1) == 2 * factorial(h - 1)
    print(f"Padded two-face construction: {count} checks through k={max_width}")


def main():
    # K4 with two vertices of each sign: insert one bivalent spot on each same-sign edge.
    tetra = ([(0, 2, 3), (1, 5, 4), (6, 7)], [(2, 4, 6), (3, 7, 5), (0, 1)])
    theta = ([(0, 1, 2)], [(0, 2, 1)])
    fixtures = [
        ("alternating cycle", *subdivide([(0, 1)], [(1, 0)], (0, 1, 0))),
        ("theta with four pairs", *subdivide(*theta, (0, 1, 0, 2))),
        ("signed tetrahedron", *tetra),
        ("signed tetrahedron with four pairs", *subdivide(*tetra, (0, 2, 4))),
    ]
    results = [check_chart(*fixture) for fixture in fixtures]
    assert sum(drops for _, drops, _ in results) > 0
    assert max(b0 for _, _, b0 in results) > 0
    padded_sharpness(8)


if __name__ == "__main__":
    main()
