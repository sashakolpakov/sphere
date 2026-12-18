"""Compare eight native first returns with the middle crossing-map presentation."""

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
    packets = check_packets(rng)
    print(f"{packets} three-row regular-packet actions checked")
    print(f"{checked} connected charts, {passing} with zero mod-2 quotient, "
          f"genera {min(genera)} through {max(genera)}")


if __name__ == "__main__":
    main()
