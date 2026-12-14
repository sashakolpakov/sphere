"""Cross-switch the two faces of a pinched disk and certify its restoring slope."""

from verify_crossed_ear_portal import carry, incident_faces, shores
from verify_independent_book_page_cuts import FaceTable, R
from verify_pinched_source_disk_tube import tube_chart
from verify_spent_paths_direct_crossed_lunes import cap_fan
from verify_unknotted_crossed_lune import material_loops


def switch_pool_faces(tri, names, pinch, left, right):
    """Cross the oriented shores of two triangles pinched at the named vertex.

    The triangles must have a single common true edge, with ends left and right.
    Return a new triangulation and transport the material vertices by their corners.
    """
    roles = {"m": names[left], "t": names[right], "p": names[pinch]}
    assert len(set(roles.values())) == 3 and tri.isOrientable()
    faces = incident_faces(tri, names, (pinch, left, right))
    first, second = (tri.triangle(i) for i in faces)
    edges = [{face.edge(k).index() for k in range(3)} for face in (first, second)]
    (shared,) = edges[0] & edges[1]
    edge = tri.edge(shared)
    assert {edge.vertex(i).index() for i in range(2)} == {roles["m"], roles["t"]}
    a, b = (shores(tri, roles, "p", i) for i in faces)
    drilled = R.Triangulation3(tri)
    for sides in (a, b):
        i, p = sides[1]
        drilled.tetrahedron(i).unjoin(p[3])
    for sign in (-1, 1):
        i, p = a[sign]
        j, q = b[-sign]
        gluing = R.Perm4(*(q[p.index(h)] for h in range(4)))
        drilled.tetrahedron(i).join(p[3], drilled.tetrahedron(j), gluing)
    assert drilled.isValid() and drilled.isOrientable()
    return drilled, carry(tri, drilled, names)


def check():
    tube, refs, outer = tube_chart(subdivide_gate=False)
    names = {name: tube.tetrahedron(i).vertex(k).index() for name, (i, k) in refs.items()}
    g, u, v = 0, 10, 11
    face, _ = incident_faces(tube, names, (g, u, v))
    shores_before = [(e.simplex().index(), e.face()) for e in tube.triangle(face).embeddings()]
    drilled, changed = switch_pool_faces(tube, names, g, u, v)
    assert drilled.size() == 72 and drilled.countBoundaryTriangles() == len(outer)
    assert [a.index() for a in drilled.vertices() if a.isIdeal()] == [changed[g]]
    assert drilled.countBoundaryComponents() == 2 and drilled.isTxI()

    # The two flags of one original face now lie in different seam faces.
    seam = {drilled.tetrahedron(i).triangle(k).index() for i, k in shores_before}
    assert len(seam) == 2
    table = FaceTable(drilled, refs)
    polygon = next(path for path in material_loops(table, g, (u, v))
                   if {drilled.tetrahedron(i).triangle(k).index() for i, k, _ in path} == seam)
    cap_fan(drilled, refs, g, (u, v), polygon, -1)
    assert drilled.size() == 76 and drilled.isSolidTorus()
    assert drilled.countBoundaryTriangles() == len(outer) == 16

    # Flatten either of the new bigons, then the two-tetrahedron star of its
    # centre. Equality tests the original numbered tetrahedra and gluing maps.
    def vertex(label):
        i, k = refs[label]
        return drilled.tetrahedron(i).vertex(k).index()

    ends = {vertex(g), vertex(-1)}
    bigons = [e.index() for e in drilled.edges() if e.degree() == 2
              and {e.vertex(i).index() for i in range(2)} == ends]
    assert len(bigons) == 2
    for edge_id in bigons:
        restored = R.Triangulation3(drilled)
        assert restored.move20(restored.edge(edge_id))
        centre = restored.tetrahedron(tube.size()).vertex(3)
        assert centre.degree() == 2 and restored.move20(centre)
        assert restored == tube

    # The entire original boundary parameterisation is available, facet by facet.
    offset = drilled.size()
    drilled.insertTriangulation(tube)
    for i, f, _ in outer:
        tet = drilled.tetrahedron(i)
        assert tet.adjacentTetrahedron(f) is None
        tet.join(f, drilled.tetrahedron(offset+i), R.Perm4())
    assert drilled.isClosed() and drilled.isValid() and drilled.isOrientable()
    homology = drilled.homology()
    assert homology.rank() == 1 and homology.countInvariantFactors() == 0


if __name__ == "__main__":
    check()
    print("The direct two-face switch drills T² × I. The four-cell seam cap "
          "restores the meridian on the original 16-triangle boundary.")
