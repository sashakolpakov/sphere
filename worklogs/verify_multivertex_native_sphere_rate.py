"""Verify the finite native-core bound; --census additionally regenerates the profile table."""

import argparse
import csv
from collections import Counter
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path

from verify_slit_word_census_rate import flag_deficit, read_rows
from verify_unrestricted_child_sphere_rate import native_mass_bound, one_vertex_stock


HERE = Path(__file__).resolve().parent
PROFILE_FILE = HERE / "multivertex_native_sphere_profiles.tsv"
TYPES = {(4,): 0, (1, 3): 1, (2, 2): 2, (1, 1, 2): 3, (1, 1, 1, 1): 4}


def load_profiles():
    with PROFILE_FILE.open() as handle:
        return {tuple(row[:-1]): row[-1] for row in
                (tuple(map(int, raw)) for raw in list(csv.reader(handle, delimiter="\t"))[1:])}


def census_profiles(n):
    from regina import engine as regina

    result = Counter()

    def gluing(perms):
        table = perms.triangulate()
        if table.countVertices() <= 1 or min(v.degree() for v in table.vertices()) < 6:
            return
        rims = set()
        faces = [0, 0, 0]
        for face in table.triangles():
            distinct = len({face.vertex(i).index() for i in range(3)})
            faces[distinct - 1] += 1
            if distinct == 3:
                rim = tuple(sorted(face.edge(i).index() for i in range(3)))
                if rim in rims:
                    return
                rims.add(rim)
        if not table.isSphere():
            return
        cells = [0] * len(TYPES)
        for tet in table.tetrahedra():
            counts = Counter(tet.vertex(i).index() for i in range(4))
            cells[TYPES[tuple(sorted(counts.values()))]] += 1
        group_order = len(table.findAllIsomorphisms(table))
        assert 24 * n % group_order == 0
        result[(n, *faces, *cells)] += 24 * n // group_order

    def pairing(faces, automorphisms):
        regina.GluingPermSearcher3.findAllPerms(
            faces, automorphisms, True, True, regina.Flags_CensusPurge(), gluing
        )

    regina.FacetPairing3.findAllPairings(n, regina.BoolSet(False), 0, pairing)
    return result



def two_vertex_floor(census):
    """Flag weights after removing all roots obtainable by one vertex addition."""
    ambient = read_rows("schreier-mirrors.tsv")
    result = {}
    for n in (8, 9):
        all_lower = (24 * n * int(census[n, "all"]["spheres_unoriented"])
                     - sum(flag_deficit(n, False)))
        one_upper = 24 * n * int(census[n, "one"]["spheres_unoriented"])
        three_or_more = sum(int(r["rooted"]) for r in ambient
                            if int(r["tetrahedra"]) == n and int(r["vertices"]) >= 3)
        pillow = 2 * n * int(census[n-2, "one"]["spheres_rooted"])
        stellar = n * int(census[n-3, "one"]["spheres_rooted"])
        result[n] = all_lower - one_upper - three_or_more - pillow - stellar
    assert result == {8: 74348829, 9: 1221438243}
    return result


def decoration_weights(z, u, upper, depth=8):
    """Enclose each local decoration and its logarithmic derivative."""
    scale = 10**28

    def rounded(x):
        numerator = x.numerator * scale
        grid = -(-numerator // x.denominator) if upper else numerator // x.denominator
        return Fraction(grid, scale)

    e = 1 + u
    v = z**2 * e**2
    radical = 1 - 4 * v
    assert radical > 0
    digit = isqrt(radical.numerator * scale**2 // radical.denominator)
    root = Fraction(digit if upper else digit + 1, scale)
    J = rounded(2 / (1 + root))
    j = rounded(v * J / (1 - 2 * v * J))
    t = rounded(z**2 * J**3)
    assert t < 1
    I = rounded(1 / (1 - t))
    i = rounded(3 * j * t / (1 - t))

    # Each row gives the number of J-faces, the number of native faces,
    # and the types of the four child tetrahedra of a single stellation.
    rows = (
        (6, 0, (1, 1, 1, 1)), (3, 3, (1, 3, 3, 3)),
        (2, 4, (3, 3, 3, 3)), (1, 5, (3, 3, 4, 4)),
        (0, 6, (4, 4, 4, 4)),
    )
    weights = [Fraction(1)] * len(rows)
    derivatives = [Fraction(0)] * len(rows)  # logarithmic derivatives
    for _ in range(depth):
        fresh_weights, fresh_derivatives = [], []
        for repeated, native, children in rows:
            star = rounded(z**3 * J**repeated * e**native * prod(weights[c] for c in children))
            slope = j * repeated + Fraction(native, 2) + sum(derivatives[c] for c in children)
            fresh_weights.append(1 + star)
            fresh_derivatives.append(rounded(star / (1 + star) * slope))
        weights, derivatives = fresh_weights, fresh_derivatives

    return [I, J, e] + weights, [i, j, Fraction(1, 2)] + derivatives, rounded


def profile_mass(z, u, profiles, upper, coarse, depth=8):
    """Evaluate G and (e/2)dG/de through nonnegative rational operations."""
    weights, derivatives, rounded = decoration_weights(z, u, upper, depth)
    J, j = weights[1], derivatives[1]
    mass = Fraction(0)
    for (n, *powers), flags in profiles.items():
        G = Fraction(flags, n) * z**n * prod(w**k for w, k in zip(weights, powers))
        slope = sum(d * k for d, k in zip(derivatives, powers))
        mass += rounded(G * slope)
    for n, flags in coarse.items():
        # Two-vertex sources have at least three mixed physical faces. On
        # every other face keep only unfilled stacks of bare pillows.
        G = Fraction(flags, n) * z**n * J**3 / (1 - z**2)**(2*n-3)
        mass += rounded(G * 3 * j)
    return rounded(mass)


def certify(profiles, q_text, center_text, spacing_text, with_floor=False, with_moments=False):
    q, center, spacing = map(Fraction, (q_text, center_text, spacing_text))
    z = 1 / q
    census = {(int(r["n"]), r["scope"]): r for r in read_rows("sphere_census_counts.csv", ",")}
    stock = one_vertex_stock(census, 75, with_native_moves=True, with_marked_moments=with_moments)
    coarse = two_vertex_floor(census) if with_floor else {}
    points = [center + k * spacing for k in (-2, -1, 1, 2)]

    def gaps(upper):
        return [native_mass_bound(z, u, stock, 8, True, upper)
                + profile_mass(z, u, profiles, upper, coarse) - u for u in points]

    lo, hi = gaps(False), gaps(True)
    assert all(a <= b for a, b in zip(lo, hi))
    # A secant is a minorant of a convex function outside the two abscissae.
    assert hi[1] < lo[0] and lo[3] > hi[2]
    left = (lo[1] - hi[0]) / spacing
    right = (hi[3] - lo[2]) / spacing
    margin = min(lo[0], lo[3], lo[1] + left * (points[3] - points[1]),
                 lo[2] + right * (points[0] - points[2]))
    assert margin > 0
    print(f"rate > {q_text}; global rational margin > {float(margin):.6g} (rounded)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--census", action="store_true")
    args = parser.parse_args()
    profiles = load_profiles()
    for (n, *powers), flags in profiles.items():
        assert sum(powers[:3]) == 2 * n and sum(powers[3:]) == n and flags > 0
    if args.census:
        regenerated = {}
        for n in range(3, 8):
            regenerated.update(census_profiles(n))
        assert regenerated == profiles
    historical = {profile: flags for profile, flags in profiles.items() if profile[0] <= 6}
    assert len(historical) == 20 and sum(historical.values()) == 149829
    assert len(profiles) == 40 and sum(profiles.values()) == 2298843
    print(f"{len(profiles)} profiles, {sum(profiles.values())} flags")
    certify(historical, "8.99961765", "0.4881613", "0.0000015")
    certify(historical, "9.09339130", "0.4972224", "0.0000015", with_floor=True)
    certify(historical, "9.26718929", "0.50718742", "0.0000015", with_floor=True, with_moments=True)
    certify(profiles, "9.33367634", "0.46883388", "0.0000015", with_floor=True, with_moments=True)


if __name__ == "__main__":
    main()
