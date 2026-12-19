"""Check signed crossed-edge words, reconstruction, and degree-two suppression."""

from collections import Counter
from itertools import product
from random import Random

from verify_complementary_matching_forests import number
from verify_cubic_four_copies import turn
from verify_cyclic_involution_word import independent
from verify_positive_tree_branch_extension import cycles


def cyclic(word):
    return min(tuple(word[i:] + word[:i]) for i in range(len(word)))


def native_words(mates, shifts, colours, names):
    step = []
    for h, t in enumerate(shifts):
        for i in range(4):
            k, z = turn(mates[h], (t - i) % 4)
            step.append(4 * k + z)
    words = Counter()
    for walk in cycles(step):
        if walk[0] % 2 != colours[walk[0] // 12]:
            continue
        assert all(x % 2 == colours[x // 12] for x in walk)
        word = [names[x // 4] for x in walk if x // 4 in names]
        if word:
            words[cyclic(word)] += 1
    return words


def face_step(mates, shifts, h, side):
    k, slot = turn(h, 2 * side)
    while shifts[k] % 2:
        k, slot = turn(mates[k], (shifts[k] - slot) % 4)
    return k, 1 - slot // 2


def matching_words(black, white, sign):
    size = len(sign)
    back = [None] * (2 * size)
    forth = [None] * (2 * size)
    for bank, row, twisted in ((black, back, False), (white, forth, True)):
        for ring in bank:
            for j, e in enumerate(ring):
                for bit in range(2):
                    local = bit ^ (sign[e] if twisted else 0)
                    f = ring[(j + (1 if local == 0 else -1)) % len(ring)]
                    target = local ^ 1 ^ (sign[f] if twisted else 0)
                    row[2 * e + bit] = 2 * f + target
        assert all(row[x] != x and row[row[x]] == x for x in range(2 * size))
    word_count = Counter()
    third = [back[forth[x] ^ 1] for x in range(2 * size)]
    for walk in cycles(third):
        word = []
        for x in walk:
            word.extend((1 + x // 2, -1 - forth[x] // 2))
        word_count[cyclic(word)] += 1
    ct = [t ^ 1 for t in forth]
    uc = [back[x ^ 1] for x in range(2 * size)]
    all_orbits = number(back, forth, [x ^ 1 for x in range(2 * size)])
    ow = number(back, ct)
    oz = number(uc, forth)
    rows = []
    for word in word_count:
        mask = 0
        for letter in word:
            mask ^= 1 << (abs(letter) - 1)
        rows.append(mask)
    rank = len(independent(rows))
    faces = sum(word_count.values())
    assert rank <= faces - ow - oz + all_orbits
    if rank == size - len(black) - len(white) + all_orbits:
        assert 2 * len(white) - size + faces == 2 * ow
        assert 2 * len(black) - size + faces == 2 * oz
    # Inverting the two involution polygons keeps the C-pair names and ring orders.
    for bank, row, twisted in ((black, back, False), (white, forth, True)):
        for ring in bank:
            x = 2 * ring[0] + (sign[ring[0]] if twisted else 0)
            for e in ring:
                assert x // 2 == e
                x = row[x] ^ 1
    return word_count


class Cubic:
    def __init__(self):
        self.mates = []
        self.shifts = []
        self.colours = []

    def vertex(self, colour):
        first = len(self.mates)
        self.mates.extend([None] * 3)
        self.shifts.extend([0] * 3)
        self.colours.append(colour)
        return list(range(first, first + 3))

    def join(self, h, k, shift):
        assert self.mates[h] is self.mates[k] is None
        self.mates[h], self.mates[k] = k, h
        self.shifts[h] = self.shifts[k] = shift

    def cap(self, colour):
        h, l, r = self.vertex(colour)
        self.join(l, r, 3)
        return h

    def face(self, degree, colour):
        if degree == 1:
            ends = [self.cap(colour)]
        elif degree == 2:
            x, y, z = self.vertex(colour)
            self.join(z, self.cap(colour), 3)
            ends = [x, y]
        else:
            ends = self.vertex(colour)
            while len(ends) < degree:
                h, x, y = self.vertex(colour)
                self.join(ends.pop(), h, 3)
                ends.extend([x, y])
        h, s = ends[0], 0
        order = []
        for _ in ends:
            order.append((h, s))
            h, s = face_step(self.mates, self.shifts, h, s)
        assert (h, s) == order[0]
        assert {x for x, _ in order} == set(ends)
        return order


def check(black, white, signs):
    graph = Cubic()
    ports = []
    for colour, bank in enumerate((black, white)):
        named = {}
        for ring in bank:
            named.update(zip(ring, graph.face(len(ring), colour), strict=True))
        ports.append(named)
    names = {}
    for e, bit in enumerate(signs):
        (h, hs), (k, ks) = (p[e] for p in ports)
        graph.join(h, k, 2 * (bit ^ hs ^ ks))
        names[h], names[k] = e + 1, -e - 1
    words = native_words(graph.mates, graph.shifts, graph.colours, names)
    assert words == matching_words(black, white, signs)
    # Trace through both crossed edges and the degree-two gadget. Direct transport
    # between the two remaining ends is an odd reflection on all four slots.
    for colour, ring in [
        (c, ring) for c, bank in enumerate((black, white)) for ring in bank
    ]:
        if len(ring) != 2:
            continue
        first, last = [ports[colour][e][0] for e in ring]
        h = graph.mates[first]
        expected = graph.mates[last]
        target = []
        for i in range(4):
            k, z = turn(first, (graph.shifts[h] - i) % 4)
            while k != last:
                assert graph.shifts[k] % 2
                k, z = turn(graph.mates[k], (graph.shifts[k] - z) % 4)
            assert graph.mates[k] == expected
            target.append((graph.shifts[k] - z) % 4)
        assert target[0] % 2
        assert all((j + z) % 4 == target[0] for j, z in enumerate(target))


def main():
    rng = Random(190326)
    cases = 0
    for n in range(1, 26):
        for _ in range(20):
            banks = []
            for colour in range(2):
                p = list(range(n))
                rng.shuffle(p)
                banks.append(cycles(p))
            check(*banks, [rng.randrange(2) for _ in range(n)])
            cases += 1
    # Include trees, parallel edges, and two banks consisting entirely of digons.
    examples = [
        ([[0]], [[0]]),
        ([[0, 1]], [[0, 1]]),
        ([[0, 1], [2, 3]], [[0, 3], [1, 2]]),
        ([[0, 1], [2], [3, 4]], [[0, 2, 3], [1], [4]]),
    ]
    for black, white in examples:
        for sign in product(range(2), repeat=sum(map(len, black))):
            check(black, white, sign)
            cases += 1
    print(f"Checked {cases} signed crossed-edge systems through 25 edge names.")


if __name__ == "__main__":
    main()
