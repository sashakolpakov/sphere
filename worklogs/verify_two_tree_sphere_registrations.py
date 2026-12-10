"""Exhaust the full-cycle two-tree equations and compare their groups with Regina.

Run with Regina on the Python path, for example
    PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_two_tree_sphere_registrations.py

Add --census to count conjugacy classes and unmarked tetrahedral isomorphism types through degree nine.
"""

import argparse
from itertools import permutations

from verify_alternating_johansson_pairs import compose, cycles, inverse
from verify_johansson_cube_fillings import cubical_filling, regina
from verify_johansson_partial_matching_lifts import lifted_tables


def exhaustive_registrations(u):
    """Compare the defining conjugations with the two proposed tree equations."""
    tables = list(permutations(range(len(u))))
    back = inverse(u)
    plane = {
        a for a in tables if len(cycles(a)) + len(cycles(compose(u, a))) == len(u) + 1
    }
    direct, recovered = {}, {}
    for y in tables:
        y_back = inverse(y)
        z = compose(back, compose(y, u))
        c = compose(y, compose(z, y_back))
        e = compose(inverse(z), compose(y, z))
        if c in plane:
            assert e in plane
            direct[y] = c, e
        # Independently pick a second plane tree. W = uE and uC must
        # be conjugate by the proposed rotation registration y.
        for candidate_e in plane:
            w = compose(u, candidate_e)
            candidate_c = compose(back, compose(y, compose(w, y_back)))
            if candidate_c not in plane:
                continue
            if compose(y, compose(candidate_c, y)) != compose(
                candidate_c, compose(y, candidate_e)
            ):
                continue
            assert y not in recovered
            recovered[y] = candidate_c, candidate_e
    assert direct == recovered
    return recovered


def presentation(generators, relators):
    group = regina.GroupPresentation(generators)
    for letters in relators:
        relation = regina.GroupExpression()
        for value in letters:
            relation.addTermLast(abs(value) - 1, 1 if value > 0 else -1)
        group.addRelation(relation)
    return group


def tree_group(u, y, c, e):
    rows = cycles(compose(u, e))
    label = {s: i for i, row in enumerate(rows, 1) for s in row}
    words = [(label[s], label[c[y[s]]], -label[e[s]]) for s in range(len(y))]
    return presentation(len(rows), words)


def schreier_group(u, y):
    """Rewrite all C and E steps directly after killing the full u-cycle."""
    z = compose(inverse(u), compose(y, u))
    y_back, z_back = inverse(y), inverse(z)
    words = []
    for s in range(len(y)):
        # C = y z y^-1. Traverse from right to left. A positive
        # z-step at q has the same label as the y-step out of u(q).
        q = y_back[s]
        words.append((-(q + 1), u[q] + 1, z[q] + 1))
        # E = z^-1 y z. The inverse final step uses its destination.
        end = z_back[y[z[s]]]
        words.append((u[s] + 1, z[s] + 1, -(u[end] + 1)))
    return presentation(len(y), words)


def decision(group):
    group.simplify()
    if group.countGenerators() == 0:
        return True
    if not group.abelianisation().isTrivial():
        return False
    # A proper finite-index subgroup also certifies a nontrivial group.
    # This catches the degree-five example with trivial abelianisation.
    if any(group.enumerateCovers(index) for index in (2, 3, 4, 5)):
        return False
    return None


def full_cycle_census():
    """Count plane actions, conjugacy classes of sphere actions and unmarked spheres."""
    print("degree  plane_y  sphere_y  sphere_orbits  unmarked_spheres", flush=True)
    for degree in range(1, 10):
        u = tuple(range(1, degree)) + (0,)
        u_back = inverse(u)
        named_plane = named_spheres = sphere_orbits = 0
        signatures = set()
        seen = set()
        for y in permutations(range(degree)):
            # C is conjugate to y, so its cycle count is already known.
            z = compose(u_back, compose(y, u))
            c = compose(y, compose(z, inverse(y)))
            if len(cycles(y)) + len(cycles(compose(c, u))) != degree + 1:
                continue
            named_plane += 1
            if y in seen:
                continue
            orbit = {
                tuple((y[(i + shift) % degree] - shift) % degree for i in range(degree))
                for shift in range(degree)
            }
            assert not seen.intersection(orbit)
            seen.update(orbit)
            x = compose(u, inverse(y))
            native = cubical_filling(*lifted_tables(x, y))
            assert (
                native.size() == 24 * degree
                and native.isValid()
                and native.isConnected()
            )
            if native.isSphere():
                named_spheres += len(orbit)
                sphere_orbits += 1
                signatures.add(native.isoSig())
        assert len(seen) == named_plane
        print(
            degree,
            named_plane,
            named_spheres,
            sphere_orbits,
            len(signatures),
            flush=True,
        )


def main():
    for degree in range(1, 7):
        u = tuple(range(1, degree)) + (0,)
        registrations = exhaustive_registrations(u)
        spheres = inconclusive = 0
        for y, (c, e) in registrations.items():
            tree = tree_group(u, y, c, e)
            schreier = schreier_group(u, y)
            x = compose(u, inverse(y))
            native = cubical_filling(*lifted_tables(x, y))
            assert native.isValid() and native.isOrientable() and native.isConnected()
            assert native.size() == 24 * degree
            assert (
                tree.abelianisation() == schreier.abelianisation() == native.homology()
            )
            sphere = native.isSphere()
            spheres += sphere
            answers = [decision(group) for group in (tree, schreier)]
            assert all(answer == sphere for answer in answers if answer is not None)
            inconclusive += any(answer is None for answer in answers)
        print(
            f"degree {degree}, {len(registrations)} planar registrations, "
            f"{spheres} native spheres, {inconclusive} inconclusive group comparisons"
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--census",
        action="store_true",
        help="count full-cycle actions and unmarked spheres through degree nine",
    )
    if parser.parse_args().census:
        full_cycle_census()
    else:
        main()
