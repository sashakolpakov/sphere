"""Exact response tests on order-three coset permutations."""

from fractions import Fraction
from random import Random

from verify_fifth_order_orbits import det
from verify_positive_three_letter_return import cycles, inv, mul, orbits, perm


def solve(matrix, rhs):
    n = len(matrix)
    rows = [list(map(Fraction, a + b)) for a, b in zip(matrix, rhs, strict=True)]
    for i in range(n):
        j = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        v = rows[i][i]
        rows[i] = [x / v for x in rows[i]]
        for j in range(n):
            if i != j and (v := rows[j][i]):
                rows[j] = [x - v * y for x, y in zip(rows[j], rows[i], strict=True)]
    return [r[n:] for r in rows]


def zero(n, m):
    return [[0] * m for _ in range(n)]


def dot(a, b):
    return [
        [sum(x * y for x, y in zip(u, v, strict=True)) for v in zip(*b, strict=True)]
        for u in a
    ]


def response(matrix, rhs, output):
    prod = dot(output, solve(matrix, rhs))
    for i, row in enumerate(prod):
        row[i] += 2
    return prod


# Multiplication by 1, w and w^2 in the Z-basis (1,w).
powers = (((1, 0), (0, 1)), ((0, -1), (1, -1)), ((-1, 1), (-1, 0)))


def add(m, i, j, p, sign=1):
    for r, row in enumerate(powers[p % 3]):
        for s, x in enumerate(row):
            m[2 * i + r][2 * j + s] += sign * x


def word(A, H, i):
    P, Q = mul(A, H), mul(H, A, H)
    r = H[H[i]]
    assert (P[r], P[inv(P)[r]], P[inv(Q)[r]]) == (A[i], r, H[i])
    return A[i], r, H[i]


def matrices(A, H):
    n = len(A)
    M, N = zero(n, n), zero(2 * n, 2 * n)
    for i in range(n):
        for power, j in enumerate(word(A, H, i)):
            M[i][j] -= 1
            add(N, i, j, power, -1)
    assert not any(map(sum, N)) and not any(map(sum, zip(*N, strict=True)))
    return M, N


def minor(N):
    return [r[:-2] for r in N[:-2]]


def canonical(row, loc):
    return min(
        (row[i:] + row[:i] for i in range(len(row))), key=lambda u: [loc[x] for x in u]
    )


def restrict(A, H, kept):
    sites = sorted(kept)
    pos = {x: i for i, x in enumerate(sites)}

    def successor(i):
        j = A[i]
        while j not in pos:
            j = A[j]
        return pos[j]

    return tuple(successor(i) for i in sites), tuple(pos[H[i]] for i in sites)


def plane(A, H):
    C = mul(H, A, inv(H))
    return (
        2 * cycles(A) + cycles(mul(A, C)) == len(A) + 2 and len(list(orbits(A, C))) == 1
    )


def check(A, H):
    M, N = matrices(A, H)
    n = len(A)
    a = cycles(A)
    loc = {j: i for i, b in enumerate(orbits(A)) for j in b}
    blocks = sorted((canonical(b, loc) for b in orbits(H)), key=len, reverse=True)
    h = len(blocks)
    k = sum(len(b) == 3 for b in blocks)
    B = [[sum(loc[i] == j for i in b) for j in range(a)] for b in blocks]
    E, F = zero(n, h), zero(h, n)
    for j, b in enumerate(blocks):
        for i in b:
            E[i][j] = 1
            F[j][i] = 3 // len(b)
    assert dot(E, F) == [
        [int(i == j) - int(A[i] == j) - M[i][j] for j in range(n)] for i in range(n)
    ]
    table = abs(det(M))
    if not table:
        return
    R = response(M, E, F)
    for i, ri in enumerate(zip(*R, strict=True)):
        for j, rj in enumerate(zip(*R, strict=True)):
            assert sum(
                x * y * len(b) for x, y, b in zip(ri, rj, blocks, strict=True)
            ) == len(blocks[i]) * int(i == j)
    if any(x not in (0, 1) for r in R for x in r):
        assert table != 3
        return
    sigma = tuple(r.index(1) for r in R)
    parts = list(orbits(sigma))
    assert len(parts) == a
    groups = [p[0] for p in parts]
    assert all(B[i] == B[sigma[i]] for i in range(h))
    assert table == 3 ** sum(i >= k for i in groups) * det([B[i] for i in groups]) ** 2
    if table != 3:
        return
    assert 1 <= h - k <= 2 and len([i for i in groups if i >= k]) == 1
    if det(minor(N)) != 1:
        return
    J, K = zero(2 * n, 2 * k), zero(2 * k, 2 * n)
    for i, b in enumerate(blocks[:k]):
        for p, j in enumerate(b):
            add(J, j, i, p)
            add(K, i, j, -p)
    if k:
        T = response(minor(N), J[:-2], [r[:-2] for r in K])
        assert T == [
            [R[i // 2][j // 2] * int(i % 2 == j % 2) for j in range(2 * k)]
            for i in range(2 * k)
        ]
    pin = loc[blocks[-1][0]]
    small = zero(2 * (a - 1), 2 * (a - 1))
    for u, i in enumerate(groups[:-1]):
        for p, j in enumerate(blocks[i]):
            v = loc[j]
            if v != pin:
                add(small, u, v - (v > pin), -p)
    assert det(small) == 1
    if plane(A, H):
        assert max(map(len, parts)) <= 2
        kept = {j for i in groups for j in blocks[i]}
        A0, H0 = restrict(A, H, kept)
        C = mul(H, A, inv(H))
        C0, _ = restrict(C, H, kept)
        assert C0 == mul(H0, A0, inv(H0))
        assert len(A0) == 3 * a - 2 and plane(A0, H0)
        M0, N0 = matrices(A0, H0)
        assert abs(det(M0)) == 3 and det(minor(N0)) == 1
        for i in kept:
            y, z = i, H[i]
            for _ in range(n):
                assert H[y] == z
                y, z = A[y], C[z]
        return True


def main():
    examples = [
        (1, (0,)),
        (2, (1, 0)),
        (1, (2, 4, 5, 0, 1, 6, 3)),
        (2, (7, 3, 4, 1, 6, 0, 5, 2)),
        (1, (5, 12, 4, 1, 11, 0, 10, 8, 9, 3, 6, 7, 2)),
    ]
    for f, A in examples:
        H = perm(len(A), *((i, i + 1, i + 2) for i in range(0, len(A) - f, 3)))
        assert check(A, H)
    rng = Random(718)
    for k in range(1, 5):
        for f in range(4):
            n = 3 * k + f
            H = perm(n, *((3 * i, 3 * i + 1, 3 * i + 2) for i in range(k)))
            for _ in range(9):
                check(tuple(rng.sample(range(n), n)), H)
    print(
        "Integer and Eisenstein responses, reduced matrices and conjugator recovery verified."
    )


if __name__ == "__main__":
    main()
