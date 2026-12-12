"""Read incident chronology and twist signs from the integral return alone."""

from itertools import permutations, product
from math import factorial, prod

from verify_common_tree_rows import noncrossing, tree_from_prufer


def tree_paths(edges, size):
    neighbours = [[] for _ in range(size)]
    for index, (x, y) in enumerate(edges):
        neighbours[x].append((y, index))
        neighbours[y].append((x, index))
    paths = {}
    for start in range(size):
        stack = [(start, ())]
        while stack:
            site, path = stack.pop()
            paths[start, site] = path
            for adjacent, edge in neighbours[site]:
                if not path or path[-1] != edge:
                    stack.append((adjacent, path + (edge,)))
    return paths


def intersections(edges):
    # The reader works for either sign of each transverse intersection.
    return [[(1 if i < j else -1) if i != j and set(e) & set(f) else 0
             for j, f in enumerate(edges)] for i, e in enumerate(edges)]


def read(edges, paths, pairing, matrix):
    size = len(edges) + 1
    pairs = {}
    for target in range(1, size):
        ends = set()
        for i, e in enumerate(edges):
            if sum(matrix[i][k] for k in paths[0, target]) % 2:
                ends.symmetric_difference_update(e)
        assert len(ends) == 2
        pairs[target] = ends
    origin, = pairs[1] & pairs[2]
    motion = [origin] + [next(iter(pairs[i] - {origin})) for i in range(1, size)]
    chronologies = []
    for site in range(size):
        incident = []
        reached = motion[site]
        while reached != site:
            branch = paths[site, reached][0]
            if branch not in incident:
                incident.append(branch)
            reached = motion[reached]
        chronologies.append(incident)
    preceding = [set() for _ in edges]
    for incident in chronologies:
        for left, right in zip(incident, incident[1:]):
            preceding[right].add(left)
    remaining = set(range(len(edges)))
    signs = {}
    current = [row[:] for row in matrix]
    while remaining:
        e = min(i for i in remaining if not (remaining & preceding[i]))
        j = next(i for i, other in enumerate(pairing[e]) if other)
        sign = (current[e][j] - int(e == j)) * pairing[e][j]
        assert abs(sign) == 1
        current = [[value - sign*row[e]*pairing[e][i] for i, value in enumerate(row)]
                   for row in current]
        remaining.remove(e)
        signs[e] = sign
    assert all(entry == int(i == j) for i, row in enumerate(current)
               for j, entry in enumerate(row))
    return chronologies, signs


def main():
    count = 0
    for size in (3, 4, 5):
        for code in product(range(size), repeat=size-2):
            edges = tree_from_prufer(code)
            if not noncrossing(edges, tuple(range(size))):
                continue
            paths = tree_paths(edges, size)
            pairing = intersections(edges)
            seen = set()
            for order in permutations(range(size-1)):
                incident = [[i for i in order if v in edges[i]] for v in range(size)]
                for signs in product((1, -1), repeat=size-1):
                    matrix = [[int(i == j) for j in range(size-1)]
                              for i in range(size-1)]
                    for e in order:
                        matrix[e] = [matrix[e][i] + signs[e]*sum(
                            pairing[e][j]*matrix[j][i] for j in range(size-1)
                        ) for i in range(size-1)]
                    result, decoded = read(edges, paths, pairing, matrix)
                    assert result == incident and all(decoded[i] == s for i, s in enumerate(signs))
                    seen.add(tuple(map(tuple, matrix)))
                    count += 1
            predicted = 2**(size-1) * prod(factorial(sum(v in edge for edge in edges))
                                           for v in range(size))
            assert len(seen) == predicted
    print(f"Read chronological orders and twist signs in {count:,} integral returns.")


if __name__ == "__main__":
    main()
