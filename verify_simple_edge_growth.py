"""Verify the algebraic and finite inequalities in simple-edge-growth.md."""

from collections import Counter
from fractions import Fraction


def multiply_linear_factors(weight, factors):
    terms = {(0, 0, 0): weight}
    for factor in factors:
        product = Counter()
        for powers, value in terms.items():
            for variable, scalar in enumerate(factor):
                if scalar:
                    monomial = tuple(power + (i == variable)
                                     for i, power in enumerate(powers))
                    product[monomial] += value * scalar
        terms = product
    return terms


def check_polynomial():
    # Linear factors a, b, c, a+2b, a+2c, b+2c, a+b+2c of the common
    # denominator after substituting b=a+x and c=a+x+y.
    factors = [(1, 0, 0), (1, 1, 0), (1, 1, 1), (3, 2, 0),
               (3, 2, 2), (3, 3, 2), (4, 3, 2)]
    weights = (1, 1, 1, -4, -4, -4, 4)
    coefficients = Counter()
    for omitted, weight in enumerate(weights):
        coefficients.update(multiply_linear_factors(
            weight, factors[:omitted] + factors[omitted+1:]))
    assert sum(value != 0 for value in coefficients.values()) == 24
    assert all(value >= 0 for value in coefficients.values())
    assert coefficients[5, 1, 0] == 39
    assert coefficients[5, 0, 1] == 30
    assert coefficients[6, 0, 0] == 0
    # Compare eight times the numerator against Q(c-a)/(ac).
    comparison = multiply_linear_factors(2, [factors[1], *factors[3:], (0, 1, 1)])
    assert all(8 * coefficients[monomial] >= value
               for monomial, value in comparison.items())
    print("Continuous bound: positive excess unless a=b=c.")


def excess_at_integer_caps(a, b, c):
    ab, ac, bc = a//2, a//2, b//2
    abc = a//2 - (a == b == c and a % 2 == 0)
    u_ab = a + b - ab
    u_ac = a + c - ac
    u_bc = b + c - bc
    union = a + b + c - ab - ac - bc + abc
    assert union >= max(u_ab, u_ac, u_bc)
    return (Fraction(1, 2*a) + Fraction(1, 2*b) + Fraction(1, 2*c)
            - Fraction(1, u_ab) - Fraction(1, u_ac) - Fraction(1, u_bc)
            + Fraction(1, union))


def check_short_circuits():
    minimum = min((excess_at_integer_caps(a, b, c), a, b, c)
                  for a in range(2, 13) for b in range(a, 6*a)
                  for c in range(b, 6*a))
    assert minimum == (Fraction(217, 222300), 12, 12, 13)
    assert minimum[0] > Fraction(1, 1100)
    print(f"Integer bound: minimum {minimum[0]} at {minimum[1:]}.")


if __name__ == "__main__":
    check_polynomial()
    check_short_circuits()
