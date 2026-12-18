"""Trace the two port paths in a capped sextuple and certify the cyclic quotient."""

from collections import defaultdict
from itertools import combinations

from verify_factorial_three_corner_registrations import compose, cycles, inverse, verify_caps


def setup(partners):
    p, minus, u = verify_caps(partners)
    h = compose(p, minus)
    n = len(p)
    m = 6 * len(partners)
    f = [list(range(n)), p, compose(p, inverse(u))]
    g = [compose(inverse(matching), h) for matching in f]
    phases = [0] * n
    paths = []
    for i, j in enumerate(partners):
        pivot = 6 * i
        b = 6 * j + 2
        c = b + 2
        phases[pivot + 1] = phases[2 * m + c + 1] = 1
        paths.extend(
            [
                [
                    (m + pivot + 1, 0, 1), (pivot + 1, 2, -1),
                    (m + pivot, 2, 1), (m + pivot + 1, 2, 1),
                    (2 * m + c + 1, 2, 1),
                ],
                [
                    (pivot, 1, 1), (m + b, 1, 1), (2 * m + c + 1, 1, 1),
                    (b, 2, 1), (pivot + 1, 1, -1),
                ],
            ]
        )

    # (i,c,+1) is a left corner just after colour c. The reverse is its rt-mate.
    corner = {}
    face_count = 0
    for c in range(3):
        next_colour = (c + 1) % 3
        tour = compose(inverse(f[c]), f[next_colour])
        for orbit in cycles(tour):
            for position, i in enumerate(orbit):
                corner[i, c, 1] = (face_count, 2 * position)
                right_site = f[next_colour][i]
                left_site = h[right_site]
                source_colour = (c - phases[left_site]) % 3
                corner[left_site, source_colour, -1] = (face_count, 2 * position + 1)
            face_count += 1
    assert len(corner) == 6 * n

    successor = []
    for i in range(n):
        for c in range(3):
            next_colour = (c + phases[i]) % 3
            successor.append(3 * g[next_colour][i] + next_colour)
    face_words = [[dart // 3 + 1 for dart in orbit] for orbit in cycles(successor)]
    return phases, paths, corner, face_words


def crossing_pairs(paths, corner, parallel=None):
    parallel = parallel or {}
    turns = defaultdict(list)
    for circuit, path in enumerate(paths):
        for step, edge in enumerate(path):
            i, c, sign = path[step - 1]
            initial_face, index = corner[edge]
            terminal_face, previous_index = corner[i, c, -sign]
            assert initial_face == terminal_face, (circuit, step)
            site, colour, outgoing = edge
            a = (index, outgoing * parallel.get((circuit, site, colour), 0))
            b = (previous_index, -sign * parallel.get((circuit, i, c), 0))
            a, b = sorted((a, b))
            turns[initial_face].append((circuit, a, b))
    crossings = []
    for face, chords in turns.items():
        for (first, a, b), (second, c, d) in combinations(chords, 2):
            assert len({a, b, c, d}) == 4
            if (a < c < b) != (a < d < b):
                crossings.append((face, first, second))
    return crossings


def cyclic_reduce(word):
    reduced = []
    for x in word:
        if not x:
            continue
        if reduced and reduced[-1] == -x:
            reduced.pop()
        else:
            reduced.append(x)
    while len(reduced) > 1 and reduced[0] == -reduced[-1]:
        reduced = reduced[1:-1]
    return reduced


def eliminate_short_rows(n, original):
    words = list(original)
    images = list(range(n + 1))
    while True:
        usable = [
            row for row in words
            if 1 <= len(row) <= 2 and len(set(map(abs, row))) == len(row)
        ]
        if not usable:
            return images, [word for word in words if word]
        row = min(usable, key=len)
        first = row[0]
        replacement = 0 if len(row) == 1 else -row[1] * (1 if first > 0 else -1)

        def substitute(x):
            if abs(x) != abs(first):
                return x
            return replacement if x > 0 else -replacement

        images = [substitute(x) for x in images]
        words = [cyclic_reduce(map(substitute, word)) for word in words]


def check_local_repair():
    phases, paths, corner, face_words = setup([0])
    assert not crossing_pairs(paths, corner)
    images, remaining = eliminate_short_rows(len(phases), face_words)
    a, b, c = images[1], images[2], images[18]
    assert len({abs(a), abs(b), abs(c)}) == 3
    assert {abs(x) for x in images} == {0, abs(a), abs(b), abs(c)}
    assert remaining == [[a, c, a, c, b, -a, b, -a, b, c]]
    port_words = [
        cyclic_reduce(sign * images[i + 1] for i, colour, sign in path) for path in paths
    ]
    assert port_words == [[a, -b, a, a, c], [a, c, -b]]
    saturation_walk = [(1, 2, -1), (22, 2, -1), (1, 1, -1), (17, 0, -1)]
    assert not crossing_pairs([saturation_walk], corner)
    assert cyclic_reduce(sign * images[i + 1] for i, colour, sign in saturation_walk) == [
        -b, a, -b, -c
    ]
    other_path = [(1, 0, 1), (17, 1, 1), (6, 2, -1), (1, 2, 1), (7, 0, -1)]
    parallel = {(0, 1, 2): -1, (1, 1, 2): 1}
    assert not crossing_pairs([other_path, saturation_walk], corner, parallel)
    assert cyclic_reduce(sign * images[i + 1] for i, colour, sign in other_path) == [
        b, c, -a, b, -a
    ]
    print("Disjoint ports for both cyclic groups and the three-generator presentation verified.")


if __name__ == "__main__":
    check_local_repair()
    for partners in ([1, 0], [1, 2, 0], [2, 0, 4, 1, 3]):
        phases, paths, corner, face_words = setup(partners)
        crossings = crossing_pairs(paths, corner)
        images, remaining = eliminate_short_rows(len(phases), face_words)
        k = len(partners)
        assert len(set(map(abs, images))) - 1 == 3 * k
        assert len(remaining) == 1 and len(remaining[0]) == 10 * k
        assert len({face for face, first, second in crossings}) <= 1
        print(f"{k} sextuples: {len(crossings)} crossing pairs for the proposed turns.")
