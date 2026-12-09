"""Count all unlabelled tetrahedral face pairings, allowing both orientations."""

from argparse import ArgumentParser

from amalgam_counts import counts as amalgam_counts


def tetrahedron_types(length):
    """S4 acting by right translation on the four left S3-cosets."""
    return [
        (1, [(length, 0)] * 4),
        (6, [(length, 1)] * 2 + [(2 * length, 0)]),
        (3, [(2 * length, 0)] * 2),
        (8, [(length, 2), (3 * length, 0)]),
        (6, [(4 * length, 0)]),
    ]


def face_pair_types(length):
    """S3 x C2 acting on the two left S3-cosets."""
    return [
        (1, [(length, 0)] * 2),
        (3, [(length, 1)] * 2),
        (2, [(length, 2)] * 2),
        (4, [(2 * length, 0)]),
        (2, [(2 * length, 2)]),
    ]


def counts(max_tetrahedra):
    return amalgam_counts(
        max_tetrahedra,
        tetra_action=(24, tetrahedron_types),
        face_action=(12, face_pair_types),
        centralizers=(6, 2, 3),
    )


def is_orientable(gluing):
    """Assign opposite face orientations, propagating signs on tetrahedra."""
    from face_pairing_census import parity

    signs = {0: 0}
    pending = [0]
    while pending:
        tet = pending.pop()
        for other, vertex_map in gluing[4*tet:4*tet+4]:
            sign = signs[tet] ^ (1 - parity(vertex_map))
            if other in signs:
                if signs[other] != sign:
                    return False
            else:
                signs[other] = sign
                pending.append(other)
    return True


def direct_counts(n):
    """Enumerate gluings with all six face maps per pair and arbitrary root frame."""
    from face_pairing_census import dual_pairing_reps, gluings, perms, triangulation_code

    classes = {}
    for pairs in dual_pairing_reps(n):
        for gluing in gluings(n, pairs, perms):
            code = triangulation_code(gluing, allow_reflection=True)
            if code not in classes:
                classes[code] = is_orientable(gluing)
    return len(classes), sum(classes.values())


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("max_tetrahedra", nargs="?", type=int, default=7)
    parser.add_argument("--brute-check", action="store_true",
                        help="also enumerate connected pairings at one and two tetrahedra")
    args = parser.parse_args()
    if args.max_tetrahedra < 0:
        parser.error("max_tetrahedra must be nonnegative")
    print("tetrahedra all connected")
    for n, total, connected in counts(args.max_tetrahedra):
        print(n, total, connected)
        if args.brute_check and n <= 2:
            direct, orientable = direct_counts(n)
            assert direct == connected
            print(f"direct check: {direct} classes, {orientable} orientable")

