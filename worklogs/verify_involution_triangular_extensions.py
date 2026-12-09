"""Search for minimum-slot triangular extensions and recognize the endpoint with Regina."""
import argparse
from collections import Counter
from itertools import permutations

from regina import engine as regina


def cycles(perm):
    unseen = set(range(len(perm)))
    result = []
    while unseen:
        j = min(unseen)
        cycle = []
        while j in unseen:
            unseen.remove(j)
            cycle.append(j)
            j = perm[j]
        result.append(cycle)
    return result


def relative(first, second):
    inverse = [0] * len(first)
    for i, j in enumerate(first):
        inverse[j] = i
    return [inverse[j] for j in second]


def insert(row, i):
    new_row = list(row) + [row[i]]
    new_row[i] = len(row)
    return new_row


def source(pi):
    n = len(pi)
    rows = [[0] * (2 * n) for _ in range(3)]
    for i, image in enumerate(pi):
        for row, j in zip(rows, (i, (i - 1) % n, image)):
            row[i], row[n + j] = n + j, i
    return rows


def betti(rows):
    a, b, d = rows
    pivots = {}
    for rel in (d, relative(a, d), relative(b, d)):
        for cycle in cycles(rel):
            value = sum(1 << i for i in cycle)
            while value:
                column = value.bit_length()
                if column not in pivots:
                    pivots[column] = value
                    break
                value ^= pivots[column]
    return len(d) - len(pivots)


def is_sphere(rows):
    size = len(rows[0])
    tri = regina.Triangulation3()
    black = [tri.newTetrahedron() for _ in range(size)]
    white = [tri.newTetrahedron() for _ in range(size)]
    for colour, row in enumerate((range(size), *rows)):
        for i, j in enumerate(row):
            black[i].join(colour, white[j], regina.Perm4())
    return tri.isValid() and tri.isClosed() and tri.isConnected() and tri.isSphere()


def indexed_cycles(row):
    result = [None] * len(row)
    for cycle in cycles(row):
        for i in cycle:
            result[i] = cycle
    return result


def witness(rows, remaining):
    if not remaining:
        return [] if is_sphere(rows) else None
    a, b, d = rows
    u = indexed_cycles(relative(a, d))
    v = indexed_cycles(relative(b, d))
    delta = indexed_cycles(relative(b, a))
    for k in range(len(d)):
        for i in u[k]:
            for j in v[k]:
                if delta[i] is not delta[j]:
                    continue
                new = (insert(a, i), insert(b, j), insert(d, k))
                if betti(new) != remaining - 1:
                    continue
                tail = witness(new, remaining - 1)
                if tail is not None:
                    return [(i, j, k), *tail]
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('max_n', type=int)
    parser.add_argument('--min-n', type=int, default=1)
    args = parser.parse_args()
    for n in range(args.min_n, args.max_n + 1):
        counts = Counter()
        seen = set()
        for pi in permutations(range(n)):
            if pi in seen:
                continue
            # Rotating the shores together preserves the named A,B rows.
            orbit = {tuple((pi[(i-k) % n] + k) % n for i in range(n)) for k in range(n)}
            seen.update(orbit)
            rows = source(pi)
            twice_genus = n + 1 - len(cycles(pi)) - len(cycles([(x + 1) % n for x in pi]))
            assert betti(rows) == twice_genus
            path = witness(rows, twice_genus)
            if path is None:
                print('No witness in this search:', pi, flush=True)
            counts[twice_genus // 2, path is not None] += len(orbit)
        print(n, sorted(counts.items()), flush=True)


if __name__ == '__main__':
    main()
