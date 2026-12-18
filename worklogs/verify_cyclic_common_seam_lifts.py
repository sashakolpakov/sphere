"""Verify the common-seam quotient and the Fuss–Catalan fibre count."""

from itertools import permutations, product
from math import comb, prod

from verify_permutation_cycle_splits import native_table, planar
from verify_tree_shore_positive_cycles import compose, cycles


def lift(forward, last, backward, closing):
    degree = len(last)
    rows = [tuple(range(degree)) for _ in backward] + [last] if forward else [closing] + list(backward)
    step = 1 if forward else -1
    return tuple(((j + step) % len(rows)) * degree + value
                 for j, row in enumerate(rows) for value in row)


def chart(alpha, beta, ds, z):
    return (lift(True, alpha, ds, z), lift(True, beta, ds, z),
            lift(False, alpha, ds, z))


def check_fibre():
    alpha = (1, 0, 2)
    beta = (0, 2, 1)
    z = (1, 2, 0)
    assert native_table(alpha, beta, z).isSphere()
    degree = len(z)
    r = 3
    count = 0
    for ds in product(permutations(range(degree)), repeat=r - 1):
        return_row = z
        for row in reversed(ds):
            return_row = compose(row, return_row)
        length = sum(degree - len(cycles(row)) for row in (*ds, return_row))
        passing = native_table(*chart(alpha, beta, ds, z)).isSphere()
        assert passing == (length == degree - len(cycles(z)))
        count += passing
    assert count == prod(comb(r * len(c), len(c)) // ((r-1)*len(c)+1)
                         for c in cycles(z))
    print(f"{count} three-packet sphere lifts above the fixed 3-cycle")


def check_free_factor():
    alpha = (1, 0, 2)
    beta = (0, 2, 1)
    z = (0, 1, 2)
    ds = ((2, 1, 0), z, z)
    a, b, w = chart(alpha, beta, ds, z)
    assert planar(a, w) and planar(b, w)
    assert native_table(alpha, beta, z).isSphere()
    group = native_table(a, b, w).group()
    assert group.countRelations() == 0 and group.countGenerators() == 1
    print("Four-packet chart with passing side maps and residual free group of rank 1")


if __name__ == "__main__":
    check_fibre()
    check_free_factor()
