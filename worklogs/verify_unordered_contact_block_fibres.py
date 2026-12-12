"""Check the exact permutation multiplicity of unlabelled contact block graphs."""

from collections import Counter
from itertools import permutations, product
from math import factorial, prod


def block_matrix(contacts, p, b):
    matrix = [[0] * p for _ in range(p)]
    for source, target in enumerate(contacts):
        matrix[source // b][target // b] += 1
    return tuple(map(tuple, matrix))


def matrices_in_orbit(matrix):
    orders = list(permutations(range(len(matrix))))
    return {
        tuple(tuple(matrix[s][t] for t in targets) for s in sources)
        for sources, targets in product(orders, repeat=2)
    }


def check(p, b):
    labelled = Counter(block_matrix(sigma, p, b) for sigma in permutations(range(p * b)))
    seen = set()
    types = 0
    for matrix, size in labelled.items():
        if matrix in seen:
            continue
        orbit = matrices_in_orbit(matrix)
        seen.update(orbit)
        types += 1
        denominator = prod(factorial(m) for row in matrix for m in row)
        assert size * denominator == factorial(b) ** (2 * p)
        assert sum(labelled[other] for other in orbit) == size * len(orbit)
        assert (factorial(p) ** 2) % len(orbit) == 0
    assert seen == set(labelled)
    print(f"p={p}, b={b}: {factorial(p * b)} permutations, "
          f"{len(labelled)} labelled incidence matrices, {types} graph classes.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    for p, b in [(2, 2), (2, 3), (3, 2), (4, 2), (2, 4)]:
        check(p, b)
