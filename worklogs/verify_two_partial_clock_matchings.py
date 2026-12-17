"""Exhaust the two-partial-matching full-column-rank formula through six slots."""
from functools import cache
from itertools import product
from math import comb, prod

from verify_shift_rail_clock_synchronization import components, rank


def matchings(points, allow_fixed):
    if not points:
        yield ()
        return
    start, *rest = points
    if allow_fixed:
        for pairs in matchings(rest, allow_fixed):
            yield ((start, start), *pairs)
    for j, target in enumerate(rest):
        for pairs in matchings(rest[:j]+rest[j+1:], allow_fixed):
            yield ((start, target), *pairs)


def actions(n, allow_fixed):
    for pairs in matchings(list(range(n)), allow_fixed):
        p = list(range(n))
        for i, j in pairs:
            p[i], p[j] = j, i
        yield tuple(p)


@cache
def polygon_rows(k, t):
    roots = [i for i, j in enumerate(t) if i < j]
    columns = {x: idx for idx, root in enumerate(roots) for x in (root, t[root])}
    rows = []
    for circuit in components(k, t):
        if all(k[i] != i for i in circuit):
            rows.append(sum(1 << columns[i] for i in circuit if t[i] > i))
    return tuple(rows)


def check(n):
    partial = tuple(actions(n, True))
    full = tuple(actions(n, False))
    cases = passing = 0
    for k, l in product(partial, repeat=2):
        sizes = [len(block) for block in components(k, l)]
        predicted = (0 if any(s % 2 for s in sizes) else
                     prod(comb(s, s//2) // (s//2+1) for s in sizes))
        actual = sum(rank((*polygon_rows(k, t), *polygon_rows(l, t))) == n//2
                     for t in full)
        assert actual == predicted, (k, l, actual, predicted)
        cases += len(full)
        passing += actual
    return cases, passing


if __name__ == '__main__':
    for n in (2, 4, 6):
        print(n, check(n))
