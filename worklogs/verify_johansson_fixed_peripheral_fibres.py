"""Check the two sphere-producing registrations in the fixed peripheral fibre.

Run with Regina on the path, e.g.
    PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_johansson_fixed_peripheral_fibres.py
"""

from itertools import product

from verify_alternating_johansson_pairs import compose, cycles, inverse
from verify_johansson_cube_fillings import cubical_filling
from verify_johansson_partial_matching_lifts import lifted_tables

BLOCK8 = ((6, 3, 5, 4, 2, 1, 0, 7), (6, 4, 3, 5, 2, 1, 0, 7))
C8 = (0, 7, 6, 2, 3, 4, 5, 1)
E8 = (7, 0, 1, 2, 6, 5, 4, 3)
BLOCK9 = ((7, 6, 5, 3, 4, 2, 0, 8, 1), (7, 6, 5, 3, 4, 2, 8, 1, 0))
C9 = (8, 0, 1, 3, 6, 5, 4, 2, 7)
E9 = (2, 1, 0, 3, 8, 4, 5, 6, 7)


def rotate(table, first):
    n = len(table)
    return tuple((table[(first + i) % n] - first) % n for i in range(n))


def block_sum(tables):
    result = []
    for table in tables:
        base = len(result)
        result.extend(base + j for j in table)
    return tuple(result)


def trace(y):
    u = tuple(range(1, len(y))) + (0,)
    x = compose(u, inverse(y))
    z = compose(inverse(u), compose(y, u))
    c = compose(y, compose(z, inverse(y)))
    e = compose(inverse(z), compose(y, z))
    assert compose(y, compose(u, e)) == compose(u, compose(c, y))
    assert compose(y, compose(c, y)) == compose(c, compose(y, e))
    for registration in (c, e):
        assert (
            len(cycles(registration)) + len(cycles(compose(registration, u)))
            == len(y) + 1
        )
    return x, c, e


def native(y, c, e):
    x, actual_c, actual_e = trace(y)
    assert (actual_c, actual_e) == (c, e)
    filling = cubical_filling(*lifted_tables(x, y))
    assert filling.size() == 24 * len(y)
    assert (
        filling.isValid()
        and filling.isOrientable()
        and filling.isClosed()
        and filling.isSphere()
    )


def relations(y, c, e):
    d = len(y)
    w = tuple((i + 1) % d for i in e)
    labels = {i: chr(ord("A") + k) for k, cycle in enumerate(cycles(w)) for i in cycle}
    return tuple(labels[i] + labels[c[y[i]]] + labels[e[i]] for i in range(d))


def main():
    for y, expected in zip(
        BLOCK8, ("AFE BCA CEB DDC EFF FEF FAE EBD", "AFE BDA CCB DEC EFF FEF FAE EBD")
    ):
        assert relations(y, C8, E8) == tuple(expected.split())
        native(y, C8, E8)
    print(
        "Degree 8: both fixed-pair registrations recognized as spheres; all eight relators verified"
    )
    for y in BLOCK9:
        native(y, C9, E9)
    rotated9 = [rotate(y, 3) for y in BLOCK9]
    for pair in product(rotated9, repeat=2):
        native(
            block_sum(pair),
            block_sum([rotate(C9, 3)] * 2),
            block_sum([rotate(E9, 3)] * 2),
        )
    print(
        "Degrees 9 and 18: both single blocks and all four double blocks recognized as spheres"
    )
    for d in (17, 26, 35):
        copies, remainder = divmod(d, 8)
        rotated8 = [rotate(y, 7) for y in BLOCK8]
        padding = [(0,)] * remainder
        c = block_sum([rotate(C8, 7)] * copies + padding)
        e = block_sum([rotate(E8, 7)] * copies + padding)
        solutions = {
            block_sum(list(row) + padding) for row in product(rotated8, repeat=copies)
        }
        assert len(solutions) == 2**copies and all(
            trace(y)[1:] == (c, e) for y in solutions
        )
    print(
        "Degrees 17, 26 and 35: all independent binary choices have identical C and E"
    )


if __name__ == "__main__":
    main()
