"""Check full-group manifold counts directly, allowing all six maps on a face."""
from collections import Counter
import sys

from face_pairing_census import dual_pairing_reps, gluings, perms, triangulation_code
from two_tet_check import tetrahedron_orientations, topology


def census(n):
    seen = set()
    counts = Counter()
    for face_pairs in dual_pairing_reps(n):
        for gluing in gluings(n, face_pairs, perms):
            vertices = topology(gluing)
            if vertices is None:
                continue
            code = triangulation_code(gluing, allow_reflection=True)
            if code in seen:
                continue
            seen.add(code)
            counts[tetrahedron_orientations(gluing), len(set(vertices))] += 1
    return counts


if __name__ == "__main__":
    for n in map(int, sys.argv[1:] or ["1", "2", "3"]):
        counts = census(n)
        print(n, sum(counts.values()), sorted(counts.items()), flush=True)
