"""Check successive joins, including reuse of a dart and cancellations in abelianization."""
from random import Random

from verify_active_hexagon_compression import components, hexagons
from verify_quartic_dihedral_mother import integral_presentation
from verify_two_rail_involution_path import cycles, inverse, product


def check(blocks, rng):
    b, c = hexagons(blocks)
    k = product(c, b)
    p = list(c)
    # Concatenate a single marginal cycle through all blocks, joining the successes.
    for i in range(1, blocks):
        p[6*(i-1)], p[6*i] = p[6*i], p[6*(i-1)]
    assert integral_presentation(product(c, inverse(p)), b, c).countGenerators() == 0
    good = True
    counts = [0, 0]
    for _ in range(len(c)):
        orbit = components(p, c)
        eligible = [(i, j) for i in range(len(c)) for j in range(i) if orbit[i] != orbit[j]]
        if not eligible:
            break
        before = len(cycles(product(p, k)))
        i, j = rng.choice(eligible)
        p[i], p[j] = p[j], p[i]
        after = len(cycles(product(p, k)))
        assert abs(after-before) == 1
        good &= after > before
        group = integral_presentation(product(c, inverse(p)), b, c)
        if good:
            assert group.countGenerators() == 0
        else:
            assert group.abelianisation().rank() > 0
        counts[good] += 1
    return counts


if __name__ == "__main__":
    rng = Random(30901)
    totals = [0, 0]
    for blocks in (1, 2, 3, 4, 8):
        for _ in range(4):
            totals = [a+b for a, b in zip(totals, check(blocks, rng))]
    print(f"Checked {totals[1]} split-only states and {totals[0]} states after an opposite-return merger.")
