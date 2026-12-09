"""Native five-tetrahedron Pa-star and its three-face ear obstruction.

This is a fixed local template check, not a search or census.
"""
import json

from verify_interleaved_two_hub_reset import ed, new_pair, point
from verify_material_chord_reset import cycle_join, induced_cells, named_edges


def check(m=5):
    t = cycle_join(m)
    # Four cycle poles are U,a,z,P.  The edge u-v is one rim edge;
    # b is another rim vertex on the zP rail.
    references = {'U': (0, 0), 'a': (2, 1), 'z': (2*m+2, 1),
                  'P': (4*m+2, 1), 'u': (6*m, 2), 'v': (6*m, 3),
                  'b': (6*m+4, 2)}
    keep = {name: (t.tetrahedron(i), c) for name, (i, c) in references.items()}

    def refs():
        return {name: (tet.index(), c) for name, (tet, c) in keep.items()}

    assert t.pachner(t.tetrahedron(2*m).triangle(0))
    r = refs()
    pa, = named_edges(t, r['P'], r['a'])
    assert pa.degree() == 3
    zp, = named_edges(t, r['z'], r['P'])
    data_ref = new_pair(t, zp, r['a'], r['b'])
    r = refs()
    names = {point(t, *ref): name for name, ref in r.items()}
    assert len(names) == 7
    pa, = named_edges(t, r['P'], r['a'])
    assert pa.degree() == 5
    support = {emb.simplex().index() for emb in pa.embeddings()}
    assert len(support) == 5
    ball, remap = induced_cells(t, support)
    assert ball.isValid() and ball.isBall()
    assert ball.countVertices() == 6 and ball.countBoundaryTriangles() == 8
    boundary = []
    for old in support:
        tet = t.tetrahedron(old)
        for f in range(4):
            if tet.adjacentTetrahedron(f).index() not in support:
                boundary.append(tuple(sorted(names[point(t, old, c)]
                                             for c in range(4) if c != f)))
    a_faces = sorted(face for face in boundary if 'a' in face)
    assert a_faces == [('a', 'u', 'v'), ('a', 'u', 'z'), ('a', 'v', 'z')]
    data = ed(t, *data_ref)
    assert data.degree() == 2
    assert {e.simplex().index() for e in data.embeddings()} <= support
    local_data = ed(ball, remap[data_ref[0]], data_ref[1], data_ref[2])
    assert not local_data.isBoundary()
    # The tempting collapse is legal, but consumes a's distinction from P.
    assert t.collapseEdge(pa, True, False)
    assert t.collapseEdge(pa)
    r = refs()
    assert t.isSphere() and point(t, *r['a']) == point(t, *r['P'])
    assert named_edges(t, r['a'], r['b']) == named_edges(t, r['P'], r['b'])
    return dict(initial_rim_length=2*m, support_tetrahedra=5,
                support_is_ball=True, support_vertices=6,
                support_boundary_triangles=8,
                boundary_a_faces=a_faces, data_edge_interior=True,
                Pa_collapse_legal=True, Pa_collapse_merges_a_with_P=True,
                sphere_after_collapse=True)


if __name__ == '__main__':
    print(json.dumps([check(5), check(8)], indent=2))
