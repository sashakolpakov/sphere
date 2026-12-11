"""Certify sphere growth from a finite Hamiltonian host and chamber replacements.

The default reproduces the original simple-cap certificate. Compare
--ports split and --ports trace to include donors with a doubled cap edge.
All interval and coefficient calculations use exact arithmetic.
"""

import argparse
from fractions import Fraction

from verify_enriched_atom_growth import sqrt_decimal
from verify_handover_constants import arctan_interval, derive_irreducibles

SIMPLE = (0, 0, 0, 8, 96, 2340)
PER_DOUBLE_SIGNATURE = (0, 0, 0, 5, 44, 937)
NON_HAMILTONIAN = (0, 0, 0, 0, 110, 2910, 65094)


def value_and_derivative(coefficients, x):
    value = derivative = 0
    for coefficient in reversed(coefficients):
        derivative = derivative * x + value
        value = value * x + coefficient
    return value, derivative


def host_coefficients(order):
    exact = [0, 1, 3, 21, 147, 1143, 9789, 89757, 864099, 8627367]
    irreducibles = derive_irreducibles(order)
    return exact + [3 * i - 3 for i in irreducibles[len(exact) :]]


def donor_library(rule):
    # Numbers of double signatures available at black and white host chambers.
    black_signatures, white_signatures = {
        "simple": (0, 0),
        "split": (3, 3),
        "trace": (0, 6),
    }[rule]

    def by_cost(signatures):
        return tuple(
            s + signatures * d
            for s, d in zip(SIMPLE, PER_DOUBLE_SIGNATURE, strict=True)
        )

    # In the trace rule there are three unordered pairs of commuting signatures at white chambers.
    commuting_pairs = 3 if rule == "trace" else 0
    return by_cost(black_signatures), by_cost(white_signatures), commuting_pairs


def census_remainder(host, black, white):
    # Through size six only one graft fits. A j-pair host has j-1 available
    # black chambers and j white chambers because its black root is untouched.
    remaining = list(NON_HAMILTONIAN)
    for n in range(4, 7):
        for j in range(1, n - 2):
            cost = n - j
            remaining[n] -= host[j] * ((j - 1) * black[cost] + j * white[cost])
        assert remaining[n] >= 0
    return remaining


def evaluate(v, host, library, remainder, recursive):
    black, white, pairs = library
    b, db = value_and_derivative(black, v)
    w, dw = value_and_derivative(white, v)
    if recursive:
        d, dd = value_and_derivative(PER_DOUBLE_SIGNATURE, v)
        # v=t D_black D_white. Scale is 1/D_black for the untouched root.
        scale, dscale = 1 - b, -db
        white_scale, dwhite_scale = 1 - w + pairs * d**2, -dw + 2 * pairs * d * dd
        t = v * scale * white_scale
        dt = scale * white_scale + v * (dscale * white_scale + scale * dwhite_scale)
        assert scale > 0 and white_scale > 0 and dt > 0
        j, dj = value_and_derivative(host, v)
    else:
        # Here v denotes t, and each original slot accepts at most one graft.
        t, dt = v, 1
        scale, dscale = 1 / (1 + b), -db / (1 + b) ** 2
        j, dj = value_and_derivative(host, t * (1 + b) * (1 + w))
        dj *= (1 + b) * (1 + w) + t * (db * (1 + w) + (1 + b) * dw)
    extra, dextra = value_and_derivative(remainder, t)
    stock = scale * j + extra
    derivative = (dscale * j + scale * dj) / dt + dextra
    return 4 * t * derivative - (1 + stock), t, stock


def rate(host, library, remainder, recursive):
    def at(v):
        return evaluate(v, host, library, remainder, recursive)

    left, right = Fraction(1, 20), Fraction(3, 40)
    assert at(left)[0] < 0 < at(right)[0]
    # For a stock with nonnegative coefficients the slope numerator in t is
    # -1 + sum (4j-1) L_j t^j. Its strict increase certifies global minimality.
    for _ in range(60):
        mid = (left + right) / 2
        if at(mid)[0] < 0:
            left = mid
        else:
            right = mid
    negative, t_left, b_left = at(left)
    positive, t_right, b_right = at(right)
    assert negative < 0 < positive and 0 < t_left < t_right and 0 < b_left < b_right
    return (1 + b_left) ** 4 / t_right, (1 + b_left) ** 4 / t_left


def inverse_budget(library):
    black, white, pairs = library
    pi = 16 * arctan_interval(5, 24) - 4 * arctan_interval(239, 9)
    host_radius = (16 / pi - 4) ** 2 / 16
    lo, hi = Fraction(746598, 10**7), Fraction(746599, 10**7)
    assert lo < host_radius.low <= host_radius.high < hi
    endpoint = Fraction(3, 40)
    b, db = value_and_derivative(black, endpoint)
    w, dw = value_and_derivative(white, endpoint)
    d, _ = value_and_derivative(PER_DOUBLE_SIGNATURE, endpoint)
    # Throughout [0, endpoint] both scales are at most one (pairs*d² <= w)
    # and at least 1-max(b,w). This bounds t' from below on the entire interval.
    assert pairs == 0 or (white == donor_library("trace")[1] and d <= 2)
    assert max(b, w) < 1 and (1 - max(b, w)) ** 2 > endpoint * (db + dw)
    b_lo, _ = value_and_derivative(black, lo)
    w_lo, _ = value_and_derivative(white, lo)
    d_hi, _ = value_and_derivative(PER_DOUBLE_SIGNATURE, hi)
    upper_t = hi * (1 - b_lo) * (1 - w_lo + pairs * d_hi**2)
    return int(upper_t**-3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--order", type=int, default=120)
    parser.add_argument(
        "--ports", choices=("simple", "split", "trace"), default="simple"
    )
    parser.add_argument(
        "--enrich-census",
        action="store_true",
        help="use the reduced census remainder as hosts too",
    )
    args = parser.parse_args()
    if args.order < 9:
        parser.error("host truncation order must be at least nine")
    host = host_coefficients(args.order)
    library = donor_library(args.ports)
    remainder = census_remainder(host, *library[:2])
    print(
        f"{args.ports} ports, disjoint census add-back at sizes 4, 5, 6: {remainder[4:]}"
    )
    if args.enrich_census:
        # A reducible atom of size <=6 contracts to a Hamiltonian host of size <=3.
        # Those outputs have already been removed from the residual counts.
        for size, count in enumerate(remainder):
            host[size] += count
        remainder = ()
        print("Every remaining census atom is used as a host.")
    print(
        f"Infinite host and recursive donors certify the {inverse_budget(library):,} inverse budget."
    )
    for label, recursive in (("one layer", False), ("recursive", True)):
        lower, upper = rate(host, library, remainder, recursive)
        print(
            f"{label}, host order {args.order}, rate per tetrahedron in "
            f"[{sqrt_decimal(lower, 14, False)}, {sqrt_decimal(upper, 14, True)}]"
        )


if __name__ == "__main__":
    main()
