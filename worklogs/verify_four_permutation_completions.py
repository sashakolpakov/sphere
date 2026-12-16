"""Check the four-matching sphere level against recognition in every full-rim fibre."""

from collections import defaultdict
from functools import cache
from itertools import permutations, product

from verify_full_wreath_native_doubling import compose, inverse
from verify_sector_interval_splices import components
from verify_two_matching_completions import cycle_count, native


@cache
def row_data(row):
    p0, p1, p2, p3 = row
    positives, negatives = [p1, p2], [p0, p3]
    for x in row:
        if x in positives and x in negatives:
            positives.remove(x)
            negatives.remove(x)
    if len(positives) == 2:
        return (2, *row)
    if positives:
        return (1, positives[0], negatives[0])
    return (0,)


@cache
def verdict(a, q, r):
    b, d = compose(q, inverse(r)), compose(a, inverse(r))
    value = sum(cycle_count(p) for p in (a, b, compose(b, a), q, d, compose(d, q)))
    return value, native(a, q, r)


def free_rank(signature, n):
    edges = []
    for row in signature:
        if row[0] == 2:
            return None
        if row[0] == 1:
            edge = list(range(n))
            x, y = row[1:]
            edge[x], edge[y] = y, x
            edges.append(edge)
    return components(tuple(range(n)), *edges)[1]


def check(n):
    stock = list(permutations(range(n)))
    rings = [r for r in stock if cycle_count(r) == 1]
    fibres = defaultdict(set)
    total = spheres = 0
    for a, q, r in product(stock, stock, rings):
        result = verdict(a, q, r)
        # Change the naming of the row set, keeping the column names fixed.
        for p0 in stock:
            signature = tuple(row_data((j, a[j], q[j], r[j])) for j in p0)
            fibres[signature].add(result)
            total += 1
            spheres += result[1]
    positive = 0
    nonconstant = 0
    for signature, outputs in fibres.items():
        targets = {value for value, sphere in outputs if sphere}
        assert len(targets) <= 1
        if targets:
            target, = targets
            assert outputs == {(value, value == target) for value, _ in outputs}
            assert all(value <= target for value, _ in outputs)
            positive += 1
            nonconstant += int(len(outputs) > 1)
        rank = free_rank(signature, n)
        if rank is not None:
            for value, sphere in outputs:
                assert value <= 2*n + 2*rank + 2
                assert sphere == (value == 2*n + 2*rank + 2)
    print(n, total, spheres, len(fibres), positive, nonconstant)


if __name__ == '__main__':
    for degree in range(1, 5):
        check(degree)
