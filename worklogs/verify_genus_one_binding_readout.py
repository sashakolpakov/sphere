"""Recover twist orders from the signed linking matrix after scrambling the binding.

The forward calculation traces the boundary of the disk-and-band surface as a
ribbon permutation and evaluates its Seifert pairing on those boundary walks.
The inverse receives just the linking matrix and the two size parameters.
"""

from collections import Counter
from itertools import permutations, product
from random import Random


def rows_for(order, gaps):
    k = len(order)
    early_middle = [i % 2 for i in range(2*k + 5)]
    levels = [0 if middle else -1 for middle in early_middle]
    levels += list(range(1, k)) + list(gaps)
    ranks = {a: r for r, a in enumerate(order, 1)}
    return [[int(level >= (ranks[j//2] if j % 2 else 0))
             for j in range(2*k)] for level in levels]


def linking_matrix(order, gaps):
    a = rows_for(order, gaps)
    h, v = len(a), len(a[0])
    m = h + v
    darts = (list(range(1, h+1)) + list(range(h+1, m+1)) +
             list(range(-h, 0)) + list(range(-m, -h)))
    index = {name: i for i, name in enumerate(darts)}
    successor = [(index[-name] + 1) % len(darts) for name in darts]
    seen = set()
    boundaries = []
    for start in range(len(darts)):
        if start in seen:
            continue
        i = start
        terms = Counter()
        while i not in seen:
            seen.add(i)
            name = darts[i]
            terms[abs(name)-1] += 1 if name > 0 else -1
            i = successor[i]
        boundaries.append({j: c for j, c in terms.items() if c})
    assert len(boundaries) == m-1

    def seifert(i, j):
        if i == j:
            return 1
        if i < h <= j:
            return a[i][j-h]
        if j < h <= i:
            return a[j][i-h]-1
        return 0

    matrix = [[sum(ci*cj*seifert(i, j) for i, ci in left.items()
                   for j, cj in right.items()) for right in boundaries]
              for left in boundaries]
    for i, row in enumerate(matrix):
        for j in range(i):
            assert row[j] == matrix[j][i]
        row[i] = 0
    return matrix


def path_orders(matrix, vertices):
    if not vertices:
        return []
    neighbours = {i: [j for j in vertices if matrix[i][j]] for i in vertices}
    ends = [i for i in vertices if len(neighbours[i]) == 1]
    if len(ends) != 2 or any(len(v) > 2 for v in neighbours.values()):
        return []
    path = [ends[0]]
    while len(path) < len(vertices):
        next_sites = [j for j in neighbours[path[-1]] if j not in path]
        if len(next_sites) != 1 or abs(matrix[path[-1]][next_sites[0]]) != 1:
            return []
        path.append(next_sites[0])
    return [path, path[::-1]]


def decoded(matrix, k, n):
    prefix = 2*k+5
    h, v = prefix+k-1+n, 2*k
    result = set()
    for omitted in range(len(matrix)):
        vertices = set(range(len(matrix))) - {omitted}
        low = {i for i in vertices if sum(bool(matrix[i][j]) for j in vertices) <= v+1}
        if len(low) != h-1 or len(vertices-low) != v-1:
            continue
        for b, c in product(path_orders(matrix, low), path_orders(matrix, vertices-low)):
            for sign, mixed_sign in product((-1, 1), repeat=2):
                orient = {}
                for path in (b, c):
                    orient[path[0]] = 1
                    for i, j in zip(path, path[1:]):
                        orient[j] = -sign * matrix[i][j] * orient[i]
                a = [[0]*v for _ in range(h)]
                for i in range(h):
                    a[i][0] = int(i >= prefix or i % 2 == 1)
                for i, x in enumerate(b):
                    for j, y in enumerate(c):
                        diff = mixed_sign * orient[x] * orient[y] * matrix[x][y]
                        a[i+1][j+1] = diff-a[i][j]+a[i][j+1]+a[i+1][j]
                ranks = [sum(a[i][2*j+1] == 0 for i in range(prefix, prefix+k-1))
                         for j in range(k)]
                if sorted(ranks) != list(range(k)):
                    continue
                order = tuple(sorted(range(k), key=ranks.__getitem__))
                gaps = tuple(sum(row[1::2]) for row in a[prefix+k-1:])
                if all(0 <= g <= k for g in gaps) and rows_for(order, gaps) == a:
                    result.add((order, gaps))
    return result


def check(k, n):
    rng = Random(68731)
    checked = 0
    for order, gaps in product(permutations(range(k)), product(range(k+1), repeat=n)):
        matrix = linking_matrix(order, gaps)
        vertices = list(range(len(matrix)))
        rng.shuffle(vertices)
        signs = [rng.choice((-1, 1)) for _ in vertices]
        mirror = rng.choice((-1, 1))
        hidden = [[mirror*signs[i]*signs[j]*matrix[i][j] for j in vertices]
                  for i in vertices]
        assert (order, gaps) in decoded(hidden, k, n)
        checked += 1
    print(f'k={k}, n={n}: recovered all {checked} inputs after scrambling and mirroring')


if __name__ == '__main__':
    check(2, 2)
    check(3, 2)
