"""Check the fixed-parent lift criterion and the series by branch defect."""

from collections import Counter
from itertools import permutations, product
from math import comb
from random import Random

from verify_four_phase_quartet_transfer import positive_table, prefix, quartet
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def residue_rows(n, degree):
    for parts in product(permutations(range(degree)), repeat=n):
        yield tuple(n * parts[i % n][i // n] + i % n for i in range(n * degree))


def checked_defect(rows, n, degree, local_rebase=False):
    size = n * degree
    full = tuple((i + 1) % size for i in range(size))
    identity = tuple(range(size))
    r, t, _ = quartet(identity, identity, identity, identity)
    q = tuple(4 * row[i] + role for i in range(size) for role, row in enumerate(rows))
    a, b, c, e = rows
    end = compose(e, a)
    first = compose(inverse(a), inverse(b))
    second = compose(inverse(a), c)
    predicted = (prefix(end, inverse(full)) and prefix(a, end)
                 and prefix(first, second) and prefix(second, inverse(end)))
    direct = positive_table(r, t, q)
    assert direct.isSphere() == predicted
    if local_rebase:
        left = list(range(4 * size))
        right = left.copy()
        for i in range(size):
            if i % n == 0:
                k = 4 * i
                left[k], left[k+1] = k+1, k
                right[k+2], right[k+3] = k+3, k+2
        changed = positive_table(r, t, compose(left, compose(q, right)))
        assert changed.homology() == direct.homology() and changed.isSphere() == predicted
    if predicted:
        branching = degree - len(cycles(compose(full, end)))
        assert branching == degree - 1 - (size - len(cycles(end)))
        return branching
    return None


def series(n, degree):
    """Marked Lagrange coefficient [t^(d−1)] W' W^d φ^((n−1)d) / d."""
    def weight(k):
        return comb(2*k, k) * comb(3*k, k) // ((k+1) * (2*k+1))

    def multiply(poly, factor):
        out = Counter()
        for (i, j), left in poly.items():
            for k, extra, right in factor:
                if i + k < degree:
                    out[i+k, j+extra] += left * right
        return out

    moments = [(k, max(0, k-1), weight(k)) for k in range(degree)]
    phi = [(k, k, weight(k+1)) for k in range(degree)]
    coefficients = {(k, k): (k+1)*weight(k+1) for k in range(degree)}
    for _ in range(degree):
        coefficients = multiply(coefficients, moments)
    for _ in range((n-1)*degree):
        coefficients = multiply(coefficients, phi)
    return {degree-1-j: amount // degree for (k, j), amount in coefficients.items()
            if k == degree-1 and amount}


def verify():
    rng = Random(1928)
    checked = 0
    for n, degree in ((1, 2), (1, 3), (2, 2), (3, 2), (2, 3), (3, 3)):
        choices = list(residue_rows(n, degree))
        exhaustive = (n, degree) in ((1, 2), (1, 3), (2, 2), (3, 2))
        trials = product(choices, repeat=4) if exhaustive else (
            tuple(rng.choice(choices) for _ in range(4)) for _ in range(100))
        actual = Counter()
        for rows in trials:
            defect = checked_defect(rows, n, degree, checked % 11 == 0)
            if defect is not None:
                actual[defect] += 1
            checked += 1
        if exhaustive:
            assert actual == series(n, degree)
            print(f"{n} base quartets, degree {degree}: {dict(sorted(actual.items()))}")
    print(f"Checked {checked} native fixed-parent lifts.")


if __name__ == "__main__":
    verify()
