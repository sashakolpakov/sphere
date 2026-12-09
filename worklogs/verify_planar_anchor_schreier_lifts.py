"""Compare the two lift formulas with Regina on every small named sphere parent."""

import argparse
from collections import Counter
from itertools import combinations, permutations, product

import regina


def relative(left, right):
    inverse = [0] * len(left)
    for source, target in enumerate(left):
        inverse[target] = source
    return tuple(inverse[target] for target in right)


def orbit(start, generators):
    seen = {start}
    pending = [start]
    while pending:
        point = pending.pop()
        for row in generators:
            target = row[point]
            if target not in seen:
                seen.add(target)
                pending.append(target)
    return seen


def connected_planar(rows):
    size = len(rows[0])
    relatives = [relative(left, right) for left, right in combinations(rows, 2)]
    if len(orbit(0, relatives)) != size:
        return False
    faces = 0
    for row in relatives:
        remaining = set(range(size))
        while remaining:
            remaining -= orbit(next(iter(remaining)), [row])
            faces += 1
    return faces - size == 2


def sphere(rows):
    n = len(rows[0])
    tri = regina.Triangulation3()
    tetrahedra = [tri.newTetrahedron() for _ in range(2 * n)]
    identity = regina.Perm4()
    for colour, row in enumerate(rows):
        for source, target in enumerate(row):
            tetrahedra[source].join(colour, tetrahedra[n + target], identity)
    return tri.isSphere()


def extend(row, after=None):
    n = len(row)
    result = list(row) + [n]
    if after is not None:
        result[after], result[n] = result[n], result[after]
    return tuple(result)


def check_lifts(anchor, fourth, wanted, counts, kind):
    for site in [None, *range(len(fourth))]:
        rows = [*anchor, extend(fourth, site)]
        approved = site in wanted
        actual = sphere(rows)
        if actual != approved:
            raise AssertionError((rows, site, wanted, actual))
        counts[kind, actual] += 1


def check_parent(anchor, fourth, counts):
    n = len(fourth)
    returns = [relative(row, fourth) for row in anchor]
    for i in range(3):
        for a in range(n):
            enlarged = [extend(row, a if colour == i else None)
                        for colour, row in enumerate(anchor)]
            wanted = orbit(a, [returns[i]]) | {None}
            check_lifts(enlarged, fourth, wanted, counts, "one edge")

    for i, j in combinations(range(3), 2):
        k = 3 - i - j
        face_return = relative(anchor[i], anchor[j])
        for a in range(n):
            first = orbit(a, [returns[i]])
            first_component = orbit(a, [returns[i], returns[k]])
            for c in orbit(a, [face_return]):
                second = orbit(c, [returns[j]])
                second_component = orbit(c, [returns[j], returns[k]])
                clean = (first - second_component) | (second - first_component)
                wanted = {None} | (first & second) | clean
                enlarged = [extend(row, {i: a, j: c}.get(colour))
                            for colour, row in enumerate(anchor)]
                assert connected_planar(enlarged)
                check_lifts(enlarged, fourth, wanted, counts, "two edges")
                for site in clean:
                    rows = [*enlarged, extend(fourth, site)]
                    x = n
                    complementary = [relative(rows[i], rows[3]),
                                     relative(rows[j], rows[3])]
                    component = orbit(x, complementary)
                    assert site in component and rows[3][site] == x
                    assert [colour for colour, row in enumerate(rows)
                            if row[x] == x] == [k]
                    counts["noncancellable at the new pair"] += 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=int, default=3)
    n = parser.parse_args().size
    if n < 1:
        parser.error("size must be positive")
    perms = list(permutations(range(n)))
    counts = Counter()
    for second, third in product(perms, repeat=2):
        anchor = (tuple(range(n)), second, third)
        if not connected_planar(anchor):
            continue
        for fourth in perms:
            if sphere([*anchor, fourth]):
                counts["sphere parents"] += 1
                check_parent(anchor, fourth, counts)
    for label, total in counts.items():
        print(label, total)


if __name__ == "__main__":
    main()
