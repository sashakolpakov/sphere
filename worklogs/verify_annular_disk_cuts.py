"""Validate disk-cut links and relative cones on nonrectangular annular regions."""

from verify_interleaved_two_hub_reset import R
from fan_archive_compression import Certificate, recone_certificate
from slit_boundary_tools import extract
from verify_annular_cut_tree_sectors import annular_index, pure_edge
from verify_paired_block_annular_normalization import repaired_fixture


def check_disk(table, cells, cut, boundary):
    piece, _ = extract(table, cells, cut)
    assert piece.countComponents() == 1
    assert piece.countBoundaryTriangles() == boundary
    # The parameter middle surface has one vertex for each mixed edge.
    mixed = {tet.edge(R.Edge3.edgeNumber[i][j]).index() for tet in piece.tetrahedra()
             for i in (0, 1) for j in (2, 3)}
    faces = piece.size()
    assert len(mixed) - (4 * faces + boundary) // 2 + faces == 1
    for color in (0, 2):
        edges = {pure_edge(tet, color) for tet in piece.tetrahedra()}
        vertices = {tet.vertex(j).index() for tet in piece.tetrahedra()
                    for j in (color, color + 1)}
        assert len(edges) == len(vertices) - 1
        assert all(piece.edge(edge).isBoundary() for edge in edges)
    assert all(v.linkType() == R.Vertex3.Link.Disc for v in piece.vertices())
    assert piece.isBall()
    return piece


def reentrant_grid():
    rows, cols = 7, 8
    red = tuple(i * cols + (j + 1) % cols for i in range(rows) for j in range(cols))
    green = tuple(((i + 1) % rows) * cols + j for i in range(rows) for j in range(cols))
    old, (red_core, blue_core), joint, _ = annular_index(red, green, (1,) * len(red))

    def sequence(axis, opposite, avoid, length):
        word = [pure_edge(emb.simplex(), opposite) for emb in old.edge(axis).embeddings()]
        start = word.index(avoid)
        return (word[start + 1:] + word[:start])[:length]

    reds = sequence(blue_core, 0, red_core, 9)
    blues = sequence(red_core, 2, blue_core, 8)
    tiles = {(r, b) for i, r in enumerate(reds) for j, b in enumerate(blues)
             if not (3 <= i < 6 and j >= 4)}
    cells = {tet.index() for tet in old.tetrahedra()
             if (pure_edge(tet, 0), pure_edge(tet, 2)) in tiles}
    assert len(cells) == 60
    check_disk(old, cells, set(), 42)
    cert = Certificate(cells, set(), [], True, "reentrant disk", 42, 42)
    result, kept = recone_certificate(old, cert)
    assert result.isSphere() and result.size() == old.size() - 60 + 42
    ref = kept[next(iter(joint))]
    cores = {pure_edge(ref, 0), pure_edge(ref, 2)}
    hits = {tet.index() for tet in result.tetrahedra()
            if cores <= {tet.edge(j).index() for j in range(6)}}
    assert hits == {ref.index()}
    return old.size(), result.size()


def curved_neighbourhood():
    red, green, sign = repaired_fixture(return_diagram=True)
    table, _, _, _ = annular_index(red, green, sign)
    mixed = {tet.edge(R.Edge3.edgeNumber[r][b]).index() for tet in table.tetrahedra()
             for r in (0, 1) for b in (2, 3)}
    edge = max((table.edge(i) for i in mixed), key=lambda item: item.degree())
    assert edge.degree() > 4
    cells = {emb.simplex().index() for emb in edge.embeddings()}
    assert len(cells) == edge.degree()
    cut = set()
    for emb in edge.embeddings():
        tet = emb.simplex()
        for k in (0, 1):
            side = emb.vertices()[k]
            other = tet.adjacentTetrahedron(side)
            if other.index() in cells:
                cut.add((tet.index(), side))
    check_disk(table, cells, cut, 2 * edge.degree())
    return edge.degree()


if __name__ == "__main__":
    print("nonrectangular disk cone,", reentrant_grid())
    print("nonflat interior valence,", curved_neighbourhood())
