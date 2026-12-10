"""Check the independent Alexander, 2-adic and cyclic-rank inverses for the port.

Run with python3 -B worklogs/verify_alexander_port_spectrum.py.
The default checks use the standard library. For the braid and cover checks,
run the following in a Python environment with SnapPy and Spherogram installed
(tested with versions 3.3.2 and 2.4.1 respectively).

  python3 -B worklogs/verify_alexander_port_spectrum.py --braid-check
"""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
from math import gcd, lcm, prod


def alexander_product(weights):
    coefficients = [1]
    for weight in weights:
        result = [0] * (len(coefficients) + 2 * weight)
        for exponent, coefficient in enumerate(coefficients):
            result[exponent] += coefficient
            result[exponent + weight] -= coefficient
            result[exponent + 2 * weight] += coefficient
        coefficients = result
    return coefficients


def divide_factor(coefficients, weight):
    remainder = list(coefficients)
    quotient = [0] * (len(remainder) - 2 * weight)
    for i in range(len(quotient)):
        coefficient = remainder[i]
        quotient[i] = coefficient
        remainder[i] = 0
        remainder[i + weight] += coefficient
        remainder[i + 2 * weight] -= coefficient
    assert not any(remainder)
    return quotient


def polynomial_inverse(coefficients):
    weights = []
    while len(coefficients) > 1:
        weight = next(i for i in range(1, len(coefficients)) if coefficients[i])
        multiplicity = -coefficients[weight]
        assert multiplicity > 0
        for _ in range(multiplicity):
            coefficients = divide_factor(coefficients, weight)
            weights.append(weight)
    assert coefficients == [1]
    return tuple(weights)


def two_adic_inverse(value, bound):
    modulus = 1 << (bound + 1)
    value %= modulus
    weights = []
    while value != 1:
        difference = value - 1
        weight = (difference & -difference).bit_length() - 1
        assert 1 <= weight <= bound and (not weights or weights[-1] < weight)
        factor = 1 - (1 << weight) + (1 << (2 * weight))
        value = (value * pow(factor, -1, modulus)) % modulus
        weights.append(weight)
    return tuple(weights)


def rank_contribution(index, weight):
    copies = gcd(index, weight)
    return 2 * copies if (index // copies) % 6 == 0 else 0


def cyclic_inverse(excess_ranks):
    """Divisor inversion followed by descending coprime-multiple inversion."""
    cutoff = len(excess_ranks) - 1
    primitive = list(excess_ranks)
    totient = list(range(cutoff + 1))
    for d in range(1, cutoff + 1):
        for multiple in range(2 * d, cutoff + 1, d):
            primitive[multiple] -= primitive[d]
            totient[multiple] -= totient[d]

    count = Counter()
    for weight in range(cutoff // 6, 0, -1):
        possible, remainder = divmod(primitive[6 * weight], totient[6 * weight])
        assert remainder == 0
        for factor in range(2, cutoff // (6 * weight) + 1):
            if gcd(factor, 6) == 1:
                possible -= count[factor * weight]
        assert possible >= 0
        count[weight] = possible
    return tuple(sorted(count.elements()))


def cyclic_matrix_nullity(index, weight):
    """Exact nullity of I - S^weight + S^(2*weight) for the cyclic shift S."""
    matrix = [[Fraction(0) for _ in range(index)] for _ in range(index)]
    for i in range(index):
        matrix[i][i] += 1
        matrix[(i + weight) % index][i] -= 1
        matrix[(i + 2 * weight) % index][i] += 1
    rank = 0
    for col in range(index):
        pivot = next((j for j in range(rank, index) if matrix[j][col]), None)
        if pivot is None:
            continue
        matrix[pivot], matrix[rank] = matrix[rank], matrix[pivot]
        for j in range(rank + 1, index):
            if matrix[j][col]:
                coefficient = matrix[j][col] / matrix[rank][col]
                for k in range(col, index):
                    matrix[j][k] -= coefficient * matrix[rank][k]
        rank += 1
    return index - rank


def check_inverses(weights, bound, distinct):
    expected = tuple(sorted(weights))
    coefficients = alexander_product(weights)
    assert polynomial_inverse(coefficients) == expected
    if distinct:
        value_at_two = sum(c << i for i, c in enumerate(coefficients))
        assert two_adic_inverse(value_at_two, bound) == expected
    table = [0] + [
        sum(rank_contribution(d, w) for w in weights) for d in range(1, 6 * bound + 1)
    ]
    assert cyclic_inverse(table) == expected


def braid_inverse(word):
    return [-letter for letter in reversed(word)]


def s3_homomorphisms(group):
    """Exhaust actual diagram-group assignments; no cable relations are supplied."""
    symmetric = tuple(permutations(range(3)))
    identity = (0, 1, 2)

    def compose(left, right):
        return tuple(left[right[i]] for i in range(3))

    def evaluate(word, images):
        value = identity
        for letter in word:
            image = images[letter.lower()]
            if letter.isupper():
                image = tuple(image.index(i) for i in range(3))
            value = compose(value, image)
        return value

    generators, relators = group.generators(), group.relators()
    assert len(generators) <= 5, "Unexpectedly unsimplified fixture presentation"
    total = noncyclic = 0
    for values in product(symmetric, repeat=len(generators)):
        images = dict(zip(generators, values))
        if all(evaluate(word, images) == identity for word in relators):
            total += 1
            # Every abelian subgroup of S_3 is cyclic.
            noncyclic += any(
                compose(left, right) != compose(right, left)
                for left in values
                for right in values
            )
    return total, noncyclic


def check_actual_braids():
    """Replay the blackboard correction, then use two cover enumerators.

    Replacing each crossing of sigma_1^3 by a P-by-P block swap gives
    blackboard parallels with pairwise linking 3. With delta=sigma_1...sigma_(P-1),
    delta^(-3P) removes that framing. Adding delta gives the zero-framed
    (P,1)-cable. The parallel sublinks and crossing signs calibrate the diagram
    before testing the cable group; this is not a test of a supplied formula.
    """
    try:
        # Import SnapPy first: it installs Link.exterior in Spherogram.
        import snappy
        import spherogram
    except ImportError as error:
        raise SystemExit(
            "--braid-check requires compatible SnapPy and Spherogram installations"
        ) from error

    print(
        f"Braid replay: SnapPy {snappy.__version__}, Spherogram {spherogram.__version__}"
    )
    fixtures = [
        ("trefoil", [1, 1, 1], {1: ((0,),), 2: ((3, 0),), 3: ((0, 0), (2, 2, 0))})
    ]
    for winding in (2, 6):
        block_swap = [
            generator
            for offset in range(winding)
            for generator in range(winding + offset, offset, -1)
        ]
        delta = list(range(1, winding))
        blackboard = spherogram.Link(braid_closure=block_swap * 3)
        assert len(blackboard.link_components) == winding
        assert blackboard.linking_matrix() == [
            [0 if i == j else 3 for j in range(winding)] for i in range(winding)
        ]
        zero_word = block_swap * 3 + braid_inverse(delta) * (3 * winding)
        parallel = spherogram.Link(braid_closure=zero_word)
        assert parallel.is_planar() and len(parallel.link_components) == winding
        assert parallel.linking_matrix() == [[0] * winding for _ in range(winding)]
        assert parallel.writhe() == 3 * winding
        for component in range(winding):
            strand = parallel.sublink(component)
            assert len(strand.link_components) == 1
            assert len(strand.crossings) == 3 and strand.writhe() == 3

        cable_word = block_swap * 3 + braid_inverse(delta) * (3 * winding - 1)
        expected = {degree: ((0,),) for degree in range(1, 4)}
        if winding == 2:
            # Degree three is outside the guaranteed exponent-two range.
            expected[3] = ((2, 2, 0),)
        fixtures.append((f"({winding},1)-cable", cable_word, expected))
        print(f"  P={winding}: {winding} zero-framed trefoil parallels calibrated")

    for name, word, expected in fixtures:
        link = spherogram.Link(braid_closure=word)
        assert link.is_planar() and len(link.link_components) == 1
        assert len(link.PD_code()) == len(word)
        exterior = link.exterior()
        assert exterior.is_orientable() and exterior.num_cusps() == 1
        assert exterior.homology().elementary_divisors() == [0]
        homomorphisms = s3_homomorphisms(exterior.fundamental_group())
        assert homomorphisms == ((12, 6) if name == "trefoil" else (6, 0))
        descriptions = []
        for degree, required in expected.items():
            for method in ("low_index", "snappea"):
                covers = exterior.covers(degree, method=method)
                profile = tuple(
                    sorted(
                        tuple(cover.homology().elementary_divisors())
                        for cover in covers
                    )
                )
                assert profile == required, (name, degree, method, profile, required)
                assert all(cover.is_orientable() for cover in covers)
            descriptions.append(f"d={degree}: {len(required)} cover(s), H1={required}")
        print(
            f"  {name}: {len(word)} crossings; S3 homs={homomorphisms[0]}, "
            f"noncyclic={homomorphisms[1]}; " + "; ".join(descriptions)
        )
    print("PASS: actual braid framing, three knot groups, and 18 cover enumerations.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--braid-check", action="store_true", help="also replay actual SnapPy cables"
    )
    args = parser.parse_args()
    matrix_cases = 0
    for index in range(1, 26):
        for weight in range(1, 14):
            assert cyclic_matrix_nullity(index, weight) == rank_contribution(
                index, weight
            )
            matrix_cases += 1

    permutation_cases = 0
    for m in range(1, 7):
        seen = set()
        for perm in permutations(range(1, m + 1)):
            weights = [i + (m + 1) * p for i, p in enumerate(perm, 1)]
            check_inverses(weights, m * m + 2 * m, distinct=True)
            assert 2 * sum(weights) == m * (m + 1) * (m + 2)
            scalar = prod(1 - (1 << w) + (1 << (2 * w)) for w in weights)
            assert scalar not in seen
            seen.add(scalar)
            decoded = sorted((w % (m + 1), w // (m + 1)) for w in weights)
            assert tuple(output for _, output in decoded) == perm
            permutation_cases += 1

    repeated_cases = 0
    for size in range(1, 5):
        for weights in combinations_with_replacement(range(1, 9), size):
            check_inverses(weights, 9, distinct=False)
            repeated_cases += 1

    for threshold in (2, 3, 4, 5, 6, 7):
        winding = lcm(*range(1, threshold + 1))
        for d in range(1, 4 * threshold + 1):
            copies = gcd(d, winding)
            for weight in (1, 2, 3, 5, 6, 7, 12):
                contribution = rank_contribution(d, winding * weight)
                assert contribution == copies * rank_contribution(d // copies, weight)
                if d <= threshold:
                    assert contribution == 0
    check_inverses((6, 18, 42), 43, distinct=True)
    print(
        f"PASS: {permutation_cases} permutations, {repeated_cases} weight multisets, "
        f"{matrix_cases} exact cyclic-shift matrix tests, and cable specialization."
    )
    if args.braid_check:
        check_actual_braids()


if __name__ == "__main__":
    main()
