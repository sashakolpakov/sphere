"""Exact checks for relative cycles in the cubic mother. Run with Python 3."""

from fractions import Fraction
from math import gcd, lcm, prod
from random import Random

from verify_relative_involutions import (
    binary_rank,
    check_group,
    components,
    compose,
    cycles,
    inverse,
)


def transpose(a):
    return [list(row) for row in zip(*a)]


def matrix_product(a, b):
    cols = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in cols]
            for row in a]


def matrix_sum(a, b, sign=1):
    return [[x + sign * y for x, y in zip(row, other)]
            for row, other in zip(a, b)]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def permute_rows(p, matrix):
    return [matrix[i] for i in p]


def determinant_inverse(matrix):
    n = len(matrix)
    rows = [list(map(Fraction, row + unit)) for row, unit in zip(matrix, identity(n))]
    det = Fraction(1)
    for i in range(n):
        pivot = next((j for j in range(i, n) if rows[j][i]), None)
        if pivot is None:
            return 0, None
        if pivot != i:
            rows[i], rows[pivot] = rows[pivot], rows[i]
            det = -det
        det *= rows[i][i]
        rows[i] = [x / rows[i][i] for x in rows[i]]
        for j in range(n):
            if j != i and rows[j][i]:
                r = rows[j][i]
                rows[j] = [x - r * y for x, y in zip(rows[j], rows[i])]
    assert det.denominator == 1
    return int(det), [row[n:] for row in rows]


def modular_rank(matrix, p):
    rows = [[int(x) % p for x in row] for row in matrix]
    i = 0
    for k in range(len(rows[0])):
        pivot = next((j for j in range(i, len(rows)) if rows[j][k]), None)
        if pivot is None:
            continue
        rows[i], rows[pivot] = rows[pivot], rows[i]
        scale = pow(rows[i][k], -1, p)
        rows[i] = [x * scale % p for x in rows[i]]
        for j in range(i + 1, len(rows)):
            r = rows[j][k]
            rows[j] = [(x - r * y) % p for x, y in zip(rows[j], rows[i])]
        i += 1
    return i


def indicators(n, parts):
    return [[int(i in part) for part in parts] for i in range(n)]


def native(root, z):
    unit = identity(len(z))
    return matrix_sum(matrix_sum(unit, permute_rows(root, unit)), permute_rows(z, unit), -1)


def check_transport(pi, beta, gamma, q, k, z):
    n = len(q)
    pc = list(cycles(pi))
    orbits = list(components(pi, beta))
    e = len(pc) - len(orbits)
    A = indicators(n, pc)
    B = permute_rows(q, A)
    C = permute_rows(z, A)
    white = permute_rows(pi, B)
    assert white == permute_rows(gamma, B)
    assert permute_rows(beta, B) == B
    H = matrix_sum(B, white, -1)
    roots = {next(j for j, flag in enumerate(B[part[0]]) if flag) for part in orbits}
    assert len(roots) == len(orbits)

    def omit(matrix):
        return [[x for j, x in enumerate(row) if j not in roots] for row in matrix]

    if e:
        B0, H0 = omit(B), omit(H)
        L = matrix_product(transpose(H0), B0)
        assert matrix_sum(L, transpose(L)) == matrix_product(transpose(H0), H0)
        det, inv = determinant_inverse(L)
        assert 1 <= det <= prod(map(len, pc))
        R = matrix_sum(identity(n), matrix_product(matrix_product(H0, inv), transpose(H0)), -1)
        # The exponents of the integer quotients are the denominators of the inverses.
        assert lcm(*(x.denominator for row in R for x in row)) == lcm(
            *(x.denominator for row in inv for x in row)
        )
    else:
        R = identity(n)
    assert matrix_product(transpose(R), R) == identity(n)
    assert matrix_product(R, A) == A
    assert matrix_product(R, C) == C
    assert matrix_product(R, B) == white
    m, m2 = native(q, z), native(k, z)
    b = matrix_product(m, A)
    w = matrix_product(m2, A)
    assert matrix_product(R, b) == w
    assert matrix_product(transpose(w), w) == matrix_product(transpose(b), b)
    return pc, orbits, A, m, m2


def plane(y, z):
    return (len(list(components(y, z))) == 1
            and sum(len(list(cycles(p))) for p in (y, z, compose(inverse(y), z))) == len(y) + 2)


def lift(p, u, m):
    return [m * p[i] + (t + u[i]) % m for i in range(len(p)) for t in range(m)]


def check(q, k, z, *, eight=False):
    n = len(q)
    y = compose(q, q, inverse(z), inverse(q))
    assert compose(k, k) == compose(y, k, z)
    pi = compose(inverse(q), k)
    beta = compose(inverse(q), pi, q)
    gamma = compose(inverse(z), pi, z)
    assert compose(beta, pi) == gamma
    pc, orbits, U, M, M2 = check_transport(pi, beta, gamma, q, k, z)
    det, Minv = determinant_inverse(M)
    det2, M2inv = determinant_inverse(M2)
    if abs(det) != 1 or abs(det2) != 1:
        return False
    V = indicators(n, orbits)
    X = matrix_product(transpose(M), V)
    assert X == matrix_product(transpose(M2), V)
    N = [X[part[0]] for part in pc]
    assert matrix_product(U, N) == X

    def voltage(inv, root, yv, zv):
        target = [[zv[i] + yv[root[z[i]]]] for i in range(n)]
        sol = matrix_product(inv, target)
        assert all(row[0].denominator == 1 for row in sol)
        return [int(row[0]) for row in sol]

    returns = []
    base_plane = plane(y, z)
    for t in range(2 * n):
        zv = [int(i == t) for i in range(n)]
        yv = [int(i + n == t) for i in range(n)]
        f = voltage(Minv, q, yv, zv)
        g = voltage(M2inv, k, yv, zv)
        s = [sum(g[i] - f[i] for i in part) for part in pc]
        returns.append(s)
        if eight and t in (1, 3):
            assert s == {1: [0, 0, 1, -1], 3: [-1, 1, 0, 0]}[t]
            assert f == {1: [0, 1, 1, 0, 0, 1, -1, -1], 3: [1, -1, 0, 0, 0, 0, 0, 1]}[t]
            assert g == {1: [0, 1, 1, 1, -1, 0, -1, 0], 3: [0, 0, 0, 0, 0, 0, 0, 1]}[t]
        for d in (2, 3, 4, 6):
            q1, k1 = lift(q, f, d), lift(k, g, d)
            y1, z1 = lift(y, yv, d), lift(z, zv, d)
            for root in (q1, k1):
                assert compose(root, root) == compose(y1, root, z1)
                if d in (2, 4):
                    assert binary_rank(root, z1) == d * n
                if d == 3:
                    assert modular_rank(native(root, z1), 3) == d * n
                if eight and t in (1, 3):
                    check_group(root, z1)
            if base_plane:
                assert plane(y1, z1)
            rel = compose(inverse(q1), k1)
            lengths = []
            for part, total in zip(pc, s):
                copies = gcd(total, d)
                lengths.extend([len(part) * d // copies] * copies)
                point = d * part[0]
                for _ in part:
                    point = rel[point]
                assert point == d * part[0] + total % d
            assert sorted(map(len, cycles(rel))) == sorted(lengths)
    assert matrix_product(returns, N) == [[0] * len(orbits) for _ in returns]
    for p in (2, 3, 5, 7, 11):
        assert modular_rank(N, p) == len(orbits)
        assert modular_rank(returns, p) == len(pc) - len(orbits)
    return True


def random_trade(rng, n):
    names = list(range(n))
    while True:
        pi, q = rng.sample(names, n), rng.sample(names, n)
        gamma = compose(inverse(q), pi, q, pi)
        if sorted(map(len, cycles(pi))) == sorted(map(len, cycles(gamma))):
            break
    z = [None] * n
    targets = list(cycles(pi))
    rng.shuffle(targets)
    for part in cycles(gamma):
        target = next(row for row in targets if len(row) == len(part))
        targets.remove(target)
        offset = rng.randrange(len(part))
        for i, v in enumerate(part):
            z[v] = target[(i + offset) % len(part)]
    return q, compose(q, pi), z


def main():
    q = [1, 5, 7, 0, 2, 6, 4, 3]
    k = [1, 2, 4, 7, 3, 6, 0, 5]
    z = [2, 1, 0, 3, 5, 4, 6, 7]
    assert check(q, k, z, eight=True)
    assert check(k, q, z)
    assert check(q, q, z)
    assert check([4, 2, 7, 0, 5, 3, 6, 1], [5, 3, 6, 1, 4, 2, 7, 0],
                 [2, 4, 0, 7, 3, 5, 1, 6])
    assert check([5, 8, 9, 6, 3, 2, 0, 1, 7, 4], [6, 9, 8, 5, 1, 0, 2, 3, 7, 4],
                 [8, 5, 6, 9, 3, 0, 2, 1, 7, 4])
    rng = Random(45019)
    good = 0
    for n in range(1, 11):
        for _ in range(12):
            good += check(*random_trade(rng, n))
    print(f"Orthogonal comparison checked on 120 generated trades, including {good} "
          "joint unimodular lifts.")
    print("Both common eight-site examples passed the native word checks in degrees 2, 3, 4, 6.")


if __name__ == "__main__":
    main()
