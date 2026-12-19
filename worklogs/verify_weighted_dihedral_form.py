"""Test the four-term compression, joint Gram weights and uncompressed native rows."""

from math import gcd
from random import Random

from verify_original_index_mixed_direction import determinant
from verify_unrestricted_dihedral_returns import (
    alternating,
    cycles,
    mul,
    orbit_labels,
    permutation,
    seamed,
)


def compress(p, l, f, native=False):
    n = len(f)
    rotation = mul(l, p)
    fourth = mul(rotation, rotation)
    fourth = mul(fourth, fourth)
    second = mul(f, fourth)
    c = mul(p, mul(rotation, mul(rotation, rotation)))
    assert second == mul(f, mul(l, c))

    def values(u):
        def h(i):
            return u[p[i]] - u[i] + u[p[rotation[i]]] - u[rotation[i]]

        k = []
        for i in range(n):
            j = i
            total = 0
            for _ in range(4):
                total += u[j] - u[p[j]]
                j = rotation[j]
            assert total == h(c[i]) - h(i)
            k.append(total)
        return k

    def form(left, right):
        return [[sum(x * y for x, y in zip(v, values(u))) for u in right] for v in left]

    group, count = orbit_labels(f, second)
    basis = [[int(g == i) for g in group] for i in range(1, count)]
    gram = [[0] * (count - 1) for _ in basis]
    for row in cycles(rotation):
        if p[row[0]] in row or min(row) > min(p[i] for i in row):
            continue
        size = len(row)
        d = gcd(4, size)
        signed = [sum(u[i] - u[p[i]] for i in row[:d]) for u in basis]
        weight = 4 * (size // d) // d
        assert (weight == 1) == (size == 4)
        for i, a in enumerate(signed):
            for j, b in enumerate(signed):
                gram[i][j] += weight * a * b
    assert form(basis, basis) == gram
    if native:
        root = f[0]

        def columns(order):
            return [
                [int(i in row) for i in range(n)]
                for row in cycles(order)
                if root not in row
            ]

        small = form(columns(second), columns(f))
        k, z = seamed(p, l, f, 0)
        full = [[0] * len(k) for _ in k]
        for i, row in enumerate(full):
            row[i] += 1
            row[k[i]] += 1
            row[z[i]] -= 1
        assert abs(determinant(full)) == abs(determinant(small))
        if abs(determinant(full)) == 1:
            assert determinant(gram) > 0


def main():
    rng = Random(949)
    for size in range(1, 24):

        def random_matching(n):
            labels = rng.sample(range(n), n)
            return permutation(
                n, [labels[i : i + 2] for i in range(0, rng.randrange(n), 2)]
            )

        for _ in range(4):
            p, l = random_matching(size), random_matching(size)
            compress(p, l, tuple(range(size)))
            compress(p, l, tuple(rng.sample(range(size), size)))
    for n in (2, 4, 6, 8, 10, 12):
        p, l = alternating(n)
        compress(p, l, permutation(n, [list(range(n))]), True)
    p, l = alternating(6)
    compress(p, l, permutation(6, [[0, 2], [1, 3, 4, 5]]), True)
    for n in (2, 4, 8):
        p, l = alternating(n)
        compress(p, l, permutation(n, [[0], list(range(1, n))]), True)
    print("Verified weighted Gram identities and determinants on mixed orbits.")


if __name__ == "__main__":
    main()
