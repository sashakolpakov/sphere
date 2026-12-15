"""Compare the tree-shore positive presentation with native Regina tables."""

from collections import Counter
from itertools import permutations
from math import comb

from regina import engine as regina


def compose(left, right):
    return tuple(left[i] for i in right)


def inverse(permutation):
    back = [0] * len(permutation)
    for x, y in enumerate(permutation):
        back[y] = x
    return tuple(back)


def cycles(permutation):
    unseen = set(range(len(permutation)))
    parts = []
    while unseen:
        i = next(iter(unseen))
        part = []
        while i in unseen:
            unseen.remove(i)
            part.append(i)
            i = permutation[i]
        parts.append(part)
    return parts


def native_table(r, v, t):
    p = len(r)
    table = regina.Triangulation3()
    cells = table.newTetrahedra(2 * p)
    identity = regina.Perm4()
    for colour, row in enumerate((r, compose(t, v), range(p), t)):
        for black, white in enumerate(row):
            cells[black].join(colour, cells[p + white], identity)
    return table


def verify_tree(r, v):
    p = len(r)
    c = compose(v, inverse(r))
    assert len(cycles(r)) + len(cycles(v)) == p + 1 and len(cycles(c)) == 1
    count = 0
    for t in permutations(range(p)):
        table = native_table(r, v, t)
        rows = [part for word in (t, compose(t, v), compose(t, inverse(r)), compose(t, c))
                for part in cycles(word)]
        incidence = regina.MatrixInt(len(rows), p)
        for j, part in enumerate(rows):
            for i in part:
                incidence.set(j, i, 1)
        assert regina.AbelianGroup(incidence) == table.homology()
        twice_genus = p + 1 - len(cycles(t)) - len(cycles(compose(t, c)))
        sphere = table.isSphere()
        assert twice_genus or sphere
        if sphere:
            assert twice_genus <= 2 * min(p - len(cycles(r)), p - len(cycles(v)))
            count += 1
    return count


def verify_one_short_arm(p):
    r = tuple(range(1, p - 1)) + (0, p - 1)
    v = (*range(p - 2), p - 1, p - 2)
    q = inverse(r[:-1])
    counts = Counter()
    for permutation in permutations(range(p - 1)):
        twice_genus = p - len(cycles(permutation)) - len(cycles(compose(permutation, q)))
        extended = (*permutation, p - 1)
        for t in (extended, compose(extended, v)):
            table = native_table(r, v, t)
            assert table.homology().rank() == twice_genus
            assert table.isSphere() == (twice_genus == 0)
            counts[twice_genus // 2] += 1
    assert counts[0] == 2 * comb(2 * p - 2, p - 1) // p
    return counts


if __name__ == "__main__":
    for r, v in (
        ((1, 0, 3, 2, 4), (0, 2, 1, 4, 3)),
        ((1, 2, 0, 3, 4), (0, 3, 4, 1, 2)),
    ):
        print("Successful permutations on five sites:", verify_tree(r, v), flush=True)
    for size in (5, 6, 7):
        print(size, verify_one_short_arm(size), flush=True)
