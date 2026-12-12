"""Test a three-vertex native template and its self-use inside and outside its support."""

from itertools import combinations, permutations

from verify_exact_one_vertex_patterns import isolated_signature
from verify_five_cell_primitive_join import adjacency
from verify_pillow_slit_words import Example3, Triangulation3
from verify_three_pillow_face_join_geometry import alignment, bank_order, transport


def template():
    original = Triangulation3.fromIsoSig("eLPkbcdddacbff")
    face = next(f for f in original.triangles() if len({f.vertex(i).index() for i in range(3)}) == 3)
    emb = face.embedding(0)
    near, facet = emb.simplex().index(), emb.face()
    a = original.tetrahedron(near)
    back, bridge = a.adjacentTetrahedron(facet).index(), a.adjacentGluing(facet)
    a.unjoin(facet)
    assert original.isBall() and original.countBoundaryTriangles() == 2 and original.countVertices() == 3
    return original, near, facet, back, bridge


def insert(parent, i, f, order, port):
    result = Triangulation3(parent)
    offset = result.size()
    ball, near, facet, back, bridge = port
    result.insertTriangulation(ball)
    first = result.tetrahedron(i)
    second, old = first.adjacentTetrahedron(f), first.adjacentGluing(f)
    first.unjoin(f)
    source = bank_order(f)
    outgoing = transport(old, source)
    dest = tuple(bank_order(facet)[j] for j in order) + (facet,)
    first.join(f, result.tetrahedron(offset + near), alignment(source, dest))
    rear = transport(bridge, dest)
    result.tetrahedron(offset + back).join(rear[3], second, alignment(rear, outgoing))
    assert result.isValid() and result.isClosed() and result.isSphere() and result.countVertices() == 1
    return result


def unary_supports(tri, port):
    adj = adjacency(tri)
    count = tri.size()
    all_cells = set(range(count))
    classes = [all_cells]
    for size in range(1, count):
        for side in combinations(range(count - 1), size):
            shore = set(side)
            if sum(j not in shore for i in shore for j in adj[i]) == 2:
                classes = [part for c in classes for part in (c & shore, c - shore) if part]
    return [c for c in classes if len(c) == port[0].size()
            and sum(j not in c for i in c for j in adj[i]) == 2
            and isolated_signature(tri, c) == port[0].isoSig()]


def main():
    port = template()
    seed = Example3.threeSphere()
    for f in range(4):
        for order in permutations(range(3)):
            one = insert(seed, 0, f, order, port)
            old, = unary_supports(one, port)
            old_body, = set(range(one.size())) - old
            for g in range(4):
                sibling = insert(one, old_body, g, order, port)
                assert len(unary_supports(sibling, port)) == 2
            for i in old:
                for g in range(4):
                    if one.tetrahedron(i).adjacentTetrahedron(g).index() in old:
                        nested = insert(one, i, g, order, port)
                        assert len(unary_supports(nested, port)) == 1
    print("Verified 24 first insertions and self-use at every exterior and internal opening.")


if __name__ == "__main__":
    main()
