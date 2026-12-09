"""Enumerate one-vertex triangulations of S^3 by their oriented modular links."""
import argparse
from collections import Counter, defaultdict
import json

import regina

from face_pairing_census import canonical_link, enumerate_size, link_perms


# Unlabelled spheres, oriented spheres, rooted spheres, and nonempty link multiplicities.
VERIFIED_CENSUS = {
    1: (1, 2, 12, {2: 1}),
    2: (3, 5, 48, {1: 3, 2: 1}),
    3: (20, 39, 894, {1: 31, 2: 4}),
    4: (128, 248, 9288, {1: 228, 2: 10}),
    5: (1297, 2587, 140392, {1: 2525, 2: 31}),
    6: (13660, 27239, 1882560, {1: 26901, 2: 167, 4: 1}),
}


def link_codes(tri):
    """Return canonical (triangle rotation, side pairing) tables for both orientations."""
    gluings = []
    for tet in tri.tetrahedra():
        for face in range(4):
            across = tet.adjacentGluing(face)
            gluings.append((tet.adjacentTetrahedron(face).index(),
                            tuple(across[i] for i in range(4))))
    rot, flip = link_perms(gluings)
    code = canonical_link(rot, flip)
    mirror = canonical_link([rot[rot[i]] for i in range(len(rot))], flip)
    assert code is not None and mirror is not None
    return code, mirror


def census(n):
    """Return counts of sphere realizations, all manifold realizations per link, and unlabelled triangulations."""
    spheres = defaultdict(list)
    all_links = Counter()
    seen = set()
    unlabelled_manifolds = unlabelled_spheres = 0

    def gluing(perms):
        nonlocal unlabelled_manifolds, unlabelled_spheres
        candidate = perms.triangulate()
        signature = candidate.isoSig()
        assert signature not in seen
        seen.add(signature)
        if candidate.countVertices() != 1:
            return
        assert candidate.isValid() and candidate.isConnected() and candidate.isClosed()
        assert candidate.vertex(0).linkType() == regina.Vertex3.Link.Sphere
        unlabelled_manifolds += 1
        # Make the signs printed in --members reproducible from each signature.
        tri = regina.Triangulation3.fromIsoSig(signature)
        tri.orient()
        assert tri.isOriented()
        codes = link_codes(tri)
        symmetries = tri.findAllIsomorphisms(tri)
        positive = sum(sym.facetPerm(0).sign() == 1 for sym in symmetries)
        if positive == len(symmetries):
            orientations = [(codes[0], '+'), (codes[1], '-')]
        else:
            assert len(symmetries) == 2 * positive and codes[0] == codes[1]
            orientations = [(codes[0], '+')]
        all_links.update(code for code, _ in orientations)
        if tri.isSphere():
            unlabelled_spheres += 1
            assert (12 * n) % positive == 0
            for code, orientation in orientations:
                spheres[code].append((signature, orientation, 12 * n // positive))

    def pairing(faces, autos):
        regina.GluingPermSearcher3.findAllPerms(
            faces, autos, True, True, regina.Flags_CensusPurge(), gluing)

    regina.FacetPairing3.findAllPairings(n, regina.BoolSet(False), 0, pairing)
    return spheres, all_links, unlabelled_manifolds, unlabelled_spheres


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', nargs='*', type=int, default=[1, 2, 3, 4])
    parser.add_argument('--members', action='store_true',
                        help='also print each nonempty sphere fibre as a JSON record')
    parser.add_argument('--check-direct', action='store_true',
                        help='at sizes up to three, compare every full manifold fibre '
                             'with the independent face-pairing census')
    args = parser.parse_args()
    for n in args.n:
        spheres, all_links, unlabelled_manifolds, unlabelled_spheres = census(n)
        if args.check_direct and n <= 3:
            assert dict(enumerate_size(n)) == dict(all_links)
        histogram = Counter(len(members) for members in spheres.values())
        num_oriented = sum(len(members) for members in spheres.values())
        num_rooted = sum(roots for members in spheres.values() for _, _, roots in members)
        if n in VERIFIED_CENSUS:
            assert (unlabelled_spheres, num_oriented, num_rooted, histogram) == VERIFIED_CENSUS[n]
        if n == 6:
            quadruple, = (members for members in spheres.values() if len(members) == 4)
            expected_members = [(signature, sign, 72)
                                for signature in ('gLALQcbbfeefiiclbgj', 'gLALQcbbfeefiiclbgw')
                                for sign in ('+', '-')]
            assert sorted(quadruple) == sorted(expected_members)
            print('  Six-tetrahedron quadruple sphere fibre:', sorted(quadruple))
        print(f'N={n} one-vertex manifolds: {unlabelled_manifolds} unlabelled, '
              f'{sum(all_links.values())} oriented, {len(all_links)} oriented links')
        print(f'  spheres: {unlabelled_spheres} unlabelled, {num_oriented} oriented, '
              f'{num_rooted} rooted, {len(spheres)} oriented links; '
              f'nonempty fibre histogram {dict(sorted(histogram.items()))}')
        if args.members:
            for code, members in sorted(spheres.items()):
                print(json.dumps({'N': n, 'link': code, 'members': sorted(members)}))


if __name__ == '__main__':
    main()
