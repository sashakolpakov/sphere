"""Trace initial face pairings and paired station facets in a finished sphere."""

from argparse import ArgumentParser
from collections import defaultdict
from random import Random

from verify_matching_writes_along_two_face_bridges import R, private_lens, stage, stock
from verify_reversing_two_pole_route_histories import face_table


def trace_stock(tri, marks):
    """Return the face table and read incidences using only marked cell roles."""
    rows = {}
    readings = defaultdict(set)
    for tet in tri.tetrahedra():
        if tet.index() in marks:
            continue
        row = []
        for facet in range(4):
            current, outgoing = tet, facet
            composed = R.Perm4()
            seen = set()
            while True:
                gluing = current.adjacentGluing(outgoing)
                current = current.adjacentTetrahedron(outgoing)
                incoming = gluing[outgoing]
                composed = gluing * composed
                if current.index() not in marks:
                    break
                entry = current.index(), incoming
                assert entry not in seen
                seen.add(entry)
                tip, active, read = marks[current.index()]
                assert incoming in (tip, active)
                if read:
                    readings[current.vertex(tip).index()].add((tet.index(), facet))
                turn = R.Perm4(tip, active)
                outgoing = turn[incoming]
                composed = turn * composed
            row.append((current.index(), composed.permCode2()))
        rows[tet.index()] = tuple(row)
    return rows, readings


def insert_pillow(tri, cell, facet, active):
    """Insert a triangular pillow with unchanged boundary registration."""
    assert facet != active
    tet = tri.tetrahedron(cell)
    other = tet.adjacentTetrahedron(facet)
    old = tet.adjacentGluing(facet)
    tet.unjoin(facet)
    first, second = tri.newTetrahedra(2)
    for f in range(4):
        if f != facet:
            first.join(f, second, R.Perm4())
    tet.join(facet, first, R.Perm4())
    second.join(facet, other, old)
    return {new.index(): (facet, active, False) for new in (first, second)}


def verify(width, seed):
    tri, poles, z, u, ports, stations = stock(width)
    original = dict(enumerate(face_table(tri)))
    rng = Random(seed)
    sources, targets = list(range(width)), list(range(width))
    rng.shuffle(sources)
    rng.shuffle(targets)
    marks, centres, expected = {}, [], []
    for i, j in zip(sources, targets):
        active, passive = (u, z) if rng.randrange(2) else (z, u)
        pair = [(poles[h], stations[h][w], ports[h][w]) for h, w in enumerate((i, j))]
        picked = set()
        for pole, station, port in pair:
            lens, _ = private_lens(tri, pole, active, passive, station, port)
            # Both incident flags of this unswitched virgin facet are stock.
            cell, facet, _ = lens[0]
            dst, code = original[cell][facet]
            perm = R.Perm4.fromPermCode2(code)
            picked.update(((cell, facet), (dst, perm[facet])))
        expected.append(frozenset(picked))
        begin = tri.size()
        tri, _, centre, _ = stage(tri, active, passive, pair, centres)
        centres.append(centre)
        for cell in range(begin, tri.size()):
            row = (cell - begin) // 2
            marks[cell] = 3, 2, row in (0, 3)

    # Repeatedly cut an old channel segment and its internal mate. This
    # replaces face pairings that the first write itself had introduced.
    first, face = next(iter(expected[0]))
    for k in range(13):
        cap = (first if k % 2 == 0 else tri.size() - 1)
        facet = (face if k % 2 == 0 else marks[cap][1])
        marks.update(insert_pillow(tri, cap, facet, (facet + 1) % 4))

    assert tri.isValid() and tri.isSphere()
    rows, reads = trace_stock(tri, marks)
    assert rows == original
    assert len(reads) == len(expected)
    assert {frozenset(v) for v in reads.values()} == set(expected)
    return tri.size(), len(original)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('width', nargs='?', type=int, default=8)
    parser.add_argument('--seed', type=int, default=2026)
    args = parser.parse_args()
    size, original = verify(args.width, args.seed)
    print(f'Read all {4*original} original facet maps and {args.width} station pairs in {size} tetrahedra.')
