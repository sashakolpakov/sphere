"""Check the adjacent-swap register and the two-circle rotation formula."""

from collections import Counter
from itertools import permutations
from math import factorial


def listing(size):
    if size == 1:
        return [(0,)]
    result = []
    for j, base in enumerate(listing(size - 1)):
        slots = range(size) if j % 2 else reversed(range(size))
        for a in slots:
            result.append(base[:a] + (size - 1,) + base[a:])
    return result


def inverse(p):
    image = [0] * len(p)
    for i, j in enumerate(p):
        image[j] = i
    return tuple(image)


def cycles(p):
    remaining = set(range(len(p)))
    result = []
    while remaining:
        i = next(iter(remaining))
        circuit = []
        while i in remaining:
            remaining.remove(i)
            circuit.append(i)
            i = p[i]
        result.append(circuit)
    return result


def check(d):
    alphabet = listing(d)
    assert len(set(alphabet)) == len(alphabet) == factorial(d)
    register = tuple(range(d))
    assert alphabet[0] == register
    for prev, curr in zip(alphabet, alphabet[1:]):
        changes = [i for i in range(d) if prev[i] != curr[i]]
        a, b = changes
        assert a + 1 == b
        register = tuple(b if x == a else a if x == b else x for x in register)
        assert register == inverse(curr)

    total_fixed = 0
    total_genus = 0
    counts = Counter()
    for sigma in permutations(range(d)):
        inv = inverse(sigma)
        faces = tuple((inv[(sigma[i] - 1) % d] + 1) % d for i in range(d))
        turn = tuple(
            [d + (sigma[i] - 1) % d for i in range(d)]
            + [(inv[j] + 1) % d for j in range(d)]
        )
        assert len(cycles(turn)) == len(cycles(faces))
        defect = d - len(cycles(faces))
        assert defect % 2 == 0
        counts[defect // 2] += 1
        total_fixed += sum(i == j for i, j in enumerate(faces))
        total_genus += defect // 2
    assert total_fixed * (d - 1) == d * factorial(d)
    assert 4 * total_genus >= d * factorial(d) - total_fixed
    assert all(n <= d ** (4 * g + 1) for g, n in counts.items())


if __name__ == "__main__":
    for d in range(2, 9):
        check(d)
    print("Verified every signature, register update and genus sum for d = 2 through 8.")
