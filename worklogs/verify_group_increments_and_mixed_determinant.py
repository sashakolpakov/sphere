"""Check mixed divided differences and noncommutative transports."""

from fractions import Fraction
from itertools import permutations
from random import Random

from verify_three_block_twisted_square import inverse, product, word_group


def rank(rows):
    basis = {}
    for data in rows:
        row = [Fraction(x) for x in data]
        for i in range(len(row)):
            if row[i] == 0:
                continue
            if i not in basis:
                basis[i] = [x / row[i] for x in row]
                break
            row = [a - row[i] * b for a, b in zip(row, basis[i])]
    return len(basis)


def check(D, Q, Y, Z, labels):
    n = len(D)
    assert all(product(d, d) == product(Y, product(d, Z)) for d in (D, Q))
    f = [j * j + j + 3 for j in range(n)]

    def slope(p, a, b):
        if a == b:
            return Fraction(1)
        return Fraction(f[p[a]] - f[p[b]], f[a] - f[b])

    x = [f[D[i]] - f[Q[i]] for i in range(n)]
    rows = []
    for i, j in enumerate(Z):
        row = [Fraction(0)] * n
        row[D[i]] += 1
        row[i] += slope(Q, D[i], Q[i])
        row[j] -= slope(Y, D[j], Q[j])
        assert sum(t * u for t, u in zip(x, row)) == 0
        rows.append(row)
    if D == Q:
        assert n - rank(rows) == word_group(n, D, Z).abelianisation().rank()
    else:
        assert rank(rows) < n
    A = [product(labels[Q[i]], inverse(g)) for i, g in enumerate(labels)]
    B = [product(labels[Y[i]], inverse(g)) for i, g in enumerate(labels)]
    sol = [product(inverse(labels[Q[i]]), labels[D[i]]) for i in range(n)]

    for i, j in enumerate(Z):
        same = product(inverse(A[D[i]]), B[D[j]]) == product(inverse(A[Q[i]]), B[Q[j]])
        assert same == (product(sol[i], sol[D[i]]) == sol[j])
        if A[D[i]] == A[Q[i]] and B[D[j]] == B[Q[j]]:
            assert same


def main():
    rng = Random(625)
    for n in range(2, 7):
        Z = tuple(range(1, n)) + (0,)
        pool = {}
        for D in permutations(range(n)):
            Y = product(product(D, D), inverse(product(D, Z)))
            pool.setdefault(Y, []).append(D)
        for Y, roots in pool.items():
            if len(roots) < 2:
                continue
            labels = [tuple(rng.sample(range(5), 5)) for _ in range(n)]
            for D in roots:
                for Q in roots:
                    check(D, Q, Y, Z, labels)
    Y = (1, 5, 4, 3, 2, 0)
    Z = (0, 2, 3, 4, 5, 1)
    D = (2, 0, 4, 1, 5, 3)
    Q = (4, 3, 5, 0, 2, 1)
    for _ in range(16):
        labels = [tuple(rng.sample(range(3), 3)) for _ in D]
        for d in (D, Q):
            for q in (D, Q):
                check(d, q, Y, Z, labels)
    print("Checked rational mixed kernels and the S3 and S5 increment identities.")


if __name__ == "__main__":
    main()
