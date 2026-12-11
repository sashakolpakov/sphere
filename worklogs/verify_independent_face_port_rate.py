"""Evaluate the separate-face tree certificate with rational census data."""

from fractions import Fraction

from verify_slit_word_census_rate import flag_deficit, read_rows, residual_coefficients


def main():
    cells = {
        int(row["n"]): row
        for row in read_rows("sphere_census_counts.csv", ",")
        if row["scope"] == "one"
    }
    counts = {
        n: int(row["spheres_rooted"])
        if n < 8
        else 24 * n * int(row["spheres_unoriented"]) - sum(flag_deficit(n, True))
        for n, row in cells.items()
    }
    q = Fraction("7.42305866639")
    z = 1 / q
    mass = sum(value * z**n for n, value in residual_coefficients().items())
    leaves = sum(value * z**n for n, value in counts.items())
    child = 36 * z**8 * leaves
    added = sum(
        value * z**n * ((1 + child) ** (2 * n) - 1) for n, value in counts.items()
    )
    a = 6 * z**4
    gap = 1 + a - a * (mass + added)
    assert 0 < a < 1 and (gap < 0 or gap**2 < 4 * a)
    print(f"Tree contribution {float(added):.9f}; strict rate > {float(q):.11f}.")


if __name__ == "__main__":
    main()
