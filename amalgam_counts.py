"""Count unlabelled, oriented tetrahedral gluings with arbitrary vertex links."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction
from math import factorial, prod


def tetrahedron_types(length):
    """Cycle types on four common C3-orbits for one outer wreath cycle."""
    return [
        (1, [(length, 0)] * 4),
        (3, [(2 * length, 0)] * 2),
        (4, [(length, 1), (3 * length, 0)]),
        (4, [(length, 2), (3 * length, 0)]),
    ]


def face_pair_types(length):
    """Cycle types on two common C3-orbits for one outer wreath cycle."""
    return [
        (1, [(length, 0)] * 2),
        (3, [(2 * length, 0)]),
        (2, [(length, 1), (length, 2)]),
    ]


def wreath_distributions(max_blocks, group_order, local_types):
    """Compute cycle-type probabilities by differentiating the cycle index."""
    distributions = [{(): Fraction(1)}]
    for blocks in range(1, max_blocks + 1):
        current = defaultdict(Fraction)
        for length in range(1, blocks + 1):
            for multiplicity, new_parts in local_types(length):
                coefficient = Fraction(multiplicity, blocks * group_order)
                for parts, probability in distributions[blocks - length].items():
                    combined = tuple(sorted((*parts, *new_parts)))
                    current[combined] += coefficient * probability
        assert sum(current.values()) == 1
        distributions.append(current)
    return distributions


def centralizer_order(parts, centralizers=(3, 3, 3)):
    return prod(
        (centralizers[voltage] * length) ** count * factorial(count)
        for (length, voltage), count in Counter(parts).items()
    )


def counts(max_tetrahedra, *, tetra_action=(12, tetrahedron_types),
           face_action=(6, face_pair_types), centralizers=(3, 3, 3)):
    tetrahedra = wreath_distributions(max_tetrahedra, *tetra_action)
    face_pairs = wreath_distributions(2 * max_tetrahedra, *face_action)
    all_counts = [1]
    connected = [0]
    log_derivative = [0]
    for n in range(1, max_tetrahedra + 1):
        total = sum(
            centralizer_order(parts, centralizers) * probability
            * face_pairs[2 * n].get(parts, 0)
            for parts, probability in tetrahedra[n].items()
        )
        assert total.denominator == 1
        all_counts.append(int(total))
        log_derivative.append(
            n * all_counts[n]
            - sum(log_derivative[k] * all_counts[n - k] for k in range(1, n))
        )
        proper_divisor_sum = sum(k * connected[k] for k in range(1, n) if n % k == 0)
        quotient, remainder = divmod(log_derivative[n] - proper_divisor_sum, n)
        assert remainder == 0
        connected.append(quotient)
        yield n, all_counts[n], connected[n]


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("max_tetrahedra", type=int)
    args = parser.parse_args()
    if args.max_tetrahedra < 0:
        parser.error("max_tetrahedra must be nonnegative")
    print("tetrahedra all connected")
    for row in counts(args.max_tetrahedra):
        print(*row)
