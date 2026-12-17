"""Exact bipartite one-shore sphere probabilities from an unpurged census.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/count_one_shore_return_probabilities.py 1 2 3 4
"""

import argparse
from collections import Counter
from fractions import Fraction
from math import factorial

from regina import engine as regina


def bipartite(pairing):
    shores = {0: 0}
    queue = [0]
    for tet in queue:
        for facet in range(4):
            other = pairing.dest(tet, facet).simp
            if other in shores:
                if shores[other] == shores[tet]:
                    return False
            else:
                shores[other] = 1 - shores[tet]
                queue.append(other)
    return True


def primal_tree_count(tri):
    vertices = tri.countVertices()
    if vertices == 1:
        return 1
    laplacian = [[0] * (vertices-1) for _ in range(vertices-1)]
    for edge in tri.edges():
        a, b = (edge.vertex(i).index() for i in range(2))
        if a == b:
            continue
        for i in (a, b):
            if i < vertices-1:
                laplacian[i][i] += 1
        if max(a, b) < vertices-1:
            laplacian[a][b] -= 1
            laplacian[b][a] -= 1
    return regina.MatrixInt(laplacian).det().pythonValue()


def census(m):
    size = 2 * m
    counts = Counter()

    def visit_pairing(pairing, automorphisms):
        if not bipartite(pairing):
            return
        counts['pairings'] += 1

        def visit_gluing(perms):
            tri = perms.triangulate()
            counts['manifolds'] += 1
            abelian = tri.homology()
            if abelian.rank() or abelian.torsionRank(2):
                return
            symmetries = len(tri.findAllIsomorphisms(tri))
            roots, remainder = divmod(24 * size, symmetries)
            assert remainder == 0
            counts['binary_roots'] += roots
            counts['binary_roots_with_tree'] += roots * primal_tree_count(tri)
            if not abelian.isTrivial():
                return
            counts['integral_roots'] += roots
            if tri.isSphere():
                counts['spheres'] += 1
                counts['roots'] += roots

        regina.GluingPermSearcher3.findAllPerms(
            pairing, automorphisms, True, True, regina.Flags_CensusPurge(), visit_gluing
        )

    regina.FacetPairing3.findAllPairings(size, regina.BoolSet(False), 0, visit_pairing)
    hits = 12 ** (m-1) * factorial(m-1) * counts['roots']
    total = 3 ** (4*m) * factorial(4*m) // (12 ** m * factorial(m))
    return counts, hits, total, Fraction(hits, total)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('m', type=int, nargs='*', default=[1, 2, 3])
    for m in parser.parse_args().m:
        if m < 1:
            parser.error('m must be positive')
        print(m, *census(m), flush=True)
