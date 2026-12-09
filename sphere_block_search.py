"""Count marked cut-open one-vertex sphere triangulations by their full oriented link."""
import argparse
from collections import Counter
from itertools import combinations

import regina

from face_pairing_census import even
from sphere_link_chain import chain, link


EXPECTED = {
    1: {1: 6},
    2: {1: 12},
    3: {1: 138},
    4: {1: 1158, 2: 12},
    5: {1: 13404, 2: 60},
    6: {1: 157692, 2: 816},
}

SIX_TETRAHEDRON_FIBRE = {'gLALQcbbfeefiiclbgj', 'gLALQcbbfeefiiclbgw'}


def rooted_link(rotation, crossing, marks):
    """Canonical labelled traversal plus positions of all three marked source germs."""
    order = [marks[0]]
    labels = [-1] * len(rotation)
    labels[marks[0]] = 0
    code = []
    for dart in order:
        for other in (rotation[dart], crossing[dart]):
            if labels[other] == -1:
                labels[other] = len(order)
                order.append(other)
            code.append(labels[other])
    assert len(order) == len(rotation)
    # Bytes keep the six-tetrahedron census compact. Larger inputs use integer tuples.
    packed = bytes(code) if len(order) <= 256 else tuple(code)
    return packed, tuple(labels[dart] for dart in marks[1:])


def boundary_record(ball, ordered_faces):
    """All identifications of the six vertex and six directed edge occurrences."""
    vertex_ids = {}
    edge_ids = {}
    records = []
    for tetrahedron, corners in ordered_faces:
        tet = ball.tetrahedron(tetrahedron)
        vertices = tuple(vertex_ids.setdefault(tet.vertex(v).index(), len(vertex_ids))
                         for v in corners)
        edges = []
        for start, end in combinations(corners, 2):
            local = regina.Edge3.edgeNumber[start][end]
            forward = tet.edgeMapping(local)[0] == start
            number, direction = edge_ids.setdefault(tet.edge(local).index(),
                                                    (len(edge_ids) + 1, forward))
            edges.append(number if direction == forward else -number)
        records.append((vertices, tuple(edges)))
    return tuple(records)


def marked_sites(tri):
    rotation, crossing = link(tri)
    symmetries = [iso for iso in tri.findAllIsomorphisms(tri) if iso.facetPerm(0).sign() == 1]
    darts = {(tet, vertex, face): i for i, (tet, vertex, face) in enumerate(
        (tet, vertex, face) for tet in range(tri.size()) for vertex in range(4)
        for face in range(4) if face != vertex)}
    seen = set()
    for source in range(tri.size()):
        tet = tri.tetrahedron(source)
        for face in range(4):
            target = tet.adjacentTetrahedron(face).index()
            glue = tet.adjacentGluing(face)
            ball = regina.Triangulation3(tri)
            ball.tetrahedron(source).unjoin(face)
            if ball.countVertices() != 3 or not ball.isValid() or not ball.isBall():
                continue
            for frame in even:
                if frame[3] != face or (source, frame) in seen:
                    continue
                for iso in symmetries:
                    perm = iso.facetPerm(source)
                    seen.add((iso.simpImage(source), tuple(perm[v] for v in frame)))
                corners = frame[:3]
                ports = ((source, corners), (target, tuple(glue[v] for v in corners)))
                record = boundary_record(ball, ports)
                marks = [darts[source, v, face] for v in corners]
                yield rooted_link(rotation, crossing, marks), record


def inventory(n):
    counts = Counter()
    four_member_counts = Counter()
    def gluing(perms):
        tri = perms.triangulate()
        if tri.countVertices() != 1 or not tri.isSphere():
            return
        tri.orient()
        reversible = any(iso.facetPerm(0).sign() == -1 for iso in tri.findAllIsomorphisms(tri))
        in_four = n == 6 and tri.isoSig() in SIX_TETRAHEDRON_FIBRE
        for reflected in ([False] if reversible else [False, True]):
            if reflected:
                tri.reflect()
            for key in marked_sites(tri):
                counts[key] += 1
                if in_four:
                    four_member_counts[key] += 1

    def pairings(pair, autos):
        regina.GluingPermSearcher3.findAllPerms(
            pair, autos, True, True, regina.Flags_CensusPurge(), gluing)

    regina.FacetPairing3.findAllPairings(n, regina.BoolSet(False), 0, pairings)
    return Counter(counts.values()), Counter(four_member_counts.values())


def chain_completions(k):
    """Use the completion SAT solver on the full link of the all-zero chain."""
    from link_completion_sat import count
    from math import gcd

    rotation, crossing = link(chain((0,) * k))
    order = []
    for first in range(0, len(rotation), 3):
        order.extend((first, rotation[first], rotation[rotation[first]]))
    assert sorted(order) == list(range(len(order)))
    labels = {dart: index for index, dart in enumerate(order)}
    side_pairing = tuple(labels[crossing[dart]] for dart in order)
    fixed_darts, oriented = count(side_pairing)
    necklaces = sum(2**gcd(k, i) for i in range(k)) // k
    if k <= 6:
        assert fixed_darts == 2**k and oriented == necklaces
    return fixed_darts, oriented


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sizes', type=int, nargs='*')
    parser.add_argument('--chains', type=int, help='also count every tetrahedral completion of '
                        'the prescribed binary-chain links through this number of blocks')
    args = parser.parse_args()
    sizes = args.sizes or ([] if args.chains else list(EXPECTED))
    for size in sizes:
        histogram, special = inventory(size)
        if size in EXPECTED:
            assert histogram == EXPECTED[size], histogram
        print(f'{size} tetrahedra: {dict(sorted(histogram.items()))}', flush=True)
        if size == 6:
            assert special == {2: 24}, special
            print(f'  Four-member closed sphere fibre after marking: {dict(special)}')
    for k in range(1, (args.chains or 0) + 1):
        fixed, oriented = chain_completions(k)
        print(f'{k} binary blocks: {fixed} realizations on the labelled link and {oriented} oriented isomorphism classes',
              flush=True)
