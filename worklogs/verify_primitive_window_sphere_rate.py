"""Certify a sphere growth rate by recovering primitive mass at individual sizes."""

from argparse import ArgumentParser
from fractions import Fraction
from math import comb

from verify_infinite_primitive_sphere_rate import check_rate, evaluate
from verify_prefix_pruning_sphere_rate import enriched_library


FIRST_UNKNOWN = 8
CUTOFF = 17
ENDPOINT = Fraction(11, 100)
# Inverse automorphism weights of the qualifying portal sets.
UNARY = {4: Fraction(1, 2), 5: 2, 6: 18, 7: 98, 8: Fraction(1593, 2),
         9: Fraction(11297, 2), 10: Fraction(94677, 2)}
BINARY = {5: Fraction(1, 8), 6: Fraction(3, 4), 7: Fraction(27, 8), 8: Fraction(115, 4),
          9: Fraction(1255, 8), 10: Fraction(5391, 4), 11: Fraction(74585, 8), 12: 80389,
          13: Fraction(5086523, 8)}
TERNARY = {11: Fraction(43, 4), 12: 201, 13: Fraction(5141, 2), 14: Fraction(108081, 4)}
COLLAR = {(4, 2): Fraction(1, 4)}


def verify_catalogues():
    from verify_binary_sphere_template_catalogue import catalogue
    from verify_ternary_sphere_template_catalogue import catalogue as ternary_catalogue
    for arity, expected in ((1, UNARY), (2, BINARY)):
        measured, _, _ = catalogue(max(expected), arity=arity)
        assert measured == expected, (arity, measured)
    assert ternary_catalogue(max(TERNARY)) == TERNARY



def reassemble(primitive, weights, *, cutoff=CUTOFF):
    """Expand B=H+24(x Φ_x−B Φ_B/2), S=1+12 Φ_B and A=(BS)(T), T=z S(T)²."""
    b = [0] * (cutoff + 1)
    largest_arity = max(r for _, r in weights)
    powers = {0: [1] + [0] * cutoff, 1: b}
    for arity in range(2, largest_arity + 1):
        powers[arity] = b.copy()
    shift = b.copy()
    for n in range(1, cutoff + 1):
        b[n] = primitive.get(n, 0) + sum(
            12 * (2 * k - r) * f * powers[r][n - k]
            for (k, r), f in weights.items() if k <= n)
        for r in range(2, largest_arity + 1):
            powers[r][n] = sum(b[i] * powers[r - 1][n - i] for i in range(1, n))
        shift[n] = sum(12 * r * f * powers[r - 1][n - k]
                       for (k, r), f in weights.items() if k <= n)

    product = [b[n] + sum(b[i] * shift[n-i] for i in range(1, n))
               for n in range(cutoff + 1)]
    counts = [Fraction()] * (cutoff + 1)
    power = [1] + [0] * cutoff
    for j in range(cutoff // (min(k + r - 1 for k, r in weights)) + 1):
        # Lagrange inversion gives [z^n] A = [x^(n-1)](BS)' S^(2n) / n.
        for n in range(1, cutoff + 1):
            derivative = sum(i * product[i] * power[n-i] for i in range(1, n+1))
            counts[n] += Fraction(derivative * comb(2*n, j), n)
        power = [sum(power[i] * shift[n-i] for i in range(n)) for n in range(cutoff + 1)]
    return counts


def calibrated_stock(weights, floors, *, assembly=reassemble, cutoff=CUTOFF,
                     endpoint=ENDPOINT, nonnegative=False):
    """Minorize primitive mass on the interval using a triangular inventory matrix."""
    assert cutoff < 2 * FIRST_UNKNOWN + min(k for k, r in weights if r >= 2)
    primitive = {}
    for n in range(1, FIRST_UNKNOWN):
        primitive[n] = floors[n] - assembly(primitive, weights, cutoff=cutoff)[n]
        assert primitive[n] >= 0

    baseline = assembly(primitive, weights, cutoff=cutoff)
    calibrated = primitive.copy()
    columns = {}
    for i in range(FIRST_UNKNOWN, cutoff + 1):
        augmented = assembly(primitive | {i: 1}, weights, cutoff=cutoff)
        column = [u-v for u, v in zip(augmented, baseline)]
        assert not any(column[:i]) and column[i] == 1 and min(column) >= 0
        assert sum(column[n] * endpoint**(n-i) for n in range(i+1, cutoff+1)) < 1
        # Forward substitution in C. These are not individual primitive counts.
        observed = max(0, floors[i] - baseline[i])
        residual = observed - sum(col[i] * calibrated[j] for j, col in columns.items())
        calibrated[i] = max(0, residual) if nonnegative else residual
        columns[i] = column
    return calibrated


def run_certificate(weights, one_vertex, unrestricted):
    floors, profiles, coarse = enriched_library(CUTOFF)
    calibrated = calibrated_stock(weights, floors)

    def h_lower(t):
        return evaluate(calibrated, min(t, ENDPOINT))

    check_rate(h_lower, profiles, coarse, one_vertex, unrestricted, join_weights=weights)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--catalogues', action='store_true', help='also regenerate all Regina weights')
    parser.add_argument('--earlier', action='store_true', help='also check the collar and wheel separately')
    args = parser.parse_args()
    if args.catalogues:
        verify_catalogues()
    if args.earlier:
        run_certificate(COLLAR, Fraction('10.4829'), Fraction('10.6892'))
        run_certificate(COLLAR | {(5, 2): BINARY[5]}, Fraction('10.5218'), Fraction('10.7270'))
    weights = COLLAR.copy()
    for arity, library in ((1, UNARY), (2, BINARY), (3, TERNARY)):
        weights.update({(size, arity): mass for size, mass in library.items()})
    run_certificate(weights, Fraction('10.6067'), Fraction('10.8096'))
