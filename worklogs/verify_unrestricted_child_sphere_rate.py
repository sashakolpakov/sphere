"""Exact native-core lower bounds for the unrestricted sphere growth rate."""

from fractions import Fraction
from math import isqrt

from verify_slit_word_census_rate import flag_deficit, read_rows


def one_vertex_stock(census, cutoff):
    counts = {
        n: (
            int(row["spheres_rooted"])
            if n <= 7
            else 24 * n * int(row["spheres_unoriented"]) - sum(flag_deficit(n, True))
        )
        for (n, scope), row in census.items()
        if scope == "one"
    }
    assert set(counts) == set(range(1, 11))
    # supermultiplicativity-and-a-renewal-inequality-for-all-child-sizes.md,
    # first displayed inequality and (1): W_{m,0} >= 4 a_m for every m>=1.
    # All split pairs below have n,m>=1; the independent single-split
    # 216(m+10)n estimate requires m>=2. No seed or split is needed at N=11.
    # The polynomial stops at cutoff by dropping other nonnegative terms.
    for total in range(11, cutoff + 1):
        summed = 0
        best_split = 0
        for parent in range(1, total - 10):
            child = total - 10 - parent
            product = parent * counts[parent] * counts[child]
            summed += 1728 * product
            if child >= 2:
                best_split = max(best_split, 216 * (child + 10) * product)
        counts[total] = (max(summed, best_split) + total - 1) // total
    return counts


def series_at(coefficients, z):
    # Horner evaluation keeps the numerator and denominator sizes down.
    result = Fraction(0)
    for n in range(max(coefficients), -1, -1):
        result = result * z + coefficients.get(n, 0)
    return result


def native_mass_bound(z, u, stock, stellar_depth, all_distinct, upper):
    """Outward-rounded bounds on the native flag operator for the stated stock.

    All rounding is rational. Every auxiliary expression below is monotone in
    the rounded inputs, including y/(1+y) and 1/(1-y) on their domains.
    The lower library ends its tetrahedron stellar trees at stellar_depth.
    """
    scale = 10**28

    def round_out(value):
        numerator = value.numerator * scale
        denominator = value.denominator
        grid = -(-numerator // denominator) if upper else numerator // denominator
        return Fraction(grid, scale)

    e = 1 + u
    v = z**2 * e**2
    radical = 1 - 4 * v
    assert radical > 0
    grid = isqrt(radical.numerator * scale**2 // radical.denominator)
    # J = 2/(1+sqrt(1-4v)) decreases in the radical.
    root = Fraction(grid if upper else grid + 1, scale)
    J = round_out(2 / (1 + root))
    # Logarithmic derivative of J under L=(e/2)d/de is
    # vJ/(1-2vJ), using J=1+vJ².
    j = round_out(v * J / (1 - 2 * v * J))
    t = round_out(z**2 * J**3)
    assert t < 1
    I = round_out(1 / (1 - t))
    i = round_out(3 * j * t / (1 - t))

    # A^4, A^3B, A^2BC, and ABCD, with their logarithmic derivatives.
    A = B = C = F = Fraction(1)
    h = b = c = f = Fraction(0)
    for _ in range(stellar_depth):
        sa = round_out(z**3 * J**6 * B**4)
        sb = round_out(z**3 * J**3 * e**3 * C**3 * B)
        sc = round_out(z**3 * J * e**5 * F**2 * C**2)
        sf = round_out(z**3 * e**6 * F**4)
        h, b, c, f = (
            round_out(sa / (1 + sa) * (6 * j + 4 * b)),
            round_out(sb / (1 + sb) * (3 * j + Fraction(3, 2) + 3 * c + b)),
            round_out(sc / (1 + sc) * (j + Fraction(5, 2) + 2 * f + 2 * c)),
            round_out(sf / (1 + sf) * (3 + 4 * f)),
        )
        A, B, C, F = 1 + sa, 1 + sb, 1 + sc, 1 + sf

    mass = (h + 2 * i) * series_at(stock, round_out(z * A * I**2))
    if all_distinct:
        # Each of these two all-distinct cores has just one flag orbit.
        mass += z**2 * e**4 + z**5 * e**10
    return round_out(mass)


def certify_native(q_text, center_text, spacing_text, stock, stellar_depth, all_distinct):
    """Use outside extrapolations of two secants to a convex positive series."""
    z = 1 / Fraction(q_text)
    center = Fraction(center_text)
    spacing = Fraction(spacing_text)
    points = [center + n * spacing for n in (-2, -1, 1, 2)]
    lo = [
        native_mass_bound(z, u, stock, stellar_depth, all_distinct, False) - u
        for u in points
    ]
    hi = [
        native_mass_bound(z, u, stock, stellar_depth, all_distinct, True) - u
        for u in points
    ]
    assert all(l <= h for l, h in zip(lo, hi))
    assert hi[1] < lo[0] and lo[3] > hi[2]
    left_slope_lo = (lo[1] - hi[0]) / spacing
    right_slope_hi = (hi[3] - lo[2]) / spacing
    # The left secant is a decreasing minorant outside its two defining
    # points. Use it to the left of point 0, and from point 1 through 3.
    # The right secant covers [point 0,point 1] and everything past point 3.
    margins = [
        lo[0], lo[3],
        lo[1] + left_slope_lo * (points[3] - points[1]),
        lo[2] + right_slope_hi * (points[0] - points[2]),
    ]
    assert min(margins) > 0
    print(f"native rate > {q_text}; minimum gap > {float(min(margins)):.6g} (rounded)")


def main():
    census = {(int(r["n"]), r["scope"]): r for r in read_rows("sphere_census_counts.csv", ",")}
    stock = one_vertex_stock(census, 75)
    certify_native("8.52514922138", "0.62394816", "0.00000015", stock, 1, False)
    certify_native("8.64198706", "0.55235988", "0.0000015", stock, 8, True)


if __name__ == "__main__":
    main()
