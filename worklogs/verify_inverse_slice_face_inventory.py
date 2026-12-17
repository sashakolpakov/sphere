"""Compare the inverse-slice inventory with direct flat assignments at n=1."""

from collections import Counter
from functools import cache
from itertools import permutations, product
from math import factorial

from regina import engine as regina

from count_inverse_slice_face_pairs import partial_pairings
from verify_flag_origami_realization import flag_matchings
from verify_full_wreath_native_doubling import compose, cycles


def rotate(reading, phase):
    return reading[phase:] + reading[:phase]


def dual(reading):
    return tuple((b, a) for a, b in reversed(reading))


def inventory(u, v, palette, q):
    # This exhaustive verifier uses a cyclic target of order q.
    triples = list(cycles(v))

    def shift(reading, amount):
        def translate(label):
            return label // q * q + (label % q + amount) % q
        return tuple((translate(a), translate(b)) for a, b in reading)

    @cache
    def variants(reading):
        return tuple(rotate(shift(reading, g), p) for g in range(q) for p in range(3))

    @cache
    def canonical(reading):
        return min(variants(reading))

    states = Counter()
    for labels in product(range(q * palette), repeat=len(u)):
        faces = [canonical(tuple((labels[i], labels[u[i]]) for i in face)) for face in triples]
        states[tuple(sorted(faces))] += 1

    @cache
    def contribution(key):
        counts = Counter(key)
        weight = 1
        while counts:
            t, m = counts.popitem()
            opposite = canonical(dual(t))
            stabilizer = variants(t).count(t)
            if t != opposite:
                if counts.pop(opposite, 0) != m:
                    return 0
                weight *= factorial(m) * stabilizer**m
            else:
                folds = sum(rotate(dual(t), i) == t for i in range(3))
                weight *= sum(factorial(m) * stabilizer**j * folds**(m-2*j) //
                              (factorial(m-2*j) * 2**j * factorial(j)) for j in range(m//2+1))
        return weight

    return sum(value * contribution(key) for key, value in states.items())


def direct(u, v, palette, q):
    result = 0
    for x, edges, pairs in partial_pairings(list(cycles(v)), 1):
        circles = list(cycles(compose(u, x)))
        flat = 0
        for labels in product(range(q), repeat=len(pairs)):
            values = (0, *labels)
            flat += all(sum((1 if edges[i] > 0 else -1) * values[abs(edges[i])] for i in c) % q == 0
                        for c in circles)
        result += (palette * q)**len(circles) * flat
    return result


def check_noncommuting_readings():
    group = list(permutations(range(3)))
    t = tuple((group[a], group[b]) for a, b in ((0, 4), (1, 2), (5, 3)))
    def move(reading, g):
        return tuple((compose(a, g), compose(b, g)) for a, b in reading)
    def orbit(reading):
        return [rotate(move(reading, g), p) for p in range(3) for g in group]
    stabilizer = orbit(t).count(t)
    for target in orbit(dual(t)):
        possible = 0
        for p, g in product(range(3), group):
            possible += all((compose(a, g), compose(b, g)) == tuple(reversed(target[(p-i) % 3]))
                            for i, (a, b) in enumerate(t))
        assert possible == stabilizer


if __name__ == '__main__':
    v, u, _ = flag_matchings(regina.Example3.threeSphere())
    for palette, q in ((1, 1), (2, 1), (1, 2)):
        result = inventory(u, v, palette, q)
        assert result == direct(u, v, palette, q)
        print(palette, q, result)
    check_noncommuting_readings()
