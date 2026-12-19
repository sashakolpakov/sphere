"""Check the arbitrary-r saturation and the contiguous packet group characters."""

from itertools import permutations
from math import gcd
from random import Random

from verify_binary_four_return_rank import rank
from verify_complementary_matching_forests import number
from verify_positive_tree_branch_extension import cycles, inverse


def path(*maps):
    image = tuple(range(len(maps[0])))
    for p in maps:
        image = tuple(p[i] for i in image)
    return image


def from_order(order):
    table = [None] * len(order)
    for i, j in zip(order, order[1:] + order[:1]):
        table[i] = j
    return tuple(table)


def genus(a, b):
    return (len(a) + 2 * number(a, b) - len(cycles(a))
            - len(cycles(b)) - len(cycles(path(a, b)))) // 2


def homology_dim(p, r, w, prime):
    # Contract a spanning tree, then use all six literal oriented word lifts.
    n = len(p)
    maps = (p, r, w)
    backward = tuple(inverse(a) for a in maps)
    parent = list(range(n))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    retained = set()
    for k, perm in enumerate(maps):
        for i, j in enumerate(perm):
            a, b = root(i), root(j)
            if a == b:
                retained.add(k * n + i)
            else:
                parent[a] = b
    assert len(retained) == 2 * n + 1
    basis = {}
    for word in ((1,), (2,), (1, 3), (3, 2), (3,), (-3, -1, 2, 1, -2)):
        seen = set()
        for start in range(n):
            if start in seen:
                continue
            row = {}
            i = start
            while i not in seen:
                seen.add(i)
                for step in word:
                    k = abs(step) - 1
                    j = maps[k][i] if step > 0 else backward[k][i]
                    edge = k * n + (i if step > 0 else j)
                    if edge in retained:
                        row[edge] = (row.get(edge, 0) + (1 if step > 0 else -1)) % prime
                        if not row[edge]:
                            del row[edge]
                    i = j
            while row:
                pivot = min(row)
                scale = row[pivot]
                if pivot not in basis:
                    basis[pivot] = {j: x * pow(scale, -1, prime) % prime
                                    for j, x in row.items()}
                    break
                for j, x in basis[pivot].items():
                    row[j] = (row.get(j, 0) - scale * x) % prime
                    if not row[j]:
                        del row[j]
    return len(retained) - len(basis)


def check_general(p, r, w):
    n = len(p)
    q = path(inverse(p), r, p, inverse(r))
    pwr = path(p, w, r)
    h = rank([(1 << i) ^ (1 << p[i]) ^ (1 << pwr[i]) ^ (1 << r[i]) for i in range(n)])
    o = number(r, w)
    assert h <= n - o
    b = homology_dim(p, r, w, 2)
    gap = (4 * n + 2 - 2 * h - sum(len(cycles(a)) for a in
           (p, r, path(p, w), path(w, r), w, path(w, q))))
    assert b <= gap <= 2 * b
    if not b:
        g = genus(p, w) + genus(r, w) + genus(q, w)
        fixed = sum(i == j for i, j in enumerate(w))
        assert 2 * g + fixed + len(cycles(q)) + 2 <= 2 * (number(p, w) + number(q, w))
        if len(cycles(q)) == len(cycles(p)) == 1:
            assert fixed == 1 and not g and h == n - o
    return q


def functional_data(f):
    seen = set()
    components = 0
    period = 0
    for i in range(len(f)):
        steps = {}
        while i not in seen and i not in steps:
            steps[i] = len(steps)
            i = f[i]
        if i in steps:
            components += 1
            period = gcd(period, len(steps) - steps[i])
        seen.update(steps)
    return components, period


def check_contiguous(order, offset):
    m = len(order)
    d = 2 * m + 1
    p = from_order(tuple(range(d)))
    w = (0,) + tuple(i + 1 if i % 2 else i - 1 for i in range(1, d))
    q = from_order((0,) + tuple(j for i in order for j in (2 * i - 1, 2 * i)))
    word = (0,) + tuple(range(2, d, 2)) + tuple(2 * i - 1 for i in order)
    assert path(p, q) == from_order(word)
    r = [None] * d
    for j, i in enumerate(word):
        r[i] = (j + offset) % d
    assert path(inverse(p), r, p, inverse(r)) == q
    if genus(r, w):
        assert homology_dim(p, r, w, 2)
        return False
    destinations = tuple((r[j] + 1) // 2 for j in range(0, d, 2))
    components, period = functional_data(destinations)
    for prime in (2, 3, 5):
        expected = components - number(r, w) + (period % prime == 0)
        assert homology_dim(p, r, w, prime) == expected
    return True


def main():
    rng = Random(10815)
    for d in range(1, 19):
        for j in range(20):
            p = from_order(tuple(range(d))) if j % 2 else tuple(rng.sample(range(d), d))
            r = from_order(tuple(rng.sample(range(d), d))) if j % 2 == 0 else tuple(rng.sample(range(d), d))
            sites = rng.sample(range(d), d)
            w = list(range(d))
            for j in range(rng.randrange(d // 2 + 1)):
                a, b = sites[2 * j:2 * j + 2]
                w[a], w[b] = b, a
            check_general(p, r, w)
    total = planar = 0
    for m in range(1, 6):
        for order in permutations(range(1, m + 1)):
            for offset in range(2 * m + 1):
                total += 1
                planar += check_contiguous(order, offset)
    print(f"360 general checks; {total} contiguous actions, "
          f"{planar} planar arbitrary-r cases checked in three characteristics")


if __name__ == "__main__":
    main()
