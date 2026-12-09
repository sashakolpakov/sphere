"""Verify the single nine-tetrahedron parent in one-boundary-hurwitz-extensions.md."""

import regina

from verify_subnormal_parent import check_torus, layered_torus


def main():
    tri = layered_torus([1, 4, 1, 1])
    second = layered_torus([1, 4, 3])
    check_torus(tri, [1, 7, 11], [2, 5, 2, 2])
    check_torus(second, [1, 3, 9], [2, 5, 4])
    tri.insertTriangulation(second)
    left, right = tri.tetrahedron(4), tri.tetrahedron(8)
    boundary_edges = (5, 3, 4)
    assert [left.edge(i).degree() for i in boundary_edges] == [1, 7, 11]
    assert [right.edge(i).degree() for i in boundary_edges] == [1, 3, 9]
    for face in (0, 1):
        left.join(face, right, regina.Perm4())
    assert [left.edge(i).degree() for i in boundary_edges] == [2, 10, 20]
    assert tri.size() == 9 and tri.countVertices() == 1
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
    degrees = sorted(e.degree() for e in tri.edges())
    assert degrees == [2, 2, 2, 2, 2, 4, 5, 5, 10, 20]

    # The meridian-creating layers use edge 23. The old B in the initial
    # tetrahedron of the second torus is edge 02, Regina local edge 1.
    marked = (tri.tetrahedron(2).edge(5), tri.tetrahedron(4).edge(5),
              tri.tetrahedron(5).edge(1))
    assert len({edge.index() for edge in marked}) == 3
    for edge, counts in zip(marked, ((2, 0), (1, 1), (0, 5))):
        sides = [emb.simplex().index() < 5 for emb in edge.embeddings()]
        assert (sides.count(True), sides.count(False)) == counts
    print(f"9 tetrahedra, one vertex, sphere, edges {degrees}, {tri.isoSig()}")


if __name__ == "__main__":
    main()
