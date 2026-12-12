"""Check both ear counts and the uniform orientation factor on one alternating cycle."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial, prod


def fibre(u):
    return sum((-1) ** r * comb(u, r) * 2 ** (u - r) * factorial(u - r)
               for r in range(u))


def check_histogram(p):
    n = 2 * p
    counts = Counter()
    for match in permutations(range(n)):
        inverse = [0] * n
        for source, target in enumerate(match):
            inverse[target] = source
        # Alternate original X-pair, mating, original Y-pair, inverse mating.
        visited = 0
        vertex = 0
        while True:
            visited += 1
            vertex = inverse[match[vertex ^ 1] ^ 1]
            if vertex == 0:
                break
        if visited != p:
            continue
        source_ears = sum((match[i] ^ 1) == match[i + 1]
                          for i in range(1, n - 1, 2))
        target_ears = sum((inverse[i] ^ 1) == inverse[i + 1]
                          for i in range(1, n - 1, 2))
        counts[source_ears, target_ears] += 1
    for dx, dy in product(range(p), repeat=2):
        choices = comb(p, dx) * fibre(p - dx) * comb(p, dy) * fibre(p - dy)
        assert 2 * p * counts[dx, dy] == choices
    population = (2 ** p * factorial(p)) ** 2 // (2 * p)
    assert sum(counts.values()) == population
    for dx, dy in product(range(p), repeat=2):
        x = sum(n for (i, _), n in counts.items() if i == dx)
        y = sum(n for (_, i), n in counts.items() if i == dy)
        assert Fraction(counts[dx, dy], population) == Fraction(x * y, population ** 2)
    return population


def check_orientations(u):
    fibonacci = [0, 1]
    for _ in range(u + 1):
        fibonacci.append(sum(fibonacci[-2:]))
    orientations = tuple(product((1, -1), repeat=u))
    total = 0
    smallest = 2 ** u
    for order in permutations(range(u)):
        transitions = tuple((b - a) % u for a, b in zip(order, order[1:]))
        run_lengths = [1]
        for step in transitions:
            if step in (1, u - 1):
                run_lengths[-1] += 1
            else:
                run_lengths.append(1)
        expected = prod(fibonacci[length + 2] for length in run_lengths)
        good = sum(all(not (step == 1 and x == y == 1
                            or step == u - 1 and x == y == -1)
                       for step, x, y in zip(transitions, signs, signs[1:]))
                   for signs in orientations)
        assert good == expected
        smallest = min(smallest, good)
        total += good
    assert total == fibre(u) and smallest == fibonacci[u + 2]
    return factorial(u)


def check_bond_rich_branches(u, d):
    # Both shores use ears 0,...,d-1. The first fragment has d+1 pairs.
    width = 2 * (u + d)
    fragments = [tuple(range(2 * (d + 1)))]
    fragments.extend((i, i + 1) for i in range(2 * (d + 1), width, 2))
    for order in permutations(range(u)):
        source, target = [], []
        for rank, label in enumerate(order):
            packet = fragments[label]
            source.extend(packet if rank % 2 == 0 else reversed(packet))
            target.extend(reversed(packet) if rank % 2 == 0 else packet)
        inverse_target = {label: k for k, label in enumerate(target)}
        matching = [inverse_target[(vertex - 1) % width] for vertex in source]
        bonds = sum(abs(a - b) == 1 for a, b in zip(matching, matching[1:]))
        assert bonds >= u // 2 - 1
    return factorial(u)


if __name__ == "__main__":
    stock = sum(check_histogram(p) for p in range(1, 5))
    orders = sum(check_orientations(u) for u in range(3, 8))
    rich = sum(check_bond_rich_branches(u, d) for u in range(3, 8) for d in (1, 2))
    print(f"Exact two-shore inventories on {stock} one-cycle inputs through width 8.")
    print(f"Checked the pointwise Fibonacci formula on {orders} orders through width 7.")
    print(f"Checked guaranteed ordinary adjacencies in {rich} alternating-sign branches.")
