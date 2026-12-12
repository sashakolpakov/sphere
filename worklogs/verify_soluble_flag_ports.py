"""Exact finite checks of the flag-coordinate and Bruhat identities in the port proof."""

from itertools import permutations, product
from random import Random


def check_group(p):
    points = tuple(product(range(p), repeat=3))
    unit = (0, 0, 0)

    def multiply(x, y):
        a, b, c = x
        d, e, f = y
        return (a + d) % p, (b + e) % p, (c + f + a * e) % p

    def collect(basis, exponents, order):
        value = unit
        for i in order:
            for _ in range(exponents[i]):
                value = multiply(value, basis[i])
        return value

    whole = set(points)
    centre = {x for x in points if x[:2] == (0, 0)}
    flags = [
        [whole, {x for x in points if (x[0] - slope * x[1]) % p == 0}, centre, {unit}]
        for slope in range(p)
    ]
    flags.append([whole, {x for x in points if x[1] == 0}, centre, {unit}])

    def pivot_basis(left, right):
        pairs = []
        for i in range(3):
            candidates = left[i] - left[i + 1]
            j = max(j for j in range(3) if candidates & right[j])
            rep = min(candidates & right[j])
            assert rep not in right[j + 1]
            pairs.append((j, rep))
        assert sorted(j for j, _ in pairs) == [0, 1, 2]
        return [rep for _, rep in pairs]

    def check_collection(flag, alternative):
        basis = [min(flag[i] - flag[i + 1]) for i in range(3)]
        coordinates = {collect(basis, x, range(3)): x for x in points}
        assert len(coordinates) == len(points)
        for order in permutations(range(3)):
            output = {x: coordinates[collect(alternative, x, order)] for x in points}
            assert len(set(output.values())) == len(points)
            for depth in range(3):
                for prefix in product(range(p), repeat=depth):
                    digit = [
                        output[prefix + (v,) + (0,) * (2 - depth)][depth]
                        for v in range(p)
                    ]
                    step = (digit[1] - digit[0]) % p
                    assert step and all(digit[v] == (digit[0] + v * step) % p for v in range(p))
                    assert all(output[x][depth] == digit[x[depth]] for x in points if x[:depth] == prefix)

    for left, right in product(flags, repeat=2):
        paired = pivot_basis(left, right)
        check_collection(left, paired)
        check_collection(right, sorted(paired, key=lambda x: sum(x in layer for layer in right)))

    # Each one-generator subgroup tests the complementary-digit coset transversal.
    for z in points:
        subgroup = {unit}
        v = z
        while v not in subgroup:
            subgroup.add(v)
            v = multiply(v, z)
        for flag in flags:
            basis = []
            active, other = [], []
            for i in range(3):
                layer = flag[i] - flag[i + 1]
                candidates = layer & subgroup
                (active if candidates else other).append(i)
                basis.append(min(candidates or layer))
            for order in (other + active, active + other):
                assert {collect(basis, x, order) for x in points} == whole
            assert {collect(basis, x, active) for x in points} == subgroup


def check_elimination(matrix, p):
    rows, cols = list(range(len(matrix))), list(range(len(matrix)))
    matrix = [row[:] for row in matrix]
    while rows:
        i = rows.pop(0)
        available = [j for j in cols if matrix[i][j]]
        if not available:
            return False
        j = max(available)
        scale = pow(matrix[i][j], -1, p)
        matrix[i] = [(a * scale) % p for a in matrix[i]]
        for k in cols:
            if k < j:
                c = matrix[i][k]
                for row in matrix:
                    row[k] = (row[k] - c * row[j]) % p
        for ell in rows:
            c = matrix[ell][j]
            matrix[ell] = [(a - c * b) % p for a, b in zip(matrix[ell], matrix[i])]
        cols.remove(j)
    assert all(sum(row) == 1 for row in matrix)
    assert all(sum(col) == 1 for col in zip(*matrix))
    return True


if __name__ == "__main__":
    rng = Random(58)
    for prime in (2, 3, 5):
        check_group(prime)
        for n in range(1, 7):
            assert check_elimination([[int(i == j) for j in range(n)] for i in range(n)], prime)
            for _ in range(24):
                matrix = [[rng.randrange(prime) for _ in range(n)] for _ in range(n)]
                check_elimination(matrix, prime)
    print("Checked all flag pairs of UT(3,p), all cyclic subgroup adaptations and triangular collection orders for p=2,3,5, and 450 Bruhat matrices.")
