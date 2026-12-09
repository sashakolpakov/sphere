"""Audit reconing old filling cells without losing the owner identifications."""
from verify_crossing_owner_resets import second_reset, marked_cycles, insert_cycle_fan
from verify_closed_seed_pair_cleanup import named_edge
from slit_boundary_tools import extract, boundary, sphere_boundary, reassemble

def check():
    tri, seeds, source, ids = second_reset(20, (0, 13), (2, 16), track_native=True)
    old = insert_cycle_fan(tri, next(marked_cycles(tri, ids)))
    live = {t.index() for cells, names in seeds.values() for t in cells.values()}
    archive = {t.index() for t in old.tetrahedra() if not t.description() and t.index() not in live}
    block, cells = extract(old, archive, set())
    damaged = {index for index, t in cells.items() if not t.component().isValid()}
    assert len(archive) == 48 and len(damaged) == 26
    labels = {t.index(): [str(t.vertex(k).index()) for k in range(4)] for t in old.tetrahedra()}

    def replace(cut):
        piece, mapping = extract(old, damaged, cut)
        faces, edges, rails = boundary(piece, mapping, labels)
        surface = sphere_boundary(faces, edges, rails, 0)
        assert surface.countComponents() == 1 and surface.eulerChar() == 2
        result, kept, cones = reassemble(old, mapping, faces, surface)
        assert result.isValid() and result.isClosed() and result.isOrientable()
        assert all(c.isSphere() for c in result.triangulateComponents())
        readings = {q: kept[t.index()].vertex(k).index() for q, (t, k) in source.items()}
        return piece, result, kept, readings

    piece, normalized, kept, readings = replace(set())
    invalid = [v for v in piece.vertices() if not v.isValid()]
    assert len(invalid) == 1
    assert invalid[0].buildLink().eulerChar() == 0
    assert invalid[0].buildLink().countBoundaryComponents() == 2
    assert normalized.size() == old.size() - 2
    assert readings[0] != readings[13] and readings[2] == readings[16]
    assert len(set(readings.values())) == 19

    solutions = []
    for index in sorted(damaged):
        tet = old.tetrahedron(index)
        for facet in range(4):
            mate = tet.adjacentTetrahedron(facet)
            other_facet = tet.adjacentGluing(facet)[facet]
            if mate.index() not in damaged or (index, facet) >= (mate.index(), other_facet):
                continue
            cut = {(index, facet), (mate.index(), other_facet)}
            piece, _ = extract(old, damaged, cut)
            if not piece.isBall():
                continue
            piece, filled, kept, readings = replace(cut)
            assert piece.countBoundaryTriangles() == 26 and filled.size() == old.size()
            assert readings[0] == readings[13] and readings[2] == readings[16]
            assert len(set(readings.values())) == 18
            rails = set()
            for cells, names in seeds.values():
                copied = {key: kept[t.index()] for key, t in cells.items()}, names
                rails.add(named_edge(copied, 'S1', 'b', '1').index())
                rails.add(named_edge(copied, 'S2', 'b', '2').index())
                assert named_edge(copied, 'R', 'Z', 'X').degree() == 1
            assert len(rails) == 1
            solutions.append(sorted(cut))
    assert len(solutions) == 2
    return solutions

def check_fixed_caps():
    tri, seeds, source, ids = second_reset(20, (0, 13), (2, 16),
                                         track_native=True, track_caps=True)
    old = insert_cycle_fan(tri, next(marked_cycles(tri, ids)))
    live = {t.index() for cells, names in seeds.values() for t in cells.values()}
    archive = {t.index() for t in old.tetrahedra() if not t.description() and t.index() not in live}
    block, mapping = extract(old, archive, set())
    assert block.size() == 8 and block.countBoundaryTriangles() == 12
    assert block.isSolidTorus()
    labels = {t.index(): [str(t.vertex(k).index()) for k in range(4)] for t in old.tetrahedra()}
    cuts = []
    for i in sorted(archive):
        tet = old.tetrahedron(i)
        for f in range(4):
            other, gluing = tet.adjacentTetrahedron(f), tet.adjacentGluing(f)
            mate = other.index(), gluing[f]
            if mate[0] not in archive or (i, f) >= mate:
                continue
            cut = {(i, f), mate}
            piece, cells = extract(old, archive, cut)
            if not piece.isBall():
                continue
            faces, edges, rails = boundary(piece, cells, labels)
            surface = sphere_boundary(faces, edges, rails, 0)
            result, kept, cones = reassemble(old, cells, faces, surface)
            assert result.isValid() and result.isClosed()
            assert all(c.isSphere() for c in result.triangulateComponents())
            reads = {q: kept[t.index()].vertex(k).index() for q, (t, k) in source.items()}
            assert reads[0] == reads[13] and reads[2] == reads[16]
            assert len(set(reads.values())) == 18
            cuts.append(sorted(cut))
    assert cuts
    return cuts


if __name__ == '__main__':
    print('Cut face pairs:', check())
    print('Direct reconing loses the earlier record; either single-face cut preserves both records and all live apertures.')
    print('Keeping all reset caps outside gives an eight-cell solid torus; ball-cut pairs:', check_fixed_caps())
