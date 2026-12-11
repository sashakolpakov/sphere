"""Check the two permutation counts for a disjoint minor over F_3."""

from collections import Counter
from itertools import combinations, permutations, product
from math import factorial
from random import Random


def rank(rows):
    a = [[v % 3 for v in row] for row in rows]
    r = 0
    for col in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(r, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        # Both nonzero scalars in F_3 are their own inverses.
        base = [(v * a[r][col]) % 3 for v in a[r]]
        for i in range(r + 1, len(a)):
            if a[i][col]:
                a[i] = [(v - a[i][col] * w) % 3 for v, w in zip(a[i], base)]
        r += 1
    return r


def submatrix(b, rows, cols):
    return [[b[i][j] for j in cols] for i in rows]


def largest_disjoint_minor(b):
    n = len(b)
    for k in range(n // 2, 0, -1):
        for rows in combinations(range(n), k):
            rest = [j for j in range(n) if j not in rows]
            for cols in combinations(rest, k):
                if rank(submatrix(b, rows, cols)) == k:
                    return rows, cols
    return (), ()


def alternating(n, entries):
    b = [[0] * n for _ in range(n)]
    for (i, j), x in zip(combinations(range(n), 2), entries, strict=True):
        b[i][j], b[j][i] = x, -x % 3
    return b


def audit_block(b, rng, align):
    n = len(b)
    I, J = largest_disjoint_minor(b)
    k, q = len(I), (len(I) + 2) // 3
    assert 1 <= k <= rank(b) <= 4 * k
    planted = rng.sample(range(n), n)
    red_i = [i for i in range(n) if planted[i] in I]
    red_j = [i for i in range(n) if planted[i] in J]
    f = [[rng.randrange(3) for _ in range(n)] for _ in range(n)]
    if align:
        for i in red_i:
            for j in J:
                f[i][j] = b[planted[i]][j]
    a = [[(b[planted[i]][planted[l]] - f[i][planted[l]] + f[l][planted[i]]) % 3
          for l in range(n)] for i in range(n)]
    low = []
    profiles_seen = Counter()
    for phi in permutations(I):
        u = [[(b[g][j] - f[i][j]) % 3 for j in J] for i, g in zip(red_i, phi)]
        if rank(u) < q:
            low.append(phi)
        else:
            profiles = Counter(zip(*u))
            assert len(profiles) >= q
            ways = 1
            for mult in profiles.values():
                ways *= factorial(mult)
            assert ways <= factorial(k - q + 1)
        actual = 0
        for psi in permutations(J):
            agrees = all(b[g][h] == (a[i][l] + f[i][h] - f[l][g]) % 3
                         for i, g in zip(red_i, phi) for l, h in zip(red_j, psi))
            demanded = all(tuple(u[z][J.index(h)] for z in range(k)) ==
                           tuple((a[i][l] - f[l][g]) % 3 for i, g in zip(red_i, phi))
                           for l, h in zip(red_j, psi))
            assert agrees == demanded
            actual += agrees
        profiles_seen['low' if rank(u) < q else 'high'] += actual
    if low:
        base = low[0]
        for phi in low:
            perm = [base.index(g) for g in phi]
            mat = [[int(perm[i] == j) - int(i == j) for j in range(k)] for i in range(k)]
            unvisited = set(range(k))
            cycles = 0
            while unvisited:
                i = next(iter(unvisited))
                cycles += 1
                while i in unvisited:
                    unvisited.remove(i)
                    i = perm[i]
            assert k - cycles == rank(mat) <= 2 * (q - 1)
        assert len(low) <= 2**k * k**(2 * (q - 1))
    assert sum(profiles_seen.values()) >= 1  # The planted matching is included.
    return profiles_seen


if __name__ == '__main__':
    for coeff in product(range(3), repeat=6):
        b = alternating(4, coeff)
        I, J = largest_disjoint_minor(b)
        assert len(I) <= rank(b) <= 4 * len(I)
    rng = Random(381947)
    counts = Counter()
    for n in (6, 8, 10):
        b = alternating(n, [int(j == i + n // 2) for i, j in combinations(range(n), 2)])
        for align in (True, False):
            counts.update(audit_block(b, rng, align))
    assert counts['high'] and counts['low']
    print('729 alternating matrices; compatible partial assignments', dict(counts))
