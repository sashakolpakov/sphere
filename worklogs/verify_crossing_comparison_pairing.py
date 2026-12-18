"""Compare the crossing formula with the binary Schreier rows."""

from itertools import permutations
from random import Random

from verify_modular_corner_returns import cycles


def alternates(i, j, k, l):
    i, j = sorted((i, j))
    return (i < k < j) != (i < l < j)


def rank(rows):
    pivots = {}
    for v in rows:
        while v and v.bit_length() in pivots:
            v ^= pivots[v.bit_length()]
        if v:
            pivots[v.bit_length()] = v
    return len(pivots)


def check(partner, s, r):
    n = len(s)
    pairs = [(i, j) for i, j in enumerate(partner) if i < j]
    matrix = [sum(1 << t for t, (k, l) in enumerate(pairs) if alternates(i, j, k, l))
              for i, j in pairs]

    def system(p):
        groups = [set(row) for row in cycles([p[j] for j in partner])]
        signed = [sum(1 << k for k, (i, j) in enumerate(pairs) if (i in row) != (j in row))
                  for row in groups]
        starts = [[i for i in range(n) if p[i] in row] for row in groups]
        return signed, starts

    first, _ = system([(i+1) % n for i in range(n)])
    left, ls = system(s)
    right, rs = system(r)
    grouped_matrix = []
    for x, starts in zip(left, ls):
        transformed = 0
        for i, row in enumerate(matrix):
            if x >> i & 1:
                transformed ^= row
        values = []
        for y, ends in zip(right, rs):
            actual = (transformed & y).bit_count() % 2
            grouped = sum(alternates(4*i+3, 4*s[i], 4*j+2, 4*r[j]+1)
                          for i in starts for j in ends) % 2
            assert actual == grouped
            values.append(grouped)
        grouped_matrix.append(sum(v << i for i, v in enumerate(values)))
    assert (rank(first+left+right) == len(pairs)) == (2*rank(grouped_matrix) == rank(matrix))


def orbit_count(p, q):
    remaining = set(range(len(p)))
    count = 0
    while remaining:
        stack = [next(iter(remaining))]
        count += 1
        while stack:
            i = stack.pop()
            if i in remaining:
                remaining.remove(i)
                stack.extend((p[i], q[i]))
    return count


def check_positive(p, s, r):
    n = len(p)
    clock = [(i+1) % n for i in range(n)]

    def rows(c):
        return list(cycles([c[i] for i in p]))

    raw = [sum(1 << j for j in range(n)
               if alternates(8*i+7, 8*s[i], 8*j+6, 8*r[j]+1)) for i in range(n)]
    us = [(x-1) % n for x in s]
    ur = [(x-1) % n for x in r]
    assert rank(raw) == len(cycles(ur)) - orbit_count(us, ur)
    components = orbit_count(s, r)
    assert rank(raw) == len(cycles(s)) - components
    inverse_s = [0] * n
    for i, j in enumerate(s):
        inverse_s[j] = i
    relative = [inverse_s[j] for j in r]
    assert len(cycles(s)) + len(cycles(r)) + len(cycles(relative)) == n + 2*components
    first = rows(list(range(n))) + rows(clock)
    left, right = rows(s), rows(r)
    direct = rank([sum(1 << i for i in row) for row in first + left + right])
    grouped = []
    for row in left:
        result = 0
        for t, col in enumerate(right):
            cross = sum(alternates(8*i+7, 8*s[i], 8*j+6, 8*r[j]+1)
                        for i in range(n) if s[i] in row
                        for j in range(n) if r[j] in col)
            result |= (cross % 2) << t
        grouped.append(result)
    assert (direct == n) == (2*rank(grouped) == n+1-len(first))


if __name__ == '__main__':
    rng = Random(39)
    for n in range(3, 9):
        pages = [p for p in permutations(range(n))
                 if len(cycles(p))+len(cycles([(j-1) % n for j in p])) == n+1]
        for _ in range(200):
            order = list(range(n))
            rng.shuffle(order)
            partner = list(range(n))
            count = rng.randrange(n//2+1)
            for i, j in zip(order[:2*count:2], order[1:2*count:2]):
                partner[i], partner[j] = j, i
            s, r = rng.choice(pages), rng.choice(pages)
            check(partner, s, r)
            check_positive(order, s, r)
    print('Verified the grouped crossing matrix against the binary return rows.')
