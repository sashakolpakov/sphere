"""Exact order-two mirror filling regression, with optional Regina topology.

Standard-library check:
  python3 -B worklogs/verify_order_two_mirror_fillings.py
Actual closed Seifert triangulations:
  PYTHONPATH=/tmp/tetra-regina-runtime /opt/homebrew/bin/python3.14 -B \
    worklogs/verify_order_two_mirror_fillings.py --regina

No generated files. The native mode constructs the specified closed Seifert
spaces; it does not infer a Seifert structure on an arbitrary input exterior.
"""

import argparse
from fractions import Fraction
from itertools import product
from math import comb


def image(vector, epsilon, twist):
    section, fibre = vector
    return (-epsilon * section, twist * section + epsilon * fibre)


def check(max_odd, native):
    regina = None
    if native:
        try:
            from regina import engine as regina
        except ImportError:
            import regina
    count, checked_spaces, census = 0, {}, []
    for odd in range(1, max_odd + 1, 2):
        expected = 2 * comb(odd, (odd - 1) // 2)
        for epsilon, beta in product((-1, 1), (-3, -1, 1, 3)):
            # Two even cusps exercise section changes while keeping k>=3.
            twists = [1] * odd + [2, -4]
            twists[0] += epsilon * beta - sum(twists)
            assert sum(twists) == epsilon * beta
            assert all(t % 2 for t in twists[:odd])
            assert all(t % 2 == 0 for t in twists[odd:])
            exceptional_twist = -epsilon * beta
            meridian = (2, beta)
            assert image(meridian, epsilon, exceptional_twist) == tuple(
                -epsilon * x for x in meridian
            )
            assert exceptional_twist + sum(twists) == 0
            centres = [Fraction(-epsilon * t, 2) for t in twists]
            assert sum(centres) == Fraction(-beta, 2)
            success = 0
            for signs in product((-1, 1), repeat=odd):
                slopes = [
                    x + (Fraction(signs[i], 2) if i < odd else 0)
                    for i, x in enumerate(centres)
                ]
                assert all(x.denominator == 1 for x in slopes)
                for i, x in enumerate(slopes):
                    transformed = image((1, int(x)), epsilon, twists[i])
                    normalized_x = transformed[1] * (-epsilon)
                    assert normalized_x == -epsilon * twists[i] - x
                    if i >= odd:
                        assert normalized_x == x
                    else:
                        assert abs(normalized_x - x) == 1
                        # Common Farey neighbour of fibre and other eigen-slope.
                        assert abs(-epsilon * twists[i] - 2 * x) == 1
                euler = Fraction(beta, 2) + sum(slopes)
                assert euler == Fraction(sum(signs), 2)
                order = abs(beta + 2 * sum(slopes))
                assert order == abs(sum(signs)) and order % 2 == 1
                success += order == 1
                count += 1
                key = beta, int(sum(slopes))
                if regina is not None and key not in checked_spaces:
                    space = regina.SFSpace()
                    space.insertFibre(2, beta)
                    # Aggregate only regular fibres; their coefficients add.
                    space.insertFibre(1, key[1])
                    triangulation = space.construct()
                    triangulation.simplify()
                    assert triangulation.isValid() and triangulation.isClosed()
                    assert triangulation.isOrientable()
                    assert triangulation.isSphere() == (order == 1)
                    homology = triangulation.homology()
                    assert homology.rank() == 0
                    if order == 1:
                        assert homology.countInvariantFactors() == 0
                    else:
                        assert homology.countInvariantFactors() == 1
                        assert homology.invariantFactor(0) == int(order)
                    checked_spaces[key] = triangulation.isoSig()
            assert success == expected
        census.append((odd, expected, 2**odd))
    print("Exact filling choices checked:", count)
    print("(odd cusps, successful choices, all choices):", census)
    if regina is not None:
        print(
            "Regina",
            regina.versionString(),
            "closed Seifert fixtures:",
            len(checked_spaces),
        )


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-odd", type=int, default=13)
    parser.add_argument("--regina", action="store_true")
    args = parser.parse_args()
    if args.max_odd < 1:
        parser.error("--max-odd must be positive")
    check(args.max_odd, args.regina)


if __name__ == "__main__":
    main()
