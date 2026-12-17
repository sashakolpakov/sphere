"""Build the actual six-index modular clock, its native words and link genera."""

from collections import Counter
from itertools import product
from random import Random


def cycles(perm):
    unseen = set(range(len(perm)))
    result = []
    while unseen:
        i = min(unseen)
        cycle = []
        while i in unseen:
            unseen.remove(i)
            cycle.append(i)
            i = perm[i]
        result.append(cycle)
    return result


def registered_hexagons(count, rng):
    """The two matched pairings together form count alternating hexagons."""
    sites = list(range(6 * count))
    numeric = [i ^ 1 for i in sites]
    pairs = list(range(3 * count))
    rng.shuffle(pairs)
    second = [None] * len(sites)
    for start in range(0, len(pairs), 3):
        block = []
        for pair in pairs[start : start + 3]:
            value = 2 * pair + rng.randrange(2)
            block.extend((value, value ^ 1))
        for i in (1, 3, 5):
            a, b = block[i], block[(i + 1) % 6]
            second[a], second[b] = b, a
    cuffs = cycles(second)
    rng.shuffle(cuffs)
    order = []
    for pair in cuffs:
        order.extend(pair if rng.randrange(2) else pair[::-1])
    return numeric, second, order


def events(order):
    h = len(order)
    assert h % 2 == 0
    k = h // 2
    size = 1 + 6 * h
    gates = {}
    switches = []

    def gate(colour, key):
        nonlocal size
        if key not in gates:
            gates[key] = size
            size += 1
        switches.append((colour, 0, gates[key]))

    def visit(bank, i, right):
        a = 1 + 3 * (2 * i + right)
        b, j = a + 1, a + 2
        if bank == 'A':
            switches.extend(((2, a, j), (1, 0, a)))
        else:
            switches.extend(((1, b, j), (2, 0, b)))

    for sector in 'XYZWVU':
        p_side = sector in 'XZV'
        backwards = sector in 'XVU'
        joined = sector in 'ZVWU'
        positions = order if p_side else list(range(h))
        gate_colour = 1 if p_side else 2
        for t in (reversed(range(k)) if backwards else range(k)):
            # Z,V share red gates, W,U share blue gates.
            key = (p_side, t + int(backwards)) if joined else (sector, t)
            gate(gate_colour, key)
            pair = positions[2 * t : 2 * t + 2]
            for i in (reversed(pair) if backwards else pair):
                for bank, right in {
                    'X': [('B', 0)], 'Y': [('A', 0)],
                    'Z': [('B', 0), ('A', 1)], 'W': [('B', 1)],
                    'V': [('A', 1)], 'U': [('B', 1), ('A', 0)],
                }[sector]:
                    visit(bank, i, right)
            if not joined:
                gate(gate_colour, key)
        if joined:
            gate(gate_colour, (p_side, 0 if backwards else k))
    return size, switches


def material_links(size, switches, moving):
    pos = list(range(size))
    full = list(range(size))
    parent = list(range(size))
    endpoints = []

    def root(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for colour, a, b in switches:
        full[a], full[b] = full[b], full[a]
        if colour == moving:
            pos[a], pos[b] = pos[b], pos[a]
        else:
            i, j = pos[a], pos[b]
            parent[root(i)] = root(j)
            endpoints.append(i)
    assert pos == list(range(size))
    vertices = Counter(root(i) for i in range(size))
    edges = Counter(root(i) for i in endpoints)
    faces = Counter(root(cycle[0]) for cycle in cycles(full))
    genera = []
    for i, v in vertices.items():
        defect = 2 - v + edges[i] - faces[i]
        assert defect >= 0 and defect % 2 == 0
        if defect:
            genera.append(defect // 2)
    return sorted(genera)


def residual_words(h, size, switches):
    pos = list(range(size))
    segments = [[] for _ in pos]
    for _, a, b in switches:
        i, j = pos[a], pos[b]
        pos[a], pos[b] = j, i
        if a == 0 and b <= 6 * h and (b - 1) % 3 == 0:
            packet = (b - 1) // 3
            letter = (packet // 2 + 1) * (1 if packet % 2 == 0 else -1)
            segments[i].append(letter)
            segments[j].append(-letter)
    forward = list(range(size))
    for i, j in enumerate(pos):
        forward[j] = i
    rows = []
    for cycle in cycles(forward):
        word = []
        for i in cycle:
            for s in segments[i]:
                if word and word[-1] == -s:
                    word.pop()
                else:
                    word.append(s)
        while len(word) >= 2 and word[0] == -word[-1]:
            word = word[1:-1]
        if word:
            rows.append(tuple(word))
    return rows


def circular(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def primitive_hexagons(rows):
    pieces = {}
    for row in rows:
        support = frozenset(map(abs, row))
        pieces.setdefault(support, []).append(row)
    good = set()
    for support, pair in pieces.items():
        assert len(pair) == 2 and len(support) == 6
        assert circular(pair[0]) == circular(tuple(-i for i in reversed(pair[1])))
        if len(pair[0]) == 6:
            good.add(support)
    return good, pieces


def main():
    # First exhaust which of the six local cusp orientations are primitive.
    total = Counter()
    for signs in product(range(2), repeat=6):
        c = [2 * (i // 2) + (i % 2 ^ signs[i // 2]) for i in range(6)]
        p = [(i + 1) % 6 for i in range(6)]
        for j, swap in enumerate(signs[3:]):
            if swap:
                p[2 * j], p[2 * j + 1] = p[2 * j + 1], p[2 * j]
        order = [c[i] for i in p]
        size, switches = events(order)
        good, _ = primitive_hexagons(residual_words(6, size, switches))
        total[bool(good)] += 1
    assert total == {True: 62, False: 2}
    print('Local orientations producing two inverse primitive rows:', total[True], '/ 64')
    rng = Random(41)
    for m in (1, 2, 4, 8, 12, 25):
        _, _, order = registered_hexagons(m, rng)
        size, switches = events(order)
        good, pieces = primitive_hexagons(residual_words(6 * m, size, switches))
        assert len(pieces) == m
        g = [material_links(size, switches, side) for side in (1, 2)]
        print(f'{m} hexagons, {len(good)} primitive components, positive link genera {g}')


if __name__ == '__main__':
    main()
