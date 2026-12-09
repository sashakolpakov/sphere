"""Count closed orientable triangulations by vertices, automorphisms and flag orbits.

Requires Regina's Python package. A coherent tetrahedral orientation makes the
sign of the local permutation at tetrahedron zero the global orientation sign.
Each output row is a vertex count, or the sum over all vertex counts.
automorphism_sizes[s] counts oriented classes with |Aut+| = s. cyclic[ell]
and reversing[ell] sum (24*n/|Aut|) times the number of automorphisms of order
ell and the indicated sign, over orientation-forgotten triangulations. Summing
each column over ell and dividing by 12*n gives respectively the oriented and
self-mirror class counts. The identity contribution equals the rooted count.
With --vertex-pointed, the additional cyclic and reversing columns weight each
element by the number of global vertices it fixes.
"""
import argparse
from collections import Counter, defaultdict
import json

import regina


# Burton, "Detecting genus in vertex links", Theorem 7, Table 2.
BURTON = (0, 4, 16, 76, 532, 4807, 52946, 658474, 8802955, 123603770, 1792348876)


def flag_order(symmetry):
    """The orbit length of one completely ordered tetrahedron."""
    tetrahedron = symmetry.simpImage(0)
    permutation = symmetry.facetPerm(0)
    cycle_length = 1
    while tetrahedron:
        permutation = symmetry.facetPerm(tetrahedron) * permutation
        tetrahedron = symmetry.simpImage(tetrahedron)
        cycle_length += 1
    return cycle_length * permutation.order()


def row(vertex_pointed):
    counts = dict(unoriented=0, self_mirror=0, oriented=0, rooted=0,
                automorphism_sizes=Counter(), cyclic=Counter(), reversing=Counter())
    if vertex_pointed:
        counts.update(pointed_cyclic=Counter(), pointed_reversing=Counter())
    return counts


def census(n, vertex_pointed=False):
    by_vertices = defaultdict(lambda: row(vertex_pointed))
    duals = 0

    def gluing(perms):
        tri = perms.triangulate()
        assert tri.isValid() and tri.isConnected() and tri.isClosed()
        tri.orient()
        assert tri.isOriented()
        symmetries = tri.findAllIsomorphisms(tri)
        orders = Counter()
        fixed_counts = Counter()
        if vertex_pointed:
            corner_vertices = [[tet.vertex(i).index() for i in range(4)]
                               for tet in tri.tetrahedra()]
            representative = {}
            for tet, corners in enumerate(corner_vertices):
                for local, vertex in enumerate(corners):
                    representative.setdefault(vertex, (tet, local))
        preserving = 0
        for symmetry in symmetries:
            sign = symmetry.facetPerm(0).sign()
            ell = flag_order(symmetry)
            orders[sign, ell] += 1
            if vertex_pointed:
                fixed = sum(corner_vertices[symmetry.simpImage(tet)][symmetry.facetPerm(tet)[i]] == v
                            for v, (tet, i) in representative.items())
                fixed_counts[sign, ell] += fixed
            preserving += int(sign == 1)
        assert preserving and 12 * n % preserving == 0
        total = len(symmetries)
        orientations = 2 * preserving // total
        assert orientations in (1, 2) and orientations * total == 2 * preserving
        flag_orbits = 24 * n // total
        assert flag_orbits * total == 24 * n
        counts = by_vertices[tri.countVertices()]
        counts['unoriented'] += 1
        counts['self_mirror'] += int(orientations == 1)
        counts['oriented'] += orientations
        counts['rooted'] += flag_orbits
        counts['automorphism_sizes'][preserving] += orientations
        for (sign, ell), multiplicity in orders.items():
            counts['cyclic' if sign == 1 else 'reversing'][ell] += flag_orbits * multiplicity
        for (sign, ell), fixed in fixed_counts.items():
            counts['pointed_cyclic' if sign == 1 else 'pointed_reversing'][ell] += flag_orbits * fixed

    def pairing(faces, autos):
        nonlocal duals
        duals += 1
        regina.GluingPermSearcher3.findAllPerms(
            faces, autos, True, True, regina.Flags_CensusPurge(), gluing)

    regina.FacetPairing3.findAllPairings(n, regina.BoolSet(False), 0, pairing)
    if vertex_pointed:
        for v, counts in by_vertices.items():
            assert counts['pointed_cyclic'][1] == v * counts['rooted']
    totals = row(vertex_pointed)
    for counts in by_vertices.values():
        for key, value in counts.items():
            totals[key] += value
    if n < len(BURTON):
        assert totals['unoriented'] == BURTON[n]
    for counts in [*by_vertices.values(), totals]:
        assert sum(counts['automorphism_sizes'].values()) == counts['oriented']
        assert counts['cyclic'][1] == counts['rooted']
        assert sum(counts['cyclic'].values()) == 12 * n * counts['oriented']
        assert sum(counts['reversing'].values()) == 12 * n * counts['self_mirror']
        assert counts['oriented'] + counts['self_mirror'] == 2 * counts['unoriented']
        if vertex_pointed:
            for column, name in [('pointed_cyclic', 'pointed_oriented'),
                                 ('pointed_reversing', 'pointed_self_mirror')]:
                numerator = sum(counts[column].values())
                assert numerator % (12 * n) == 0
                counts[name] = numerator // (12 * n)
            both = counts['pointed_oriented'] + counts['pointed_self_mirror']
            assert both % 2 == 0
            counts['pointed_unoriented'] = both // 2
    return dict(tetrahedra=n, face_pairings=duals, by_vertices=dict(sorted(by_vertices.items())),
                totals=totals)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', type=int, nargs='*', default=[5, 6])
    parser.add_argument('--vertex-pointed', action='store_true',
                        help='also retain one distinguished global vertex')
    args = parser.parse_args()
    for n in args.n:
        print(json.dumps(census(n, args.vertex_pointed)), flush=True)
