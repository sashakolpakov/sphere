"""Compare eight native first returns with the middle crossing-map presentation."""

from itertools import permutations
from random import Random


def compose(left, right):
    return tuple(left[x] for x in right)


def inverse(permutation):
    result = [0] * len(permutation)
    for i, j in enumerate(permutation):
        result[j] = i
    return tuple(result)


def circuits(permutation):
    unseen = set(range(len(permutation)))
    while unseen:
        i = min(unseen)
        cycle = []
        while i in unseen:
            unseen.remove(i)
            cycle.append(i)
            i = permutation[i]
        yield cycle


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            column = row.bit_length() - 1
            if column not in pivots:
                pivots[column] = row
                break
            row ^= pivots[column]
    return len(pivots)


def first_returns(permutations, word):
    """Signed letters are in path order. Build rows on positive directed edges."""
    degree = len(permutations[0])
    ends = []
    masks = []
    inverses = [inverse(p) for p in permutations]
    for x in range(degree):
        i = x
        mask = 0
        for letter in word:
            s = abs(letter) - 1
            if letter < 0:
                i = inverses[s][i]
            mask ^= 1 << (s * degree + i)
            if letter > 0:
                i = permutations[s][i]
        ends.append(i)
        masks.append(mask)
    for cycle in circuits(ends):
        mask = 0
        for i in cycle:
            mask ^= masks[i]
        yield mask


def native_dimension(h, j, g1, g2, g3):
    permutations = [h, j, g1, g2, g3]
    words = [(1,), (2,), (3, 1), (3, 2)]
    for old, new in [(3, 4), (4, 5)]:
        words.extend([(new, -old, 1), (-old, new, 2)])
    return 4 * len(h) + 1 - rank(
        row for word in words for row in first_returns(permutations, word)
    )


def middle_data(h, j, g1, g2):
    """Build face and monochromatic rows directly from dart rotations."""
    d = len(h)
    edge_count = 2 * d
    # Darts at the left are [0,2d), darts on the right [2d,4d).
    other = [0] * (4 * d)
    rotation = [0] * (4 * d)
    for slot in range(d):
        for colour, g in enumerate((g1, g2)):
            left = colour * d + slot
            right = edge_count + colour * d + g[slot]
            other[left], other[right] = right, left
        rotation[slot] = d + h[slot]
        rotation[d + slot] = slot
        rotation[edge_count + d + slot] = edge_count + slot
        rotation[edge_count + slot] = edge_count + d + j[slot]
    face = compose(rotation, other)
    opposite = compose(rotation, rotation)
    crossing = compose(opposite, other)

    def mask(orbit):
        row = 0
        for dart in orbit:
            left = dart if dart < edge_count else other[dart]
            row ^= 1 << left
        return row

    faces = list(circuits(face))
    rows = [mask(orbit) for orbit in faces]
    # Each unoriented monochromatic circle has two orientations.
    rows.extend(mask(orbit) for orbit in circuits(crossing))
    seen = {0}
    stack = [0]
    while stack:
        d0 = stack.pop()
        for d1 in (other[d0], rotation[d0]):
            if d1 not in seen:
                seen.add(d1)
                stack.append(d1)
    return len(seen) == 4 * d, (2 + d - len(faces)) // 2, d + 1 - rank(rows)


def involution(rng, d):
    sites = list(range(d))
    rng.shuffle(sites)
    result = [0] * d
    for i, j in zip(sites[::2], sites[1::2]):
        result[i], result[j] = j, i
    return tuple(result)


def six_packet_dimension(h, t, s):
    d = len(h)
    # Each fixed packet contracts to one vertex. Only the s-edges remain.
    words = [(3,), (1, 2, 3), (1, -3, 2, 3)]
    return 1 + 5 * (d // 6) - rank(
        row >> (2 * d) for word in words for row in first_returns([h, t, s], word)
    )


def check_packets(rng):
    checked = 0
    for packets in range(1, 11):
        d = 6 * packets
        h = tuple(x ^ 1 for x in range(d))
        t = tuple(6 * (x // 6) + (x % 6 + (1 if x % 2 else -1)) % 6
                  for x in range(d))
        for _ in range(10):
            sites = list(range(d))
            rng.shuffle(sites)
            s = tuple(sites)
            j = compose(compose(s, t), inverse(s))
            connected, _, middle = middle_data(h, j, h, s)
            if connected:
                native = native_dimension(h, j, h, s, compose(s, h))
                assert six_packet_dimension(h, t, s) == middle == native
                checked += 1
    assert checked > 90
    return checked


def regular_table(four):
    degree = 4 if four else 3
    elements = list(permutations(range(degree)))
    if four:
        elements = [g for g in elements
                    if sum(g[i] > g[j] for i in range(4)
                           for j in range(i + 1, 4)) % 2 == 0]
    reflection = (1, 0, 3, 2) if four else (1, 0, 2)
    rotation = (1, 2, 0, 3) if four else (1, 2, 0)
    return [tuple(elements.index(compose(g, x)) for x in elements)
            for g in (reflection, rotation)]


def check_port_graphs(rng):
    verified = 0
    for n in range(1, 5):
        s, c = [], []
        for i in range(3 * n):
            u, v = regular_table(i < n)
            offset = len(s)
            s.extend(x + offset for x in u)
            c.extend(x + offset for x in v)
        d = len(s)
        ports = list(circuits(c))
        for _ in range(30):
            rng.shuffle(ports)
            h = [-1] * d
            edge = [-1] * d
            for i, (p, q) in enumerate(zip(ports[::2], ports[1::2])):
                shift = rng.randrange(3)
                for k, x in enumerate(p):
                    y = q[(shift - k) % 3]
                    h[x], h[y] = y, x
                    edge[x] = edge[y] = i
            t = compose(c, h)
            j = compose(compose(s, t), inverse(s))
            connected, _, _ = middle_data(h, j, h, s)
            if not connected:
                continue
            # Read the literal pair of crossing h-edges along w = s c h s h.
            transition = [0] * d
            reported = [0] * d
            for x in range(d):
                y = s[h[x]]
                reported[x] = (1 << edge[x]) ^ (1 << edge[y])
                transition[x] = s[c[h[y]]]
            rows = []
            for orbit in circuits(transition):
                row = 0
                for x in orbit:
                    row ^= reported[x]
                rows.append(row)
            assert n + 1 - rank(rows) == six_packet_dimension(h, t, s)
            verified += 1
    assert verified >= 70
    return verified


def main():
    rng = Random(34951)
    passing = checked = 0
    genera = set()
    for d in range(2, 32, 2):
        for _ in range(30):
            h, j = involution(rng, d), involution(rng, d)
            g1 = h
            sites = list(range(d))
            rng.shuffle(sites)
            g2 = tuple(sites)
            g3 = compose(g2, h)
            connected, genus, middle = middle_data(h, j, g1, g2)
            if connected:
                assert native_dimension(h, j, g1, g2, g3) == middle
                checked += 1
                passing += middle == 0
                genera.add(genus)
    assert checked > 300 and max(genera) >= 8 and passing > 0
    port_graphs = check_port_graphs(rng)
    print(f"{port_graphs} one-word registered port graphs checked")
    packets = check_packets(rng)
    print(f"{packets} three-row regular-packet actions checked")
    print(f"{checked} connected charts, {passing} with zero mod-2 quotient, "
          f"genera {min(genera)} through {max(genera)}")


if __name__ == "__main__":
    main()
