"""Check the projected partitions after native two-to-three promotion moves."""

import argparse
from collections import Counter
from itertools import combinations

from regina import engine as R


def dual_cuts(table):
    adjacency = [[] for _ in table.tetrahedra()]
    edges = []
    for triangle in table.triangles():
        left, right = (b.simplex().index() for b in triangle.embeddings())
        if left != right:
            e = triangle.index()
            edges.append(e)
            adjacency[left].append((right, e))
            adjacency[right].append((left, e))
    result = {}
    for first, second in combinations(edges, 2):
        shore = {0}
        pending = [0]
        while pending:
            for v, edge in adjacency[pending.pop()]:
                if edge not in (first, second) and v not in shore:
                    shore.add(v)
                    pending.append(v)
        if len(shore) != len(adjacency):
            result[(first, second)] = frozenset(shore)
    return result


def class_count(size, partitions):
    return len({tuple(i in side for side in partitions) for i in range(size)})


def check_sector_witness_ball():
    ball = R.Triangulation3()
    cells = [ball.newTetrahedron() for _ in range(3)]
    for facet in range(4):
        layer = int(facet >= 2)
        cells[layer].join(facet, cells[layer + 1], R.Perm4())
    for index in (2, 5, 0):
        face = ball.triangle(index)
        assert not face.isBoundary()
        assert ball.pachner(face)

    assert ball.isoSig() == "gHLLOabceffabnbg"
    ball = R.Triangulation3.fromIsoSig(ball.isoSig())
    assert ball.isBall() and ball.countVertices() == 4
    assert ball.countBoundaryTriangles() == 4
    edge_to_witness = {1: 0, 2: 1, 3: 4, 7: 8, 9: 10, 10: 12}
    assert {e.index() for e in ball.edges() if e.isBoundary()} == set(edge_to_witness)
    for edge, witness in edge_to_witness.items():
        face = ball.triangle(witness)
        assert not face.isBoundary()
        assert edge in {face.edge(side).index() for side in range(3)}
    internal_edges = [
        tuple(b.simplex().index() for b in face.embeddings())
        for face in ball.triangles() if not face.isBoundary()
    ]
    for size in (1, 2, 3):
        for shore in combinations(range(ball.size()), size):
            assert sum((a in shore) != (b in shore) for a, b in internal_edges) >= 3


def promote(table, counts):
    total = table.size()
    vertices = table.countVertices()
    current = dual_cuts(table)
    initial_classes = class_count(total, current.values())
    while current:
        old_size = table.size()
        old_classes = class_count(old_size, current.values())
        f, _ = next(iter(current))
        face = table.triangle(f)
        ends = {b.simplex().index() for b in face.embeddings()}
        outside = {t.index(): t for t in table.tetrahedra() if t.index() not in ends}
        expected = {side for side in current.values() if len(ends & side) != 1}
        assert table.pachner(face)
        counts["primary"] += 1
        outside_now = {t.index() for t in outside.values()}
        new = set(range(table.size())) - outside_now
        assert len(new) == 3
        first_cuts = dual_cuts(table)
        exceptional = [pair for pair, side in first_cuts.items() if 0 < len(new & side) < 3]
        assert len(exceptional) <= 1
        current = first_cuts
        if exceptional:
            r, s = exceptional[0]
            assert all((r not in pair and s not in pair) or pair == (r, s)
                       for pair in current)
            assert table.pachner(table.triangle(r))
            counts["secondary"] += 1
            current = dual_cuts(table)
        replacement = set(range(table.size())) - {t.index() for t in outside.values()}
        projected = set()
        for side in current.values():
            assert not (replacement & side) or replacement <= side
            old_side = {i for i, tet in outside.items() if tet.index() in side}
            if replacement <= side:
                old_side.update(ends)
            if 0 not in old_side:
                old_side = set(range(old_size)) - old_side
            projected.add(frozenset(old_side))
        assert projected == expected
        assert class_count(table.size(), current.values()) < old_classes
    assert table.size() <= total + 2 * (initial_classes - 1)
    assert table.isSphere() and table.countVertices() == vertices


def census(maximum):
    counts = Counter()

    def pairing(faces, automorphisms):
        def gluing(permutations):
            table = permutations.triangulate()
            if table.isSphere():
                promote(table, counts)
                counts["spheres"] += 1

        R.GluingPermSearcher3.findAllPerms(
            faces, automorphisms, True, True, R.Flags_CensusPurge(), gluing
        )

    for n in range(1, maximum + 1):
        R.FacetPairing3.findAllPairings(n, R.BoolSet(False), 0, pairing)
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=5)
    args = parser.parse_args()
    check_sector_witness_ball()
    result = census(args.through)
    if args.through == 5:
        assert result == {"spheres": 2141, "primary": 5432, "secondary": 798}
    print(dict(result))
