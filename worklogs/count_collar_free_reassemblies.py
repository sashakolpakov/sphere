"""Count mixed-size four-tetrahedron joins of a supplied collar-free inventory.

The default stock uses the independently measured flagged one-vertex census
through size seven. To use another stock, call reassemblies(stock, maximum)
with a dictionary of tetrahedron counts and fully flagged multiplicities.
"""

from argparse import ArgumentParser
from math import comb

from verify_slit_word_census_rate import read_rows


def placement_numerator(total, pieces):
    """Return the mixed-size placement coefficient before division by pieces."""
    if pieces < 1 or total < 5 * pieces - 4:
        return 0
    coefficient = 0
    for j in range(pieces):
        faces = comb(2 * total, j)
        if j:
            faces -= 6 * comb(2 * total, j - 1)
        r = pieces - 1 - j
        coefficient += faces * 3**r * comb(pieces + r - 1, r)
    # With repeated input sizes the rational placement weight need not itself
    # be integral; multiply by the full ordered flag inventory before division.
    return 6 ** (pieces - 1) * coefficient


def reassemblies(stock, maximum):
    """Apply the exact inventory formula and return flagged counts through maximum."""
    if maximum < 1 or any(size < 1 or ways < 0 for size, ways in stock.items()):
        raise ValueError("a stock requires positive sizes and nonnegative counts")
    counts = [0] * (maximum + 1)
    previous = [1] + [0] * maximum
    for pieces in range(1, (maximum + 4) // 5 + 1):
        padding = 4 * (pieces - 1)
        power = [0] * (maximum + 1)
        for size, ways in stock.items():
            for volume in range(size, maximum - padding + 1):
                power[volume] += previous[volume - size] * ways
        for volume, ways in enumerate(power):
            if not ways:
                continue
            total = volume + padding
            numerator = placement_numerator(total, pieces) * ways
            count, remainder = divmod(numerator, pieces)
            if remainder:
                raise ArithmeticError("input stock has fractional flagged output mass")
            counts[total] += count
        previous = power
    return counts


def census_stock():
    census = {int(row["n"]): int(row["spheres_rooted"])
              for row in read_rows("sphere_census_counts.csv", delimiter=",")
              if row["scope"] == "one" and int(row["n"]) <= 7}
    # An unoriented table is counted here only if it has no collar anywhere.
    # verify_exact_one_vertex_patterns.py measures the last two stocks by
    # cutting the candidate shores before applying any condition on the root.
    stock = dict(census)
    stock.update({6: 1_877_376, 7: 27_938_580})
    if reassemblies(stock, 7)[1:] != [census[i] for i in range(1, 8)]:
        raise ArithmeticError("the collar-free reassembly disagrees with the complete census")
    return stock


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=30)
    maximum = parser.parse_args().through
    values = reassemblies(census_stock(), maximum)
    print(f"Exact flagged family from collar-free pieces of size at most seven: "
          f"{values[maximum]} at {maximum} tetrahedra.")
