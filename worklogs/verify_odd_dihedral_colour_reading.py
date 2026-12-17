"""Check raw fourth-stage orbits, binary separation, and the colour-only inverse."""

from collections import Counter, defaultdict
from itertools import permutations
from math import factorial, prod
from random import Random

from verify_separate_phase_zero_controls import make


def canonical_cycle(row):
    start = row.index(min(row))
    return tuple(row[start:] + row[:start])


def check_returns(parts):
    h = sum(map(len, parts))
    pi = {}
    for part in parts:
        pi.update(zip(part, part[1:] + part[:1]))
    phi = {}
    values = {}
    for i, j in pi.items():
        phi[i + h] = j
        phi[j] = i + h
        for site, first, second in ((j, j, i), (i + h, i, j)):
            for phase, value in enumerate((0, 1 << first, 1 << second, 1 << first)):
                values[4 * site + phase or 8 * h] = value

    def step(site):
        return (phi[site] + h) % (2 * h)

    expected = []
    unseen = set(range(2 * h))
    while unseen:
        site = min(unseen)
        row = []
        while site in unseen:
            unseen.remove(site)
            c_site = phi[step(site)]
            row.extend((4 * site + 1, -(4 * site + 1), 4 * site + 2,
                        -(4 * phi[site] + 3), -(4 * c_site + 2), 4 * c_site + 3))
            site = step(step(site))
        expected.append(canonical_cycle(row))

    constraints = [sum(1 << i for i in part) for part in parts if len(part) % 2 == 0]

    def reduce_vector(value):
        for constraint in constraints:
            if value & (constraint & -constraint):
                value ^= constraint
        return value

    table = make(parts)
    native = [canonical_cycle([j for _, j in row]) for tag, row in table if tag == "4"]
    assert sorted(native) == sorted(expected)
    for tag, row in table:
        parity = 0
        for role, j in row:
            if role in ("x", "d", "c") and j:
                parity ^= values[abs(j)]
        assert reduce_vector(parity) == 0, (parts, tag)
    classes = defaultdict(set)
    for i in range(h):
        classes[reduce_vector(1 << i)].add(i)
    assert {tuple(sorted(c)) for c in classes.values() if len(c) > 1} == {
        tuple(sorted(part)) for part in parts if len(part) == 2
    }


def check_necklaces(content):
    h = sum(content)
    colours = tuple(c for c, n in enumerate(content) for _ in range(n))
    cycles = set()
    for tail in permutations(range(1, h)):
        orbit = (0,) + tail
        sigma = [None] * h
        for i, j in zip(orbit, orbit[1:] + orbit[:1]):
            sigma[i] = j
        if any(a == b and x > y for a, b, x, y in
               zip(colours, colours[1:], sigma, sigma[1:])):
            continue
        cycles.add(tuple(sigma))

    seen = set()
    for letters in set(permutations(colours)):
        rotations = sorted(letters[i:] + letters[:i] for i in range(h))
        ranks = {word: i for i, word in enumerate(rotations)}
        assert len(ranks) == h
        sigma = tuple(ranks[word[1:] + word[:1]] for word in rotations)
        earlier = Counter()
        inverse = []
        for word in rotations:
            c = word[-1]
            inverse.append(sum(content[:c]) + earlier[c])
            earlier[c] += 1
        assert all(sigma[i] == j for j, i in enumerate(inverse))
        seen.add(sigma)
    assert seen == cycles
    assert len(seen) == factorial(h) // (h * prod(factorial(n) for n in content))
    return len(seen)


if __name__ == "__main__":
    random = Random(33901)
    shapes = [(1,), (2,), (3,), (4,), (5,), (6,), (7,), (8,), (9,),
              (1, 2, 3), (2, 4, 2), (2, 3, 4), (4, 5), (7, 5, 1)]
    for shape in shapes:
        labels = list(range(sum(shape)))
        random.shuffle(labels)
        parts = []
        for length in shape:
            parts.append(labels[:length])
            del labels[:length]
        check_returns(parts)
    stocks = [check_necklaces(counts) for counts in ((2, 1), (3, 2), (2, 2, 1),
                                                     (4, 3), (3, 2, 2), (2, 2, 2, 1))]
    print("Verified", len(shapes), "native cycle profiles and fixed-content counts", stocks)
