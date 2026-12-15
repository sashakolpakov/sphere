"""Replay a source-side chain of cap centres and its sphere completion."""

from verify_bulk_permutation_edge_registers import at, between, bulk, compress, cyclic, vertices
from verify_folding_an_embedded_bigon import fold_bigon
from verify_matching_writes_along_two_face_bridges import cap, triangle_flag


# For group i the even source slot is disposable. The odd slot is the datum.
PERMUTATION = (7, 4, 5, 2, 3, 8, 9, 0, 1, 6)
# Two bank faces, optional face to the previous centre, then two reset faces.
STEPS = (
    (2, 0, None, (36, 103)),
    (4, 8, 167, (10, 103)),
    (12, 16, 195, (18, 98)),
    (20, 24, 223, (26, 119)),
    (28, 32, 251, (34, 94)),
)
CLOSURES = (
    ((1, 1), (1, 3)),
    ((5, 1), (5, 3)),
    ((40, 1), (7, 3)),
    ((9, 1), (9, 3)),
)


def angular_edges(axis, root):
    """Read the edge from root to each successive tip of a true axis."""
    values = []
    for occurrence in axis.embeddings():
        cell, order = occurrence.simplex(), occurrence.vertices()
        base = next(order[j] for j in (0, 1) if cell.vertex(order[j]).index() == root)
        values.append(cell.edge(base, order[2]).index())
    return values


def check_read(tri, permutation, centres):
    n = len(permutation)
    d, u = at(tri, (0, 3)), at(tri, (7 * n, 0))
    target = [tri.tetrahedron(4 * n + j).edge(0, 3).index() for j in range(n)]
    axis, = between(tri, d, u)
    assert len(set(target)) == n and cyclic(angular_edges(axis, d)) == cyclic(target)
    old = None
    for i, flag in enumerate(centres):
        centre = at(tri, flag)
        if old is not None:
            assert between(tri, old, centre)
        observed = {tip for edge in between(tri, d, centre) for tip in angular_edges(edge, d)}
        assert target[permutation[2 * i + 1]] in observed
        old = centre


def write_clock(permutation, steps):
    tri = bulk(permutation)
    centres = []
    for bank_a, bank_b, previous_face, reset in steps:
        q, d = at(tri, (0, 0)), at(tri, (0, 3))
        genus_before = tri.vertex(q).buildLink().eulerChar()
        faces = [tri.triangle(i) for i in (bank_a, bank_b)]
        h, = set(vertices(faces[0], 3)) - {q, d}
        flags = [triangle_flag(face, (h, d, q)) for face in faces]
        if previous_face is not None:
            flags.append(triangle_flag(tri.triangle(previous_face), (at(tri, centres[-1]), h, q)))
        first = tri.size()
        cap(tri, flags, require_sphere=False)
        centres.append((first, 3))
        fold_bigon(tri, reset, at(tri, (0, 0)), at(tri, (0, 3)))
        q, d = at(tri, (0, 0)), at(tri, (0, 3))
        assert tri.vertex(q).buildLink().eulerChar() == genus_before + 2
        assert len(between(tri, q, d)) == 1
        check_read(tri, permutation, centres)

    return tri, centres


def replay(permutation, steps, closures):
    tri, centres = write_clock(permutation, steps)
    for pair in closures:
        faces = [tri.tetrahedron(t).triangle(f) for t, f in pair]
        q, d = at(tri, (0, 0)), at(tri, (0, 3))
        h, = set(vertices(faces[0], 3)) - {q, d}
        compress(tri, q, h, d, *(face.index() for face in faces))
        check_read(tri, permutation, centres)
    assert tri.isSphere()
    return tri


if __name__ == "__main__":
    completed = replay(PERMUTATION, STEPS, CLOSURES)
    assert completed.size() == 164
    print("164 tetrahedra, five linked cap centres, five exterior positions, sphere recognized")
