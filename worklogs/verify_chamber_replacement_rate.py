"""Certify the rate per tetrahedron for a finite host with recursive chamber substitutions.

Run with Python 3.11 or later. Both substitution depths use the same exact
host coefficients through nine and the lower bound 3 I_j - 3 thereafter.
The census-only calculation with the infinite host is independently available
from verify_enriched_atom_growth.py 65094.
"""

import argparse
from fractions import Fraction

from verify_enriched_atom_growth import sqrt_decimal
from verify_handover_constants import arctan_interval, derive_irreducibles

DONOR_COUNTS_BY_COST = (0, 0, 0, 8, 96, 2340)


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


def evaluate(v, host, recursive):
    q, dq = value_and_derivative(DONOR_COUNTS_BY_COST, v)
    if recursive:
        # D = 1/(1-q(v)), t = v/D². The stock is J(v)/D.
        scale, dscale = 1 - q, -dq
        t = v * scale**2
        dt = scale * (scale - 2 * v * dq)
        # q and v q' are increasing, so this verifies the whole initial branch.
        assert scale > 0 and dt > 0
        j, dj = value_and_derivative(host, v)
    else:
        # At one substitution layer v denotes the physical variable t.
        # Each size-j host admits 2j-1 independent one-level decorations.
        t, dt = v, 1
        d = 1 + q
        scale, dscale = 1 / d, -dq / d**2
        j, dj = value_and_derivative(host, t * d**2)
        dj *= d**2 + 2 * t * d * dq
    extra, dextra = value_and_derivative((0, 0, 0, 0, 102, 2742, 61050), t)
    b = scale * j + extra
    db_dt = (dscale * j + scale * dj) / dt + dextra
    return 4 * t * db_dt - (1 + b), t, b


def rate(host, recursive):
    left, right = Fraction(1, 20), Fraction(3, 40)
    assert evaluate(left, host, recursive)[0] < 0 < evaluate(right, host, recursive)[0]
    # For B with nonnegative coefficients the slope numerator in t is
    # -1 + sum (4j-1) b_j t^j. Its strict increase certifies global minimality.
    for _ in range(60):
        mid = (left + right) / 2
        if evaluate(mid, host, recursive)[0] < 0:
            left = mid
        else:
            right = mid
    negative, t_left, b_left = evaluate(left, host, recursive)
    positive, t_right, b_right = evaluate(right, host, recursive)
    assert negative < 0 < positive and 0 < t_left < t_right and 0 < b_left < b_right
    # The true minimizing numerator is bounded below at the left endpoint and
    # its denominator above at the right. Testing the left endpoint bounds the
    # minimum from above. Both bounds below are on the square of the rate.
    return (1 + b_left) ** 4 / t_right, (1 + b_left) ** 4 / t_left


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--order", type=int, default=120)
    args = parser.parse_args()
    if args.order < 9:
        parser.error("host truncation order must be at least nine")
    host = host_coefficients(args.order)
    pi = 16 * arctan_interval(5, 24) - 4 * arctan_interval(239, 9)
    host_radius = (16 / pi - 4) ** 2 / 16
    lo, hi = Fraction(746598, 10**7), Fraction(746599, 10**7)
    assert lo < host_radius.low <= host_radius.high < hi
    q_lo, _ = value_and_derivative(DONOR_COUNTS_BY_COST, lo)
    endpoint = Fraction(3, 40)
    q, dq = value_and_derivative(DONOR_COUNTS_BY_COST, endpoint)
    assert hi < endpoint and q + 2 * endpoint * dq < 1
    assert (hi * (1 - q_lo) ** 2) ** -3 > 2579
    print("Infinite host and recursive donors certify the 2,579 inverse budget.")
    for label, recursive in (("one layer", False), ("recursive", True)):
        lower, upper = rate(host, recursive)
        print(
            f"{label}, host order {args.order}, rate per tetrahedron in "
            f"[{sqrt_decimal(lower, 14, False)}, {sqrt_decimal(upper, 14, True)}]"
        )


if __name__ == "__main__":
    main()
