"""Verify the fixed example in subnormal-one-boundary-lower.md with Regina 7.4.1.

Run with a Python interpreter that can import regina:
    python verify_subnormal_parent.py

Edge numbers in the output are Regina's local tetrahedron edge numbers.
"""

import regina


def layered_torus(flips):
    """Glue 012 to 123 and perform the specified flips by boundary degree."""
    tri = regina.Triangulation3.fromGluings(
        1, [(0, 3, 0, regina.Perm4(1, 2, 3, 0))]
    )
    for degree in flips:
        edge, = [e for e in tri.edges() if e.isBoundary() and e.degree() == degree]
        tri.layerOn(edge)
    assert tri.isSolidTorus()
    return tri


def check_torus(tri, boundary, interior):
    assert sorted(e.degree() for e in tri.edges() if e.isBoundary()) == sorted(boundary)
    assert sorted(e.degree() for e in tri.edges() if not e.isBoundary()) == sorted(interior)


def main():
    first = layered_torus([1, 4, 1, 1])
    second = layered_torus([1, 4, 3])
    check_torus(first, [1, 7, 11], [2, 5, 2, 2])
    check_torus(second, [9, 3, 1], [2, 5, 4])

    # In the last left tetrahedron, edges 23, 12, 13 have degrees 1, 7, 11.
    # The two gluings send them across the interface to degrees 9, 3, 1.
    tri = first
    tri.insertTriangulation(second)
    left, right = tri.tetrahedron(4), tri.tetrahedron(8)
    left.join(0, right, regina.Perm4(0, 2, 1, 3))
    left.join(1, right, regina.Perm4(3, 1, 2, 0))
    assert [left.edge(i).degree() for i in (5, 3, 4)] == [10, 10, 12]
    assert tri.size() == 9 and tri.countVertices() == 1
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
    degrees = sorted(e.degree() for e in tri.edges())
    assert degrees == [2, 2, 2, 2, 4, 5, 5, 10, 10, 12]

    # layerOn creates diagonal 23 (local edge 5). Follow those occurrences
    # from the two meridian-creating layers on the left and one on the right.
    marked = [tri.tetrahedron(i).edge(5) for i in (2, 4, 7)]
    assert len({e.index() for e in marked}) == 3
    print(f"9 tetrahedra, 1 vertex, S^3; edge degrees {degrees}; {tri.isoSig()}")
    for name, edge, expected in zip(("M", "M'", "M2"), marked, ((2, 0), (1, 9), (7, 3))):
        occurrences = [(emb.simplex().index(), emb.face()) for emb in edge.embeddings()]
        counts = sum(t < 5 for t, _ in occurrences), sum(t >= 5 for t, _ in occurrences)
        assert counts == expected
        print(f"{name}: edge {edge.index()}, occurrences (tetrahedron, edge) {occurrences}")


if __name__ == "__main__":
    main()
