"""Certify the word lower bound using the exact census and symmetry numerators."""

import csv
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_rows(name, delimiter="\t"):
    with (ROOT / name).open(newline="") as handle:
        return list(csv.DictReader(handle, delimiter=delimiter))


def flag_deficit(n, one_vertex):
    if n == 10:

        def numerator(path, field):
            return sum(
                int(row[field])
                for row in read_rows(path)
                if int(row["vertex_count"]) == 1 and int(row["order"]) > 1
            )

        assert one_vertex
        return (
            numerator("cyclic-fixed-n10.tsv", "mednykh_numerator"),
            numerator("reflection-fixed-n10.tsv", "reflection_numerator"),
        )

    def selected(row):
        return int(row["tetrahedra"]) == n and (
            not one_vertex or int(row["vertices"]) == 1
        )

    cyclic = sum(
        int(row["Mednykh_numerator_for_elements_of_this_order"])
        for row in read_rows("schreier-census.tsv")
        if selected(row) and int(row["order"]) > 1
    )
    mirrors = sum(
        int(row["mirror_fixed_classes"])
        for row in read_rows("schreier-mirrors.tsv")
        if selected(row)
    )
    return cyclic, 12 * n * mirrors


def residual_coefficients():
    census = {
        (int(row["n"]), row["scope"]): row
        for row in read_rows("sphere_census_counts.csv", ",")
    }
    flags = {n: int(census[n, "all"]["spheres_rooted"]) for n in range(1, 8)}
    for n in (8, 9, 10):
        one_vertex = n == 10
        classes = int(census[n, "one" if one_vertex else "all"]["spheres_unoriented"])
        preserving, reversing = flag_deficit(n, one_vertex)
        flags[n] = 24 * n * classes - preserving - reversing
        print(
            f"n={n}, symmetry numerators {preserving}, {reversing}, flags >= {flags[n]}"
        )
    # Through nine only one-letter words occur. At ten the stock used
    # consists entirely of one-vertex spheres, disjoint from every output.
    return {n: flags[n] - (6 * flags.get(n - 4, 0) if n < 10 else 0) for n in flags}


def main():
    residual = residual_coefficients()
    q = Fraction("7.41124300287")
    a = 6 / q**4
    mass = sum(count / q**n for n, count in residual.items())
    gap = 1 + a - a * mass
    assert 0 < a < 1 and (gap < 0 or gap**2 < 4 * a)
    print(
        f"Strict lower bound certified at {float(q):.11f} using exact rational arithmetic."
    )


if __name__ == "__main__":
    main()
