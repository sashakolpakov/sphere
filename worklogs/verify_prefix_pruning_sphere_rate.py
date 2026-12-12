"""Lower sphere coefficients from a prefix decision on actual join candidates."""

from math import comb
from fractions import Fraction

from count_collar_free_reassemblies import census_stock, placement_numerator
from verify_planar_medial_core_rate import medial_library
from verify_reusable_lune_channels import stock_counts
from verify_multivertex_native_sphere_rate import decoration_weights, profile_mass
from verify_six_tetrahedron_face_joins import four_tetrahedron_floors
from verify_slit_word_census_rate import read_rows


def ceil_ratio(numerator, denominator):
    return -(-numerator // denominator)


def primitive_floor(census, counts, maximum):
    """Upper-bound the mass having a marked collar, then reassemble primitives."""
    primitive = census_stock()
    cap = {n: int(row["spheres_rooted"]) if n <= 7 else 24 * n * int(row["spheres_unoriented"])
           for (n, scope), row in census.items() if scope == "one"}
    for size in range(8, min(maximum, 15) + 1):
        marked = 6 * size * sum(cap[i] * cap[size - 4 - i] for i in range(1, size - 4))
        primitive[size] = max(0, counts[size] - marked)
    floor = [0] * (maximum + 1)
    prev = [1] + [0] * maximum
    for pieces in range(1, (maximum + 4) // 5 + 1):
        padding = 4 * (pieces - 1)
        nxt = [0] * (maximum + 1)
        for size, flags in primitive.items():
            for volume in range(size, maximum - padding + 1):
                nxt[volume] += prev[volume - size] * flags
        for volume, product in enumerate(nxt):
            if product:
                total = volume + padding
                floor[total] += ceil_ratio(placement_numerator(total, pieces) * product, pieces)
        prev = nxt
    return floor


def prefix_floors(stock):
    counts = stock.copy()
    maximum = max(stock)
    max_guests = (maximum - 1) // 5
    powers = [[0] * (maximum + 1) for _ in range(max_guests + 1)]
    powers[0][0] = 1
    probabilities = [(1, 1), (7, 8), (3, 4), (1, 2), (1, 4), (1, 8)]
    for total in range(1, maximum + 1):
        limit = (total - 1) // 5
        # terms[k, b] counts placements with k stops and at most b continuations.
        terms = {}
        for k in range(1, limit + 1):
            for parent in range(1, total - 5 * k + 1):
                b = (parent - 1) // 5
                mass = (counts[parent] * 6**k * comb(2 * parent + k - 1, k)
                        * powers[k][total - parent - 4 * k])
                terms[k, b] = terms.get((k, b), 0) + mass
        for a, d in probabilities:
            if limit == 0:
                continue
            numerator = sum(mass * a**k * (d - a)**b * d**(limit - k - b)
                            for (k, b), mass in terms.items())
            counts[total] = max(counts[total], ceil_ratio(numerator, d**limit - (d - a)**limit))
        for k in range(1, min(total, max_guests) + 1):
            powers[k][total] = sum(counts[i] * powers[k - 1][total - i]
                                   for i in range(1, total - k + 2))
    return counts


def enriched_library(maximum=75):
    census = {(int(row["n"]), row["scope"]): row for row in read_rows("sphere_census_counts.csv", ",")}
    stock, profiles, coarse = medial_library()
    if maximum != max(stock):
        stock = stock_counts(census, maximum)
    floor = primitive_floor(census, stock, max(stock))
    stock = {n: max(count, floor[n]) for n, count in stock.items()}
    while True:
        previous = stock
        stock = stock_counts(census, max(stock), prefix_floors(four_tetrahedron_floors(stock)))
        if stock == previous:
            # These two-vertex trees are already included in the coarse census.
            for n, flags in ((8, 6912), (9, 62208)):
                coarse[n] -= flags
            return stock, profiles, coarse


def pressure_gap(q, u, data, upper=False):
    stock, profiles, coarse = data
    z = 1 / q
    weights, slopes, rounded = decoration_weights(z, u, upper)
    I, J, e, tetra, aaab, aabb, _, _ = weights
    i, j, _, a, b, c, _, _ = slopes
    x = rounded(z * I**2 * tetra)
    y = rounded(6 * z**6 * I**2 * J**10 * aaab**4 * aabb**2)
    alpha = a + 2 * i
    beta = 2 * i + 10 * j + 4 * b + 2 * c

    def series(value):
        # Horner's rule on the same absolute rational grid as the local weights.
        # Rounding after each multiplication preserves the chosen enclosure.
        scale = 10**28
        grid_value = rounded(value) * scale
        if grid_value.denominator != 1:
            raise ArithmeticError("incompatible rounding grids")
        t = 0
        for size in range(max(stock), 0, -1):
            product = (t + stock[size] * scale) * grid_value.numerator
            t = ceil_ratio(product, scale) if upper else product // scale
        return Fraction(t, scale)

    def bank(w):
        return rounded(series(x / (1 - w)**2) / (1 - w))

    # On the upper grid a stationary iterate is itself a supersolution
    # to the exact increasing operator. Lower iterates minorize its least root.
    w = Fraction()
    for _ in range(1000):
        if w >= 1:
            raise ArithmeticError("tree evaluation left its convergence interval")
        successor = rounded(y * bank(w))
        if successor == w:
            break
        w = successor
    else:
        raise ArithmeticError("tree enclosure did not stabilize on its rational grid")

    current = series(x / (1 - w)**2)
    mass = alpha * current + beta * y * bank(w)**2
    bare = z**2 * e**4 + z**5 * e**10
    return rounded(mass) + bare + profile_mass(z, u, profiles, upper, coarse) - u


def certify_enrichment(q_text, centre_text, spacing_text, data):
    q, centre, step = map(Fraction, (q_text, centre_text, spacing_text))
    points = [centre + k * step for k in (-2, -1, 1, 2)]
    lo = [pressure_gap(q, u, data) for u in points]
    hi = [pressure_gap(q, u, data, upper=True) for u in points]
    if not all(a <= b for a, b in zip(lo, hi)):
        raise ArithmeticError("inconsistent enclosures")
    if not (hi[1] < lo[0] and lo[3] > hi[2]):
        raise ArithmeticError("secants fail to bracket the minimum")
    left = (lo[1] - hi[0]) / step
    right = (hi[3] - lo[2]) / step
    margin = min(lo[0], lo[3], lo[1] + 3 * step * left, lo[2] - 3 * step * right)
    if margin <= 0:
        raise ArithmeticError("no positive uniform margin")
    print(f"Unrestricted sphere rate > {q_text}, margin > {float(margin):.8g}")


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=250, help="maximum size of a one-vertex piece")
    parser.add_argument("--certificate", nargs=3, metavar=("BASE", "CENTRE", "STEP"))
    options = parser.parse_args()
    presets = {
        75: ("10.1719592", "0.47399750", "0.000001"),
        125: ("10.34067042", "0.46084815", "0.000025"),
        175: ("10.42397959", "0.44140339", "0.000001"),
        250: ("10.49241488", "0.40778422", "0.000002"),
    }
    certificate = options.certificate or presets.get(options.through)
    if options.through < 15 or certificate is None:
        parser.error("choose a listed cutoff (75, 125, 175, 250) or supply a certificate at a cutoff of at least 15")
    certify_enrichment(*certificate, enriched_library(options.through))
