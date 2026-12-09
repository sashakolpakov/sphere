"""Check complete modular link profiles against an independent Regina census."""
import argparse
from collections import Counter
from pathlib import Path
import subprocess

import regina

from face_pairing_census import canonical_link, link_perms
from marked_cosets import orbit_list
from schreier_regina_check import flag_order


def encode_profile(rot, side):
    codes = []
    for orbit in orbit_list(rot, side):
        number = {f: i for i, f in enumerate(orbit)}
        codes.append(canonical_link([number[rot[x]] for x in orbit],
                                    [number[side[x]] for x in orbit]))
    return bytes(x for code in sorted(codes) for x in (len(code)//2, *code)).hex()


def from_regina(n):
    expected = Counter()
    reflected = Counter()

    def add_class(permutations):
        tri = permutations.triangulate()
        tri.orient()
        gluings = []
        for tet in tri.tetrahedra():
            for face in range(4):
                across = tet.adjacentGluing(face)
                gluings.append((tet.adjacentTetrahedron(face).index(),
                                tuple(across[i] for i in range(4))))
        rot, side = link_perms(gluings)
        symmetries = tri.findAllIsomorphisms(tri)
        preserving = [s for s in symmetries if s.facetPerm(0).sign() == 1]
        reversing = [s for s in symmetries if s.facetPerm(0).sign() == -1]
        weight, remainder = divmod(12*n, len(preserving))
        assert not remainder
        orders = Counter(map(flag_order, preserving))
        profiles = [encode_profile(rot, side)]
        if len(preserving) == len(symmetries):
            profiles.append(encode_profile([rot[rot[x]] for x in range(len(rot))], side))
        for profile in profiles:
            for order, multiplicity in orders.items():
                expected[order, tri.countVertices(), profile] += weight * multiplicity
        for order, multiplicity in Counter(map(flag_order, reversing)).items():
            reflected[order, tri.countVertices(), profiles[0]] += weight * multiplicity

    def add_pairing(faces, automorphisms):
        regina.GluingPermSearcher3.findAllPerms(
            faces, automorphisms, True, True, regina.Flags_CensusPurge(), add_class)

    regina.FacetPairing3.findAllPairings(n, regina.BoolSet(False), 0, add_pairing)
    return expected, reflected


def from_cyclic(executable, n, reversing=False):
    counts = Counter()
    arguments = (["--reflections"],) if reversing else (["1"], [])
    for argument in arguments:
        stdout = subprocess.check_output(
            [executable, str(n), *argument, "--link-profiles"], text=True)
        for line in stdout.splitlines()[1:]:
            order, vertices, value, profile = line.split()
            key = int(order), int(vertices), profile
            assert key not in counts
            counts[key] = int(value)
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path)
    parser.add_argument("sizes", type=int, nargs="*", default=[1, 2, 3, 4, 5])
    args = parser.parse_args()
    executable = str(args.executable.resolve())
    for n in args.sizes:
        expected, reflected = from_regina(n)
        actual = from_cyclic(executable, n)
        assert expected == actual, (n, len(expected), len(actual))
        reversing = from_cyclic(executable, n, reversing=True)
        assert reflected == reversing, (n, len(reflected), len(reversing))
        totals = Counter()
        for (order, vertices, profile), numerator in actual.items():
            totals[vertices, profile] += numerator
        assert all(c % (12*n) == 0 for c in totals.values())
        print(n, "tetrahedra:", len(totals), "different complete link profiles,",
              len(actual), "nonzero profile/order cells,",
              sum(totals.values())//(12*n), "oriented classes,",
              len(reversing), "reversing profile/order cells", flush=True)
