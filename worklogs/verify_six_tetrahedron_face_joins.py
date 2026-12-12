"""Certify the unrestricted sphere rate with four- and six-tetrahedron face joins."""

from argparse import ArgumentParser
from collections import Counter
from math import comb

from verify_planar_medial_core_rate import medial_library
from verify_reusable_lune_channels import certify


def four_tetrahedron_floors(stock):
    """Insert ordered guest stacks on the 2n faces of one flagged parent."""
    counts = stock.copy()
    cutoff = max(stock)
    max_guests = (cutoff - 1) // 5
    powers = [[0] * (cutoff + 1) for _ in range(max_guests + 1)]
    powers[0][0] = 1
    for total in range(1, cutoff + 1):
        for guest in range(1, total - 4):
            guest_ball = guest + 4
            max_candidates = (total - 1) // guest_ball
            size_offsets = [1]
            for number in range(1, max_candidates + 1):
                # After contracting all q-twins, their root-away components
                # are nested or disjoint. The four collar tetrahedra plus an
                # old guest tetrahedron survive outside all proper guest shores.
                # Thus candidates in five consecutive sizes are disjoint.
                extended = [0] * (len(size_offsets) + 4)
                for offset, ways in enumerate(size_offsets):
                    for extra in range(5):
                        extended[offset + extra] += ways * counts[guest + extra]
                size_offsets = extended
                flags = 0
                for offset, ways in enumerate(size_offsets):
                    parent = total - number * guest_ball - offset
                    if parent < 1:
                        break
                    placements = comb(2 * parent + number - 1, number)
                    flags += counts[parent] * placements * ways
                readings = comb(max_candidates, number)
                counts[total] = max(counts[total], -(-6**number * flags // readings))

        for number in range(1, (total - 1) // 5 + 1):
            # Admissible guests of any size have five private tetrahedra and
            # avoid the root. Selecting k guests determines their shores.
            flags = 0
            for parent in range(1, total - 5 * number + 1):
                guest_sum = total - parent - 4 * number
                placements = comb(2 * parent + number - 1, number)
                flags += counts[parent] * placements * powers[number][guest_sum]
            readings = comb((total - 1) // 5, number)
            counts[total] = max(counts[total], -(-6**number * flags // readings))

        # The convolutions used above involve only previously settled sizes.
        for number in range(1, min(total, max_guests) + 1):
            powers[number][total] = sum(counts[n] * powers[number - 1][total - n]
                                        for n in range(1, total - number + 2))
    return counts


def face_join_library(with_four_tetrahedron_joins=False):
    stock, profiles, coarse = medial_library()
    if with_four_tetrahedron_joins:
        stock = four_tetrahedron_floors(stock)
    cutoff = max(stock)
    powers = stock
    for pieces in range(2, (cutoff + 6) // 7 + 1):
        joins = pieces - 1
        # Keep the full two-piece convolution and all larger trees of total
        # size at most cutoff. Discarding positive terms gives a lower bound.
        max_old = 2 * cutoff if pieces == 2 else cutoff - 6 * joins
        next_power = Counter()
        for subtotal, flags in powers.items():
            for n, next_flags in stock.items():
                if subtotal + n <= max_old:
                    next_power[subtotal + n] += flags * next_flags
        powers = next_power

        for s, ordered_flags in powers.items():
            total = s + 6 * joins
            profile = (total, 2 * s + 2 * joins, 10 * joins, 0, s, 4 * joins, 2 * joins, 0, 0)
            # Each of the 2n native faces carries an ordered list of incident
            # tree edges. The Prüfer sum of the rising factorials (2n)^(d)
            # gives this binomial. Round once per disjoint (size, pieces) class.
            ways = comb(2 * s + 2 * pieces - 3, pieces - 2)
            numerator = 2**pieces * 3**joins * total * ways * ordered_flags
            flag_floor = -(-numerator // (pieces * joins))
            if total in coarse:
                # Replace this many coarse two-vertex weights by their full
                # profile. It includes every decoration in the coarse weight.
                if flag_floor != {8: 6912, 9: 62208}[total] or coarse[total] < flag_floor:
                    raise ArithmeticError("unexpected overlap with the two-vertex floor")
                coarse[total] -= flag_floor
            profiles[profile] = profiles.get(profile, 0) + flag_floor
    return stock, profiles, coarse


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--six-only", action="store_true", help="reproduce the six-tetrahedron certificate")
    options = parser.parse_args()
    if options.six_only:
        certify("9.4925364182", "0.45338724637", "0.0000002", face_join_library())
    else:
        certify("9.8503547747", "0.4689190787", "0.0000003", face_join_library(True))
