"""Check the marked two-ball substitution in the book of qXS triangle faces."""

from itertools import combinations

from verify_coaxial_class_writes import fill_cycle
from verify_compressed_radial_scar import rotation
from verify_folding_an_embedded_bigon import R, fold_bigon
from verify_sphere_mixed_carrier_publication import mixed_pillow


def outer(page_count, page):
    return 2 * page_count + 2 * page


def page_cells(page_count, page):
    return {2 * page, 2 * page + 1, outer(page_count, page) + 1}


def book(page_count):
    tri = R.Triangulation3()
    cells = tri.newTetrahedra(2 * page_count)
    for i in range(page_count):
        for face in (0, 1, 2):
            cells[2 * i].join(face, cells[2 * i + 1], R.Perm4())
        cells[2 * i + 1].join(3, cells[2 * ((i + 1) % page_count)], R.Perm4())
    for i in range(page_count - 1):
        tetra = tri.tetrahedron(2 * i)
        axis = tetra.edge(0, 1)
        word = rotation(axis)
        site = word.index(tetra.vertex(3).index())
        sentinel = tetra.vertex(2).index()
        left, right = (site - 1) % len(word), (site + 1) % len(word)
        assert word[left] == sentinel == word[right] and left != right
        assert tri.move02(axis, left, right)
    assert tri.size() == 4 * page_count - 2
    return tri


def replace_pages(tri, page_count, donor, recipient):
    assert 0 <= donor < page_count - 1 and 0 <= recipient < page_count - 1
    assert donor != recipient
    start = tri.size()
    first, second = outer(page_count, donor), outer(page_count, recipient)
    mixed_pillow(tri, [(2 * donor + 1, (0, 1, 3, 2)),
                       (2 * recipient + 1, (0, 1, 3, 2))])
    assert sorted(v.linkEulerChar() for v in tri.vertices() if v.linkEulerChar() != 2) == [0, 0]
    fill_cycle(tri, [(first, 1, (0, 2, 3))])
    fill_cycle(tri, [(first + 1, 3, (1, 0, 2)), (second + 1, 2, (1, 3, 0))])
    inner = tri.tetrahedron(first + 1)
    fold_bigon(tri, [(first + 1, 2), (first + 1, 3)],
               inner.vertex(1).index(), inner.vertex(2).index())
    assert tri.size() == start + 16
    return start


def relative_pieces(tri, indices):
    """Retain only face gluings internal to the selected tetrahedra."""
    ordered = sorted(indices)
    rel = R.Triangulation3()
    cells = dict(zip(ordered, rel.newTetrahedra(len(ordered)), strict=True))
    for old, cell in cells.items():
        tetra = tri.tetrahedron(old)
        for face in range(4):
            target = tetra.adjacentTetrahedron(face).index()
            if target in cells and not cell.adjacentTetrahedron(face):
                cell.join(face, cells[target], tetra.adjacentGluing(face))
    result = []
    for component, piece in zip(rel.components(), rel.triangulateComponents(), strict=True):
        assert piece.isValid() and piece.isBall()
        boundary, = piece.boundaryComponents()
        assert boundary.countTriangles() == 2 and boundary.eulerChar() == 2
        ports = []
        vertices, oriented_edges = {}, {}
        original = {ordered[tet.index()] for tet in component.tetrahedra()}
        for old in original:
            tetra = tri.tetrahedron(old)
            for face in range(4):
                peer = tetra.adjacentTetrahedron(face).index()
                if peer not in indices:
                    gluing = tetra.adjacentGluing(face)
                    port = (peer, gluing[face])
                    ports.append(port)
                    # Address boundary flags in the unchanged OUTSIDE tetrahedron.
                    # The two S corners and both orientations of its loop matter.
                    inverse = gluing.inverse()
                    corners = [i for i in range(4) if i != port[1]]
                    for i in corners:
                        vertices[port + (i,)] = cells[old].vertex(inverse[i]).index()
                    for i, j in combinations(corners, 2):
                        u, v = inverse[i], inverse[j]
                        edge = cells[old].edge(u, v)
                        mapping = cells[old].edgeMapping(R.Edge3.edgeNumber[u][v])
                        for a, b, local in ((i, j, u), (j, i, v)):
                            oriented_edges[port + (a, b)] = (edge.index(), local == mapping[0])
        assert len(ports) == 2
        def partitions(flags):
            return {frozenset(k for k, z in flags.items() if z == value)
                    for value in flags.values()}

        result.append((original, set(ports), (partitions(vertices), partitions(oriented_edges))))
    return result


def check_relative_table():
    n, a, b = 5, 0, 2
    tri = book(n)
    before = page_cells(n, a) | page_cells(n, b)
    boundaries = {}
    for cells, ports, marking in relative_pieces(tri, before):
        page = a if cells == page_cells(n, a) else b
        assert cells == page_cells(n, page) and ports == {(outer(n, page), f) for f in (0, 1)}
        boundaries[page] = marking
    start = replace_pages(tri, n, a, b)
    after = relative_pieces(tri, before | set(range(start, tri.size())))
    source_tets = {outer(n, a) + 1} | {start + j for j in (2, 3, 12, 13, 14, 15)}
    all_tets = before | set(range(start, tri.size()))
    assert (source_tets, {(outer(n, a), f) for f in (0, 1)}, boundaries[a]) in after
    assert (all_tets - source_tets, {(outer(n, b), f) for f in (0, 1)}, boundaries[b]) in after
    assert tri.isValid() and tri.isOrientable() and tri.isSphere()
    return sorted(len(cells) for cells, _, _ in after)


def replay(n, jobs):
    tri = book(n)
    witnesses = []
    for donor, recipient in jobs:
        start = replace_pages(tri, n, donor, recipient)
        witnesses.append((start, donor, recipient))
        for interstice, a, b in witnesses:
            edge = tri.tetrahedron(interstice).edge(2, 3)
            actual = {edge.vertex(i).index() for i in (0, 1)}
            expected = {tri.tetrahedron(2 * j).vertex(3).index() for j in (a, b)}
            assert len(actual) == 2 and actual == expected
    assert tri.isValid() and tri.isOrientable() and tri.isClosed() and tri.isSphere()
    return tri


if __name__ == "__main__":
    sizes = check_relative_table()
    first = replay(8, [(0, 3), (1, 6), (2, 5)])
    second = replay(8, [(0, 6), (1, 5), (2, 3)])
    assert first.isoSig() == second.isoSig()
    print(f"Relative balls have {sizes[0]} and {sizes[1]} tetrahedra.")
    print(f"Both three-pair assignments yield the same {first.size()}-tetrahedron sphere.")
