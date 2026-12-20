"""Test both orbit trees and decoding parameters on minimal permutation tours."""

from itertools import combinations, pairwise, permutations, product
from random import Random

from verify_double_coset_paths import perm, rank
from verify_four_term_deletion import parts, tour
from verify_minimal_tour import differences, partition
from verify_residue_complements import cycles, inv, length, mul, prefixes


def dist(a, b):
    return length(mul(inv(a), b))


def charge(a, b):
    return (length(a) + length(b) - dist(a, b)) // 2


def binary(q):
    return rank([[i + 1 for i in c] for x in q for c in cycles(x)])


def tree(left, right, edges):
    pairs = set()
    for name in set(edges):
        ends = {(left[i], right[i]) for i, e in enumerate(edges) if e == name}
        assert len(ends) == 1 and pairs.isdisjoint(ends)
        pairs.update(ends)
    assert len(pairs) == len(set(left)) + len(set(right)) - 1
    seen = {left[0]}
    while True:
        far = {b for a, b in pairs if a in seen}
        more = {a for a, b in pairs if b in far}
        if more == seen:
            break
        seen = more
    assert seen == set(left) and far == set(right)


def expand_step(a, b):
    moved = {i for i, y in enumerate(a) if b[i] != y}
    strings = {}
    for u in a, b:
        for c in cycles(u):
            if moved.isdisjoint(c):
                assert all(a[i] == b[i] for i in c)
            for i in moved.intersection(c):
                w = []
                j = u[i]
                while j not in moved:
                    w.append(j)
                    j = u[j]
                assert strings.setdefault(j, w) == w
    assert set(strings) == moved
    assert len(moved) <= 2 * dist(a, b)


def check(q, insert=False):
    n = len(q[0])
    assert parts(*differences(q + q[:1])) == 1
    assert sum(map(length, differences(q + q[:1]))) == 2 * n - 2
    if binary(q) != n:
        return
    for i, j in combinations(range(len(q)), 2):
        a, b = q[i], q[j]
        arc = q[i : j + 1]
        back = q[j:] + q[: i + 1]
        left, right = differences(arc), differences(back)
        tree(partition(left), partition(right), partition([mul(inv(a), b)]))
        tree(partition(arc), partition(back), partition([a, b]))
        for path, other in [(arc, back), (back, arc)]:
            r = parts(*differences(path))
            t = parts(*path)
            v = sum(parts(x, y) for x, y in pairwise(path))
            e = sum(len(cycles(p)) for p in path[1:-1]) - v + t
            assert sum(map(length, differences(path))) + dist(a, b) == 2 * (n - r)
            assert n - binary(other) == e
            assert charge(a, b) == e + r - t
    for i, (a, b) in enumerate(pairwise(q + q[:1])):
        expand_step(a, b)
        if insert:
            mids = [mul(a, x) for x in prefixes(mul(inv(a), b))]
            for x, y in product(mids, repeat=2):
                assert charge(x, y) >= charge(a, b)
            for x in mids:
                check(q[: i + 1] + [x] + q[i + 1 :])


def bins(m):
    n = 4 * m + 1

    def outside(*omitted):
        return perm(n, [0] + [i for i in range(1, n) if (i - 1) // m not in omitted])

    q = [outside(i) for i in range(4)]
    u, v = outside(0, 1), outside(2, 3)
    assert all(charge(a, b) == 2 * m for a, b in combinations(q, 2))
    assert charge(u, v) == 0
    assert binary(q) == n
    check(q)
    check([q[0], u, q[1], q[2], v, q[3]])


if __name__ == "__main__":
    rng = Random(90251)
    for n in range(1, 10):
        for _ in range(3):
            k = tour(n, rng)[:-1]
            for g in permutations(range(n)) if n <= 4 else map(inv, k):
                q = [mul(g, x) for x in k]
                check(q, insert=n <= 3)
            if n <= 7:
                visits = []
                for a, b in pairwise(k + k[:1]):
                    visits.append(a)
                    for c in cycles(mul(inv(a), b)):
                        for i in reversed(c[1:]):
                            a = mul(a, perm(n, [c[0], i]))
                            visits.append(a)
                    assert a == b
                check(visits)
    for m in [1, 2, 7, 18]:
        bins(m)
    print("Verified arc ranks, orbit trees, insertions and the four-bin gain.")
