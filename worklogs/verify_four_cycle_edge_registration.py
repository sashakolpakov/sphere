"""Compare the four-cycle registration criterion with native first-return rows."""

from itertools import permutations, product

from verify_two_stem_rotation_transfers import circuits, compose, first_returns, inverse, rank


def permutation(size, cycles):
    result = list(range(size))
    for cycle in cycles:
        for i, a in enumerate(cycle):
            result[a] = cycle[(i + 1) % len(cycle)]
    return tuple(result)


def check(vertices, ends, clock):
    k = len(clock)
    size = 4 * k
    b = permutation(k, [clock])
    tree = []
    for vertex, edges in enumerate(vertices):
        tree.append([4 * i + (1 if ends[i] == vertex else 3) for i in edges])
    p = permutation(size, [list(range(4 * i, 4 * i + 4)) for i in range(k)])
    q = permutation(size, [[4 * i for i in clock], *tree])
    expected = all(len({site % 4 for site in cycle}) == 1 for cycle in tree)
    for kind in (1, 3):
        rotations = [[site // 4 for site in group if site % 4 == kind] for group in tree]
        f = permutation(k, rotations)
        complement = compose(inverse(f), b)
        expected &= len(list(circuits(f))) + len(list(circuits(complement))) == k + 1
    dimension = size + 1 - rank(
        row for word in [(1,), (2,), (-2, -1, 2, 1)]
        for row in first_returns([p, q], word)
    )
    assert (dimension == 0) == expected, (vertices, ends, clock, dimension)
    return int(expected)


def trial(edges):
    k = len(edges)
    vertices = [[] for _ in range(k + 1)]
    for i, (a, b) in enumerate(edges):
        vertices[a].append(i)
        vertices[b].append(i)
    counts = [0, 0]
    for orientation in product(*edges):
        for tail in permutations(range(1, k)):
            counts[check(vertices, orientation, (0, *tail))] += 1
    return counts


if __name__ == "__main__":
    examples = [
        [(0, 1)],
        [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)],
        [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)],
        [(0, 1), (1, 2), (1, 3), (0, 4), (4, 5)],
    ]
    for edges in examples:
        print(len(edges), trial(edges))
