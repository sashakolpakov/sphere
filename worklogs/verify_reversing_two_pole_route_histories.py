"""Recover all older triangle flags by peeling cone cells in reverse source order."""

from argparse import ArgumentParser
from collections import defaultdict
from random import Random

from verify_matching_writes_along_two_face_bridges import (
    R, bridge_graph, cap, point, private_lens, shortest_routes, stock, switch,
)


def facet_key(tri, cell, facet):
    tet = tri.tetrahedron(cell)
    other = tet.adjacentTetrahedron(facet)
    return tuple(sorted(((cell, facet), (other.index(), tet.adjacentGluing(facet)[facet]))))


def face_table(tri):
    return [
        tuple((tet.adjacentTetrahedron(k).index(), tet.adjacentGluing(k).permCode2())
              for k in range(4))
        for tet in tri.tetrahedra()
    ]


def source_order(tri, marked, first):
    names = {point(tri, *r) for r in marked}
    adjacency = defaultdict(list)
    for edge in tri.edges():
        a, b = (edge.vertex(j).index() for j in (0, 1))
        if a in names and b in names:
            adjacency[a].append(b)
            adjacency[b].append(a)
    result = {}
    pos, previous = point(tri, *first), None
    while pos is not None:
        assert pos not in result
        result[pos] = len(result)
        options = [v for v in adjacency[pos] if v != previous]
        assert len(options) <= 1
        previous, pos = pos, (options[0] if options else None)
    assert len(result) == len(names)
    return result


def latest_receipt(tri, marks, sources, first):
    order = source_order(tri, sources, first)
    births = {point(tri, cell, tip) for cell, (tip, _, _) in marks.items()}
    named = {}
    for edge in tri.edges():
        pair = [edge.vertex(j).index() for j in (0, 1)]
        for centre, neighbour in [pair, pair[::-1]]:
            if centre in births and neighbour in order:
                assert centre not in named or named[centre] == order[neighbour]
                named[centre] = order[neighbour]
    assert set(named) == births
    return max(named, key=named.get)


def peel(tri, marks, sources, first):
    centre = latest_receipt(tri, marks, sources, first)
    cells = {j for j, (tip, _, _) in marks.items() if point(tri, j, tip) == centre}
    exterior, bridge_flags = [], set()
    for j in sorted(cells):
        tip, active, bridge = marks[j]
        tet = tri.tetrahedron(j)
        other = tet.adjacentTetrahedron(active)
        k = other.index()
        assert k != j and k in cells
        other_tip, other_active, other_bridge = marks[k]
        assert tet.adjacentGluing(active)[active] == other_active and bridge == other_bridge
        if k < j:
            continue

        a, b = tet.adjacentTetrahedron(tip), other.adjacentTetrahedron(other_tip)
        if a.index() in cells:
            assert a.index() == k and b.index() == j and not bridge
            continue
        assert b.index() not in cells
        fa, fb = tet.adjacentGluing(tip)[tip], other.adjacentGluing(other_tip)[other_tip]
        lookup = {b.vertex(h).index(): h for h in range(4) if h != fb}
        perm = [fb if h == fa else lookup[a.vertex(h).index()] for h in range(4)]
        assert sorted(perm) == list(range(4))
        exterior.append((a.index(), fa, b.index(), fb, perm))
        if bridge:
            bridge_flags.add(tuple(sorted(((a.index(), fa), (b.index(), fb)))))

    # This implementation keeps persistent test-cell numbers. Forward writes
    # append their cells, so a whole reverse write deletes a terminal interval.
    # The identification of the cells and the recovered gluings above uses
    # only their marked corners and actual face pairings.
    assert cells == set(range(tri.size() - len(cells), tri.size()))
    for j in sorted(cells, reverse=True):
        tri.removeTetrahedronAt(j)
        del marks[j]
    for a, fa, b, fb, perm in exterior:
        assert tri.tetrahedron(a).adjacentTetrahedron(fa) is None
        assert tri.tetrahedron(b).adjacentTetrahedron(fb) is None
        tri.tetrahedron(a).join(fa, tri.tetrahedron(b), R.Perm4(*perm))
    return bridge_flags


def verify(width, seed, alternate):
    tri, poles, z, u, ports, stations = stock(width)
    perm = list(range(width))
    Random(seed).shuffle(perm)
    receipts, comparisons, marks = [], [], {}
    for i, target in enumerate(perm):
        active, passive = (z, u) if alternate and i % 2 else (u, z)
        graph = bridge_graph(tri, active, passive, [cell for cell, _ in receipts])
        (a, aa), (b, bb) = [
            private_lens(tri, poles[h], active, passive, stations[h][v], ports[h][v])
            for h, v in enumerate((i, target))
        ]
        route = next(shortest_routes(graph, aa, bb))
        bridges = [f for hop in route for f in hop]
        comparisons.append((face_table(tri), {facet_key(tri, c, f) for c, f, _ in bridges}))
        shores = cap(tri, [*a, *b, *bridges])
        for row in (2, 5):
            switch(tri, shores[row])
        receipts.append((shores[0][0], 3))
        for irow, row in enumerate(shores):
            for j in row:
                marks[j] = (3, 2, irow >= 6)
    totals = [len(bridges) // 2 for _, bridges in comparisons]
    size = tri.size()
    for old, expected in reversed(comparisons):
        assert peel(tri, marks, set(stations[0]), stations[0][0]) == expected
        assert face_table(tri) == old
    assert not marks
    return size, totals


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('width', type=int, nargs='?', default=8)
    parser.add_argument('--seed', type=int, default=23)
    args = parser.parse_args()
    for alternate in (False, True):
        size, hops = verify(args.width, args.seed, alternate)
        print(f'Recovered every face pairing and route triangle from {size} cells, hop counts {hops}.')
