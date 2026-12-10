"""Enclose the global four-colour atom-stock growth rate after adding K six-sheet atoms.

    python3 worklogs/verify_enriched_atom_growth.py 12204

The rooted, colour-named atom inventory is an input. With G=H+K z^6,
the tetrahedron growth rate of its four-edge-insertion closure is the minimum
of (1+G(z))^2/sqrt(z) for 0<z<=R. This program bounds the minimum on the
whole interval, including the interior critical point. All tests and all
printed enclosures use integers or rational interval arithmetic.
"""

import argparse
from fractions import Fraction as Q
from functools import cache
from math import isqrt

from verify_handover_constants import (
    Interval,
    arctan_interval,
    check,
    derive_irreducibles,
)


def ceil_div(n, d):
    return -(-n // d)


class Moments:
    """F=sum Cat(j)^2 (v/16)^j and D=v dF/dv, for 0<=v<1."""

    scale = 10**35

    def __init__(self, order):
        self.order = order
        catalan = 1
        self.coefficients = []
        for j in range(order + 1):
            # Each stored coefficient divided by scale underestimates the true
            # normalized coefficient by less than 1/scale.
            self.coefficients.append((catalan * catalan * self.scale) >> (4 * j))
            catalan = 2 * (2 * j + 1) * catalan // (j + 2)

    def power_upper(self, v, exponent):
        """Fixed-point upward rounding keeps the enclosure compact near v=1."""
        scale = self.scale
        base = ceil_div(scale * v.numerator, v.denominator)
        value = scale
        while exponent:
            if exponent & 1:
                value = ceil_div(value * base, scale)
            base = ceil_div(base * base, scale)
            exponent //= 2
        return Q(value, scale)

    def evaluate(self, v):
        a, b = v.as_integer_ratio()
        scale = self.scale
        f_lo = f_hi = d_lo = d_hi = 0
        for j in range(self.order, -1, -1):
            coefficient = self.coefficients[j]
            f_lo = coefficient + f_lo * a // b
            f_hi = coefficient + 1 + ceil_div(f_hi * a, b)
            d_lo = j * coefficient + d_lo * a // b
            d_hi = j * (coefficient + 1) + ceil_div(d_hi * a, b)

        # binom(2j,j)/4^j <= 1/sqrt(j+1) by induction using
        # (2j+1)^2 (j+2) <= 4(j+1)^3. Thus Cat(j)^2/16^j <= (j+1)^(-3).
        k = self.order + 1
        power = self.power_upper(v, k)
        f_tail = min(Q(1, 2 * k * k), power / ((k + 1) ** 3 * (1 - v)))
        d_tail = min(Q(1, k), power / ((k + 1) ** 2 * (1 - v)))
        return (
            Interval(Q(f_lo, scale), Q(f_hi, scale) + f_tail),
            Interval(Q(d_lo, scale), Q(d_hi, scale) + d_tail),
        )


def stock_parameters(k):
    irreducible = derive_irreducibles(9)
    connected = [0, 1, 2, 8, 42, 262, 1828, 13820, 110954, 933458]
    corrections = {j: 3 * (irreducible[j] - connected[j]) for j in range(2, 10)}
    corrections[4] += 110
    corrections[5] += 2910
    corrections[6] += k
    return corrections


def evaluate_stock(v, f, derivative, corrections):
    # z = v F^2/16; I(z) = F-1; z I'(z) = D/(1+2D/F).
    z = v * f**2 / 16
    weighted_i = derivative / (1 + 2 * derivative / f)
    additions = [(j, c * z**j) for j, c in corrections.items()]
    h = 3 * (f - 1) - 2 * z - 3 * z**2 / (1 - z) + sum(a for _, a in additions)
    weighted_h = (
        3 * weighted_i
        - 2 * z
        - 3 * z**2 * (2 - z) / (1 - z) ** 2
        + sum(j * a for j, a in additions)
    )
    return z, h, 4 * weighted_h - (1 + h)


def sqrt_decimal(q, digits, up):
    n = isqrt(q.numerator * 10 ** (2 * digits) // q.denominator)
    if up and n * n * q.denominator < q.numerator * 10 ** (2 * digits):
        n += 1
    return f"{n // 10**digits}.{n % 10**digits:0{digits}d}"


def rate_enclosure(k, order, bits):
    corrections = stock_parameters(k)
    pi = 16 * arctan_interval(5, 24) - 4 * arctan_interval(239, 9)
    boundary = evaluate_stock(Q(1), 16 / pi - 4, 4 - 12 / pi, corrections)
    z, h, slope = boundary
    if slope.high <= 0:
        # 4zG'-1-G = -1 + sum (4j-1)g_j z^j is strictly increasing.
        return "boundary", (1 + h) ** 4 / z, (Q(1), Q(1))
    check(slope.low > 0, "Boundary criticality could not be separated")

    moments = Moments(order)

    @cache
    def at(v):
        if v == 1:
            return boundary
        return evaluate_stock(v, *moments.evaluate(v), corrections)

    # Find a positive point certifiably left of the minimizer, allowing
    # arbitrarily large K. The right endpoint 1 already has certified sign.
    left = Q(1, 2)
    right = Q(1)
    while at(left)[2].high >= 0:
        if at(left)[2].low > 0:
            right = left
        left /= 2

    # Two independent bisections allow for uncertain slope signs within the
    # moment truncation error. Only certified signs become final endpoints.
    lo, hi = left, right
    for _ in range(bits):
        mid = (lo + hi) / 2
        if at(mid)[2].high < 0:
            lo = mid
        else:
            hi = mid
    left = lo
    lo, hi = left, right
    for _ in range(bits):
        mid = (lo + hi) / 2
        if at(mid)[2].low > 0:
            hi = mid
        else:
            lo = mid
    right = hi

    z_left, h_left, negative = at(left)
    z_right, h_right, positive = at(right)
    check(negative.high < 0 < positive.low and left < right, "Interior bracket")
    # G is increasing. Its value on the bracket is bounded below at the
    # left endpoint, while evaluating the objective at either end bounds
    # its minimum above. Work with the square to avoid rounding a radical.
    lower = (1 + h_left.low) ** 4 / z_right.high
    # The objective is also convex in log(z): its expansion is a sum of
    # positive multiples of exp((j-1/2)*log(z)). The logarithmic-coordinate
    # derivative at the left endpoint equals the objective times
    # (4zG'-1-G)/(2(1+G)). A supporting tangent bounds the true minimum
    # from below, using log(z_right/z_left) <= z_right/z_left - 1.
    ratio_minus_one = z_right.high / z_left.low - 1
    relative = 1 + negative.low * ratio_minus_one / (2 * (1 + h_left.low))
    if relative > 0:
        lower = max(lower, (1 + h_left.low) ** 4 / z_left.high * relative**2)
    upper = min(
        (1 + h_left.high) ** 4 / z_left.low, (1 + h_right.high) ** 4 / z_right.low
    )
    return "interior", Interval(lower, upper), (left, right)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "K", type=int, help="additional rooted, colour-named six-sheet sphere atoms"
    )
    parser.add_argument(
        "--order", type=int, default=8192, help="Catalan-square truncation order"
    )
    parser.add_argument(
        "--bits", type=int, default=60, help="bisection steps per endpoint"
    )
    args = parser.parse_args()
    if args.K < 0 or args.order < 10 or args.bits < 1:
        parser.error("K must be nonnegative, order >= 10 and bits >= 1")
    regime, squared, _ = rate_enclosure(args.K, args.order, args.bits)
    print(f"K = {args.K}; {regime} minimum")
    print(
        "Rate per tetrahedron in ["
        + sqrt_decimal(squared.low, 12, False)
        + ", "
        + sqrt_decimal(squared.high, 12, True)
        + "]"
    )
    print(
        "Squared rate in ["
        + sqrt_decimal(squared.low**2, 12, False)
        + ", "
        + sqrt_decimal(squared.high**2, 12, True)
        + "]"
    )


if __name__ == "__main__":
    main()
