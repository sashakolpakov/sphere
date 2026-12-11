"""Check the two permutation counts for a disjoint minor over F_3."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import factorial, prod
from random import Random


def rank(rows, prime=3):
    a = [[v % prime for v in row] for row in rows]
    r = 0
    for col in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(r, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inverse = pow(a[r][col], -1, prime)
        base = [(v * inverse) % prime for v in a[r]]
        for i in range(r + 1, len(a)):
            if a[i][col]:
                a[i] = [(v - a[i][col] * w) % prime for v, w in zip(a[i], base)]
        r += 1
    return r


def sign(seq):
    return (-1) ** sum(x > y for i, x in enumerate(seq) for y in seq[i + 1:])


def determinant(mat):
    return sum(sign(p) * prod(row[j] for row, j in zip(mat, p))
               for p in permutations(range(len(mat)))) % 3


def pfaffian(b, indices):
    if not indices:
        return 1
    i = indices[0]
    return sum((-1) ** (j - 1) * b[i][indices[j]]
               * pfaffian(b, indices[1:j] + indices[j + 1:])
               for j in range(1, len(indices))) % 3


def check_pfaffian_identity(b):
    w = tuple(range(len(b)))
    k = len(w) // 2
    total = 0
    for I in combinations(w, k):
        J = tuple(j for j in w if j not in I)
        total += sign(I + J) * determinant(submatrix(b, I, J))
    assert ((-1) ** (k * (k - 1) // 2) * total - 2**k * pfaffian(b, w)) % 3 == 0


def submatrix(b, rows, cols):
    return [[b[i][j] for j in cols] for i in rows]


def largest_disjoint_minor(b, prime=3):
    n = len(b)
    for k in range(n // 2, 0, -1):
        for rows in combinations(range(n), k):
            rest = [j for j in range(n) if j not in rows]
            for cols in combinations(rest, k):
                if rank(submatrix(b, rows, cols), prime) == k:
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
    assert 1 <= k <= rank(b) <= 2 * k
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
    strata = defaultdict(list)
    profiles_seen = Counter()
    for phi in permutations(I):
        u = [[(b[g][j] - f[i][j]) % 3 for j in J] for i, g in zip(red_i, phi)]
        s = rank(u)
        strata[s].append(phi)
        profiles = Counter(zip(*u))
        assert len(profiles) >= s
        ways = 1
        for mult in profiles.values():
            ways *= factorial(mult)
        assert ways <= factorial(k - s + 1)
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
    for s, group in strata.items():
        base = group[0]
        for phi in group:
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
            assert k - cycles == rank(mat) <= 2 * s
        assert len(group) <= min(factorial(k), 2**k * k**(2 * s))
    assert sum(profiles_seen.values()) >= 1  # The planted matching is included.
    return profiles_seen


def check_extremal_example(m, r):
    u = [[int(j < i) for j in range(m)] for i in range(m)]
    g = [[u[i][j] if i < r and j < r else 0 for j in range(m)] for i in range(m)]
    d = [[u[i][j] - g[i][j] for j in range(m)] for i in range(m)]
    residual = [[u[i][j] - u[j][i] - d[i][j] + d[j][i] for j in range(m)]
                for i in range(m)]
    assert rank(residual) == r
    for tail in permutations(range(r, m)):
        p = (*range(r), *tail)
        assert all(u[p[i]][p[j]] == g[i][j] + d[p[i]][p[j]]
                   for i in range(m) for j in range(m))


def check_unsigned_field(prime, rng):
    def with_diagonal(b, diagonal):
        return [[v if i != j else diagonal[i] for j, v in enumerate(row)]
                for i, row in enumerate(b)]

    for _ in range(25):
        n = 4
        matrix = [[rng.randrange(prime) for _ in range(n)] for _ in range(n)]
        I, J = largest_disjoint_minor(matrix, prime)
        mu = min(rank(with_diagonal(matrix, d), prime) for d in product(range(prime), repeat=n))
        assert len(I) <= mu <= 3 * len(I)
        E = [[rng.randrange(prime) for _ in range(n)] for _ in range(n)]
        F = [[rng.randrange(prime) for _ in range(n)] for _ in range(n)]
        planted = rng.sample(range(n), n)
        A = [[(matrix[planted[i]][planted[l]] - E[planted[i]][l] - F[i][planted[l]]) % prime
              for l in range(n)] for i in range(n)]
        ti = [i for i in range(n) if planted[i] in I]
        tj = [i for i in range(n) if planted[i] in J]
        for phi in permutations(I):
            profile = tuple(tuple((matrix[g][j] - F[i][j]) % prime for i, g in zip(ti, phi))
                            for j in J)
            for psi in permutations(J):
                actual = all((matrix[g][h] - A[i][l] - E[g][l] - F[i][h]) % prime == 0
                             for i, g in zip(ti, phi) for l, h in zip(tj, psi))
                agrees = all(profile[J.index(h)] == tuple((A[i][l] + E[g][l]) % prime
                             for i, g in zip(ti, phi)) for l, h in zip(tj, psi))
                assert actual == agrees
    for n in range(2, 9):
        for k in range(n // 2 + 1):
            g = [[int(i < 2 * k and i % 2 == 1 and j == i - 1)
                  for j in range(n)] for i in range(n)]
            I = list(range(1, 2 * k, 2))
            J = list(range(0, 2 * k, 2))
            assert rank(g, prime) == rank(submatrix(g, I, J), prime) == k
            for tail in permutations(range(2 * k, n)):
                perm = (*range(2 * k), *tail)
                assert all(g[i][j] == g[perm[i]][perm[j]] for i in range(n) for j in range(n))


if __name__ == '__main__':
    for coeff in product(range(3), repeat=6):
        b = alternating(4, coeff)
        check_pfaffian_identity(b)
        I, J = largest_disjoint_minor(b)
        assert len(I) <= rank(b) <= 2 * len(I)
    for m in range(2, 9):
        for r in range(0, m + 1, 2):
            check_extremal_example(m, r)
    rng = Random(381947)
    for _ in range(10):
        check_pfaffian_identity(alternating(8, [rng.randrange(3) for _ in range(28)]))
    for prime in (2, 3):
        check_unsigned_field(prime, rng)
    counts = Counter()
    for n in (6, 8, 10):
        b = alternating(n, [int(j == i + n // 2) for i, j in combinations(range(n), 2)])
        for align in (True, False):
            counts.update(audit_block(b, rng, align))
    assert counts['high'] and counts['low']
    print('729 alternating matrices; compatible partial assignments', dict(counts))
