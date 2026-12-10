#!/usr/bin/env python3
"""Exact arithmetic checks adapted from the 2026-12-09 handover audit.

Sources adapted (not runtime dependencies):
  tetrahedral-enumeration-handover/scripts/check_three_entry_pivots.py
  tetrahedral-enumeration-handover/scripts/check_meandric_rate.py

Repository statements checked:
  ../three-entry-tree-pivots.md
  four-colour-meandric-atom-enrichment.md
  hamiltonian-pair-atom-counts-and-interval-criterion.md

The pivot table is finite data. Its infinite tails and monotonicity are
checked through the explicit analytic certificates explained below, not
through a sample of large integers. The meandric calculation takes the
published finite connected-meander counts, finite atom counts, the
moment/cumulant identity and the Catalan-square boundary identities as
inputs. It does NOT enumerate atoms, recognize spheres, or verify the
topological/counting theorems. All numerical comparisons use Fractions.

Run from any directory with Python 3; only the standard library is used.
Any failed check raises AssertionError and exits nonzero, even with -O.
"""

import argparse
from dataclasses import dataclass
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as Q
from math import comb
import json


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def pivot_shortfall(a, b, c=None):
    base = (Q(1, a + b - 2) - Q(1, 2 * a - 1) - Q(1, 2 * b - 1)
            + Q(1, 3 * (3 * a - 2)) + Q(1, 3 * (3 * b - 2)))
    if c is None:
        return base
    return (base + Q(1, a + c - 1) + Q(1, b + c - 1)
            - Q(1, a + b + c - 3) - Q(1, 2 * c - 1)
            + Q(1, 3 * (3 * c - 2)))


def verify_pivots():
    expected = {
        (2, 3): ({3}, Q(1, 35), Q(-29, 420)),
        (2, 4): ({3}, Q(-1, 84), Q(-23, 210)),
        (2, 5): ({3}, Q(-31, 819), Q(-317, 2340)),
        (3, 3): ({3, 4}, Q(11, 420), Q(-23, 420)),
        (3, 4): ({4}, Q(11, 840), Q(-13, 210)),
    }
    rows = []
    for (a, b), (arg_expected, maximum_expected, limit_expected) in expected.items():
        values = {c: pivot_shortfall(a, b, c) for c in range(2, 24)}
        maximum = max(values.values())
        maximizers = {c for c, value in values.items() if value == maximum}
        limit = pivot_shortfall(a, b)
        check(maximizers == arg_expected, f"Wrong maximizing c at {(a, b)}")
        check(maximum == maximum_expected, f"Wrong D maximum at {(a, b)}")
        check(limit == limit_expected, f"Wrong D limit at {(a, b)}")
        check(maximum <= Q(1, 35), f"D exceeds 1/35 at {(a, b)}")
        check(a >= 2 and b >= 2, "Tail denominator assumptions")
        rows.append({"a": a, "b": b, "maximizing_c": sorted(maximizers),
                     "maximum": str(maximum), "limit": str(limit)})

    # Analytic tail certificate, valid for EVERY c>=24:
    # 1/(a+c-1)+1/(b+c-1) <= 2/(c+1).
    # The other c terms are negative, since 9c-6 > 2c-1 > 0.
    # The tail's upper bound decreases with c, so its endpoint suffices.
    check(7 * 24 - 5 > 0, "Tail negative-term certificate")
    worst_limit = max(pivot_shortfall(a, b) for a, b in expected)
    check(worst_limit == Q(-23, 420), "Wrong worst limiting shortfall")
    tail_bound = worst_limit + Q(2, 25)
    check(tail_bound < Q(1, 35), "Infinite tail exceeds the threshold")
    check(Q(1, 6 * 7) == Q(1, 42) < Q(1, 35), "a+b>=8 endpoint")

    def weight(d):
        return 1 - Q(d, 2 * d - 1) + Q(d, 3 * (3 * d - 2))

    check(weight(2) == Q(1, 2), "Wrong g(2)")
    check(weight(3) == Q(19, 35), "Wrong g(3)")
    # g'(d) has positive denominator and numerator
    # 3(3d-2)^2-2(2d-1)^2 = 19d^2-28d+10.
    # At d=u+2 this is 19u^2+48u+30, positive for all u>=0.
    derivative_numerator = (3 * 9 - 2 * 4, 3 * -12 - 2 * -4, 3 * 4 - 2)
    check(derivative_numerator == (19, -28, 10), "g derivative expansion")
    shifted = (19, 2 * 19 * 2 - 28, 19 * 4 - 28 * 2 + 10)
    check(shifted == (19, 48, 30) and all(x > 0 for x in shifted),
          "g monotonicity certificate")

    target = Q(13, 25)
    p0 = Q(1, 3)
    square_penalty = Q(2, 7) * Q(1, 35)
    check(square_penalty == Q(2, 245), "Wrong square-row penalty")
    priority_endpoint = Q(19, 35) - Q(3, 70) * p0 - square_penalty
    check(priority_endpoint == Q(51, 98) > target, "Priority endpoint")
    tree_endpoint = p0 + (1 - p0) ** 2 / (3 - 2 * p0)
    check(tree_endpoint == Q(11, 21), "Tree endpoint")
    check(tree_endpoint - Q(2, 1024) > target, "Truncated tree endpoint")
    # The tree expression's derivative numerator is 2p^2-6p+5.
    # At p=1-u this becomes 2u^2+2u+1, positive on [0,1].
    tree_shifted = (2, -4 + 6, 2 - 6 + 5)
    check(tree_shifted == (2, 2, 1), "Tree monotonicity certificate")
    check(Q(13, 2 * 13 - 1) == target, "Small-block retained fraction")

    c, kappa, s = Q(3, 19), Q(12, 25), Q(1, 3)
    check(kappa == 1 - target, "Retained/omitted fractions disagree")
    delta = c * s * s
    lhs = (1 - c * s) ** 2
    rhs = 3 * c * (Q(9, 2) * kappa ** 2
                   + Q(11, 2) * kappa * (s - c * s * s))
    margin = lhs - rhs
    check(margin == Q(2592, 225625) > 0, "Forest endpoint margin")
    # For 0<=u<=s, lhs'=-2c(1-cu)<0; rhs' is a positive constant
    # times (1-2cu)>0. Thus the displayed endpoint is the worst case.
    check(c > 0 and kappa > 0 and 1 - c * s > 0 and 1 - 2 * c * s > 0,
          "Uniform-s monotonicity certificate")
    x_endpoint = (s - delta) / kappa
    check(x_endpoint == Q(25, 38) < Q(3, 4), "Forest x endpoint")
    check(Q(1, 3) - delta == Q(6, 19), "Zero-Betti coefficient")

    return {"finite_table_c_range": [2, 23], "table": rows,
            "analytic_tail_upper_at_24": str(tail_bound),
            "priority_endpoint": str(priority_endpoint),
            "tree_endpoint_before_truncation": str(tree_endpoint),
            "forest_endpoint_margin": str(margin),
            "zero_betti_coefficient": str(Q(1, 3) - delta),
            "scope": "Arithmetic certificates, not the matrix or topology theorem"}


@dataclass(frozen=True)
class Interval:
    low: Q
    high: Q

    def __post_init__(self):
        object.__setattr__(self, "low", Q(self.low))
        object.__setattr__(self, "high", Q(self.high))
        check(self.low <= self.high, "Invalid interval")

    @staticmethod
    def point(x):
        return Interval(Q(x), Q(x))

    @staticmethod
    def coerce(x):
        return x if isinstance(x, Interval) else Interval.point(x)

    def __add__(self, other):
        other = self.coerce(other)
        return Interval(self.low + other.low, self.high + other.high)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.high, -self.low)

    def __sub__(self, other):
        return self + -self.coerce(other)

    def __rsub__(self, other):
        return self.coerce(other) + -self

    def __mul__(self, other):
        other = self.coerce(other)
        products = [a * b for a in (self.low, self.high)
                    for b in (other.low, other.high)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.coerce(other)
        check(not (other.low <= 0 <= other.high), "Interval division by zero")
        return self * Interval(1 / other.high, 1 / other.low)

    def __rtruediv__(self, other):
        return self.coerce(other) / self

    def __pow__(self, exponent):
        check(isinstance(exponent, int) and exponent >= 0, "Bad interval exponent")
        result = self.point(1)
        for _ in range(exponent):
            result *= self
        return result


def decimal_endpoint(value, rounding):
    """Outward decimal display; every assertion still uses exact fractions."""
    with localcontext() as ctx:
        ctx.prec = 80
        ctx.rounding = rounding
        result = Decimal(value.numerator) / Decimal(value.denominator)
        return str(result.quantize(Decimal("0.000000000000000000000001")))


def show_interval(value):
    return [decimal_endpoint(value.low, ROUND_FLOOR),
            decimal_endpoint(value.high, ROUND_CEILING)]


def arctan_interval(denominator, terms):
    # Alternating-series remainder for arctan(1/denominator).
    total = sum((Q((-1) ** j, (2 * j + 1) * denominator ** (2 * j + 1))
                 for j in range(terms)), Q(0))
    next_size = Q(1, (2 * terms + 1) * denominator ** (2 * terms + 1))
    return (Interval(total, total + next_size) if terms % 2 == 0
            else Interval(total - next_size, total))


def polynomial_product(a, b, order):
    out = [0] * (order + 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b[:order + 1 - i]):
            out[i + j] += x * y
    return out


def derive_irreducibles(order):
    catalan = [comb(2 * j, j) // (j + 1) for j in range(order + 1)]
    moment = [value * value for value in catalan]
    moment_squared = polynomial_product(moment, moment, order)
    argument = [0] + moment_squared[:order]
    powers = [[1] + [0] * order]
    for _ in range(order):
        powers.append(polynomial_product(powers[-1], argument, order))
    irreducible = [0] * (order + 1)
    for j in range(1, order + 1):
        check(powers[j][j] == 1, "Non-unit triangular series diagonal")
        irreducible[j] = moment[j] - sum(irreducible[i] * powers[i][j]
                                        for i in range(1, j))
        check(irreducible[j] > 0, "Nonpositive irreducible coefficient")
    # Check the entire composition, not just the values used in H.
    for j in range(1, order + 1):
        check(moment[j] == sum(irreducible[i] * powers[i][j]
                               for i in range(1, j + 1)), "Composition mismatch")
    return irreducible


def verify_meandric_rate(order):
    check(order >= 9, "Need all nine supplied connected-meander counts")
    irreducible = derive_irreducibles(order)
    expected_i = [1, 2, 8, 46, 322, 2546, 21870, 199494, 1904624]
    connected = [0, 1, 2, 8, 42, 262, 1828, 13820, 110954, 933458]
    check(irreducible[1:10] == expected_i, "Irreducible meander input mismatch")
    atom = {j: 6 * irreducible[j] - 3 * connected[j] - 3
            for j in range(2, 10)}
    check(list(atom.values()) == [3, 21, 147, 1143, 9789, 89757, 864099, 8627367],
          "Hamiltonian-pair atom arithmetic")
    all_atoms = {4: 257, 5: 4053}  # Supplied finite recognition data, not recomputed.
    correction = {j: 3 * (irreducible[j] - connected[j]) for j in range(2, 10)}
    differences = {j: all_atoms[j] - atom[j] for j in all_atoms}
    check(differences == {4: 110, 5: 2910}, "Finite atom corrections")
    for j, value in differences.items():
        correction[j] += value
    check(all(value >= 0 for value in correction.values()), "Negative correction")

    pi = Interval(Q(3141592653589793238, 10 ** 18),
                  Q(3141592653589793239, 10 ** 18))
    # Certify the repo's pi bracket using Machin's identity and exact
    # alternating-series remainder bounds. The trigonometric identity
    # pi=16 atan(1/5)-4 atan(1/239) is the analytic input here.
    machin = 16 * arctan_interval(5, 20) - 4 * arctan_interval(239, 8)
    check(pi.low < machin.low <= machin.high < pi.high, "Pi bracket not certified")

    f0 = 16 / pi - 4
    derivative = 4 - 12 / pi
    check(f0.low > 1 and derivative.low > 0, "Boundary-value positivity")
    radius = f0 ** 2 / 16
    check(0 < radius.low <= radius.high < 1, "Invalid cumulant radius")
    i_value = f0 - 1
    weighted_i_derivative = derivative / (1 + 2 * derivative / f0)
    correction_value = sum((coefficient * radius ** j
                            for j, coefficient in correction.items()),
                           Interval.point(0))
    correction_derivative = sum((j * coefficient * radius ** j
                                 for j, coefficient in correction.items()),
                                Interval.point(0))
    h_value = (3 * i_value - 2 * radius - 3 * radius ** 2 / (1 - radius)
               + correction_value)
    weighted_h_derivative = (3 * weighted_i_derivative - 2 * radius
                            - 3 * radius ** 2 * (2 - radius) / (1 - radius) ** 2
                            + correction_derivative)
    check(h_value.low > 0 and weighted_h_derivative.low > 0, "Stock positivity")
    slope = 4 * weighted_h_derivative / (1 + h_value)
    # Since sqrt(R)=F0/4, this expression uses no floating square root.
    rate = 4 * (1 + h_value) ** 2 / f0
    check(Q("0.99369820") < slope.low <= slope.high < Q("0.99369822") < 1,
          "Implicit-slope interval misses the claimed strict interval")
    check(Q("4.620351020") < rate.low <= rate.high < Q("4.620351021"),
          "Rate interval misses the claimed strict interval")
    check(rate.low ** 2 > 21, "Squared rate does not exceed 21")
    check(h_value.low > Q("0.1235936139977") and h_value.high < Q("0.1235936139980"),
          "H(R) comparison")
    check(weighted_h_derivative.low > Q("0.2791282397973")
          and weighted_h_derivative.high < Q("0.2791282397976"), "RH'(R) comparison")

    return {"series_order": order, "irreducible_coefficients": irreducible[1:],
            "finite_connected_meanders_input": connected[1:],
            "derived_hamiltonian_atom_counts": atom,
            "finite_all_atom_counts_input": all_atoms,
            "pi_bracket_certified_by": "Machin identity + rational alternating-series bounds",
            "R_interval": show_interval(radius),
            "H_R_interval": show_interval(h_value),
            "R_Hprime_R_interval": show_interval(weighted_h_derivative),
            "implicit_slope_interval": show_interval(slope),
            "rate_per_tetrahedron_interval": show_interval(rate),
            "rate_squared_gt_21": True,
            "scope": "Finite data + exact interval evaluation; analytic/combinatorial theorems are inputs"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--series-order", type=int, default=14)
    args = parser.parse_args()
    report = {"adapted_from": "2026-12-09 external handover audit scripts",
              "pivot_checks": verify_pivots(),
              "meandric_checks": verify_meandric_rate(args.series_order),
              "passed": True}
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
