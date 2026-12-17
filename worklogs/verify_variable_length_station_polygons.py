"""Check the signed surface quotient for whole-word repetitions."""
from collections import Counter, defaultdict
from itertools import product

from verify_odd_central_pairing_certificate import binary_rank, quartet_rows
from verify_paired_two_letter_registers import components
from verify_plane_edge_pairing_commutator_transfer import (
    certified_c2, edge_pairings, half_group, small_plane_maps,
)


def station(word):
    return min(word, tuple(-x for x in reversed(word)))


def cuts(row):
    options = set()
    for i in range(len(row)):
        w = row[i:] + row[:i]
        options.add((station(w),))
        for j in range(1, len(w)):
            options.add(tuple(sorted((station(w[:j]), station(w[j:])))))
    return options


def check_polygons(words, m):
    adjacency = {s: [] for i in range(1, m + 1) for s in (i, -i)}
    for word in words:
        for a, b in zip(word, word[1:] + word[:1]):
            adjacency[-a].append(b)
            adjacency[b].append(-a)
    assert all(len(row) == 2 for row in adjacency.values())
    circles = components(adjacency)
    curve = {s: i for i, part in enumerate(circles) for s in part}
    assert all(curve[s] == curve[-s] for s in adjacency)
    sides = Counter(curve[s] for s in range(1, m + 1))
    faces = Counter()
    for word in words:
        assert len({curve[s] for s in word}) == 1
        faces[curve[word[0]]] += 1
    euler = [1 - sides[i] + faces[i] for i in range(len(circles))]
    assert all(t in (1, 2) for t in euler) and euler.count(1) <= 1
    assert len(words) == m + len(circles) - euler.count(1)
    return euler.count(1)


def check_layout(layout, m):
    by_word = defaultdict(list)
    for i, row in enumerate(layout):
        for word in row:
            by_word[word].append(i)
    if any(len(rows) % 2 for rows in by_word.values()):
        return None
    words = []
    ids = [[] for row in layout]
    for word, rows in by_word.items():
        for a, b in zip(rows[::2], rows[1::2]):
            i = len(words)
            words.append(word)
            ids[a].append(i)
            ids[b].append(i)
    edges = {i: [] for i in range(len(words))}
    pins = set()
    matrix = []
    for a, *other in ids:
        w = 1 << a
        if other:
            b, = other
            edges[a].append(b)
            edges[b].append(a)
            w ^= 1 << b
        else:
            pins.add(a)
        matrix.append(w)
    free = sum(c.isdisjoint(pins) for c in components(edges))
    assert binary_rank(matrix) == len(words) - free >= m - 1
    projective = check_polygons(words, m)
    return free, max(map(len, words)), projective


if __name__ == '__main__':
    certificates = varied = projective = 0
    maxima = [0, 0]
    for n, shapes in small_plane_maps(4):
        c = tuple(i ^ 1 for i in range(n))
        for rotation in shapes:
            for h in edge_pairings(c):
                if not certified_c2(half_group(rotation, c, h)):
                    continue
                rows = tuple(quartet_rows(rotation, c, h))
                for layout in product(*(cuts(row) for row in rows)):
                    stats = check_layout(layout, n // 4)
                    if stats is None:
                        continue
                    b, width, has_projective = stats
                    certificates += 1
                    varied += width >= 3
                    projective += has_projective
                    maxima = [max(maxima[0], b), max(maxima[1], width)]
    print(f'{certificates} certified layouts, {varied} with width >= 3, '
          f'{projective} projective cases, maximum (free clocks, width)={maxima}')

    a = (0, 2, 4, 6, 8, 3, 7, 5, 10, 1, 11, 9)
    h = (5, 4, 8, 9, 1, 0, 10, 11, 2, 3, 6, 7)
    c = tuple(i ^ 1 for i in range(12))
    layout = (((-1,), (1, 2, -3)), ((-2,), (1, 2, -3)),
              ((-2,), (-1,)), ((-3,), (-3,)))
    assert certified_c2(half_group(a, c, h))
    assert all(split in cuts(row) for split, row in zip(layout, quartet_rows(a, c, h)))
    assert check_layout(layout, 3) == (2, 3, 0)
    print('six-edge positive example: two unpinned clocks and width three')
