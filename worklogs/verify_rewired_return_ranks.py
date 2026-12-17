"""Check the touched-polygon inequality in the braid and four-colour mothers."""

from collections import Counter
from itertools import combinations, permutations, product
from random import Random


BRAID = ('x', 'y', 'xyxYXY')
FOUR_COLOUR = ('x', 'y', 'z', 'xY', 'xZ', 'yZ')


def read_table(generators, words):
    names = 'xyz'[:len(generators)]
    size = len(generators[0])
    steps = {}
    components = list(range(size))

    def root(i):
        while components[i] != i:
            i = components[i]
        return i

    for g, action in zip(names, generators):
        backward = [None]*size
        for i, j in enumerate(action):
            backward[j] = i
            components[root(i)] = root(j)
        steps[g] = action
        steps[g.upper()] = backward
    polygons = []
    for wi, word in enumerate(words):
        visited = set()
        for origin in range(size):
            if origin in visited:
                continue
            at, support, boundary = origin, set(), 0
            while at not in visited:
                visited.add(at)
                for letter in word:
                    dest = steps[letter][at]
                    edge = size*names.index(letter.lower()) + (at if letter.islower() else dest)
                    boundary ^= 1 << edge
                    support.add(edge)
                    at = dest
            assert at == origin
            polygons.append((wi, origin, support, boundary))

    pivots = {}
    for _, _, _, row in polygons:
        while row:
            col = row.bit_length()-1
            if col not in pivots:
                pivots[col] = row
                break
            row ^= pivots[col]
    components = {root(i) for i in range(size)}
    return (len(names)-1)*size + len(components) - len(pivots), len(components), polygons


def compare(a, b, table_a, table_b, words):
    size = len(a[0])
    edits = {g*size+i for g, (left, right) in enumerate(zip(a, b))
             for i, (s, t) in enumerate(zip(left, right)) if s != t}
    old_betti, old_components, old_faces = table_a
    new_betti, new_components, new_faces = table_b
    original = {(w, i): value for w, i, _, value in old_faces}
    touched = 0
    for word, start, support, value in new_faces:
        if edits.isdisjoint(support):
            assert original[word, start] == value
        else:
            touched += 1
    occurrences = Counter(''.join(words).lower())
    assert touched <= sum(occurrences['xyz'[edge//size]] for edge in edits)
    assert old_betti-old_components <= new_betti-new_components+touched


def main():
    rng = Random(9372)
    for words, rank in ((BRAID, 2), (FOUR_COLOUR, 3)):
        tests = 0
        for n in range(2, 8):
            sites = tuple(range(n))
            if n <= 3:
                tables = list(product(permutations(sites), repeat=rank))
                data = {a: read_table(a, words) for a in tables}
                for a, b in combinations(tables, 2):
                    compare(a, b, data[a], data[b], words)
                    compare(b, a, data[b], data[a], words)
                    tests += 2
            else:
                for _ in range(300):
                    a = tuple(tuple(rng.sample(sites, n)) for _ in range(rank))
                    b = [list(p) for p in a]
                    for _ in range(rng.randint(1, n)):
                        row = rng.choice(b)
                        i, j = rng.sample(sites, 2)
                        row[i], row[j] = row[j], row[i]
                    compare(a, b, read_table(a, words), read_table(b, words), words)
                    tests += 1
        print(rank, tests, 'table comparisons')


if __name__ == '__main__':
    main()
