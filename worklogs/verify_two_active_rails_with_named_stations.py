"""Check the two-rail sphere, its fully subdivided stations, and both clock sides."""

import argparse
from itertools import pairwise

import regina as R

from verify_single_active_guard_harvests import subdivide_parallel_edges


def build_seed(width):
    if width < 2:
        raise ValueError("The width must be at least two")
    tri = R.Triangulation3()
    tri.newTetrahedra(4 * width)

    def cell(station, rail, side):
        return tri.tetrahedron(4 * station + 2 * rail + side)

    def join_cycle(order, face, side):
        for here, after in zip(order, order[1:] + order[:1]):
            cell(*here, side).join(face, cell(*after, 1 - side), R.Perm4())

    front = [(j, 0) for j in range(width)]
    back = [(j, 1) for j in reversed(range(width))]
    for j in range(width):
        for rail in (0, 1):
            cell(j, rail, 0).join(3, cell(j, rail, 1), R.Perm4())
        join_cycle([(j, 0), (j, 1)], 2, 0)
    join_cycle(front, 1, 1)
    join_cycle(back, 1, 1)
    join_cycle(list(reversed(front + back)), 0, 0)
    refs = {k: (0, k) for k in range(3)}
    refs.update({3 + j: (4 * j, 3) for j in range(width)})
    axis_by_station = [cell(j, 0, 0).edge(0, 1).index() for j in range(width)]
    return tri, refs, axis_by_station


def vertex(tri, ref):
    simplex, corner = ref
    return tri.tetrahedron(simplex).vertex(corner).index()


def edges(tri, endpoints):
    lo, hi = sorted(endpoints)
    return [e for e in tri.edges() if sorted(e.vertex(k).index() for k in (0, 1)) == [lo, hi]]


def angular_faces(edge, tip):
    result = {}
    for emb in edge.embeddings():
        tet, p = emb.simplex(), emb.vertices()
        if tet.vertex(p[2]).index() == tip:
            face = tet.triangle(p[3])
            result[face.index()] = (face, next(k for k in range(3) if face.edge(k) == edge))
    return list(result.values())


def clock_axes(tri, refs, pole, ghost, left, right):
    p, b, x, y = [vertex(tri, refs[v]) for v in (pole, ghost, left, right)]
    return [e for e in edges(tri, (p, b)) if angular_faces(e, x) and angular_faces(e, y)]


def print_clock_edge(tri, refs, pole, ghost, left, right):
    (axis,) = clock_axes(tri, refs, pole, ghost, left, right)
    x, y = (vertex(tri, refs[v]) for v in (left, right))
    (first,), (second,) = (angular_faces(axis, v) for v in (x, y))
    assert tri.zeroTwoMove(*first, *second)
    assert edges(tri, (vertex(tri, refs[left]), vertex(tri, refs[right])))


def verify_charts(tri, refs, width, source_count):
    A, z, U = (vertex(tri, refs[k]) for k in range(3))
    rails = edges(tri, (A, U))
    assert len(rails) == 2
    (common,) = edges(tri, (z, U))
    sources = [vertex(tri, refs[3 + width + j]) for j in range(source_count)]
    assert len(set(sources)) == source_count
    for x in sources:
        (ax,), (zx,) = (edges(tri, (k, x)) for k in (A, z))
        ux = edges(tri, (U, x))
        assert len(ux) == 2
        seen = set()
        for rail in rails:
            ((face, _),) = angular_faces(rail, x)
            (u_edge,) = [line for line in ux if line in [face.edge(k) for k in range(3)]]
            assert ax in [face.edge(k) for k in range(3)]
            seen.add(u_edge.index())
        z_faces = [f for f, _ in angular_faces(common, x)]
        assert len(z_faces) == 2
        assert {line.index() for f in z_faces for line in ux if line in [f.edge(k) for k in range(3)]} == seen
        assert all(zx in [f.edge(k) for k in range(3)] for f in z_faces)
        assert len(seen) == 2
    assert len(edges(tri, (A, z))) == width - source_count
    for axis in edges(tri, (A, z)):
        faces = [face for face, _ in angular_faces(axis, U)]
        assert len(faces) == 2
        assert all(common in [f.edge(k) for k in range(3)] for f in faces)
        assert {r.index() for r in rails for f in faces if r in [f.edge(k) for k in range(3)]} == {
            r.index() for r in rails
        }


def verify(width, source_count):
    if not 1 <= source_count <= width:
        raise ValueError("Use between one and width sources")
    raw, refs, stations = build_seed(width)
    assert raw.size() == 4 * width and raw.countVertices() == width + 3
    assert raw.isValid() and raw.isOrientable() and raw.isClosed() and raw.isSphere()
    assert len(set(stations)) == width and all(raw.edge(s).degree() == 4 for s in stations)
    source = [3 + width + j for j in range(source_count)]
    tri, refs = subdivide_parallel_edges(raw, refs, 0, 1, dict(zip(stations, source)))
    verify_charts(tri, refs, width, source_count)
    for j, (left, right) in enumerate(pairwise(source), 1):
        for pole in (0, 1):
            assert len(clock_axes(tri, refs, pole, 3 + j, left, right)) == 1
        print_clock_edge(tri, refs, 1, 3 + j, left, right)
    verify_charts(tri, refs, width, source_count)
    names = {vertex(tri, refs[role]): j for j, role in enumerate(source)}
    induced = sorted(
        tuple(sorted(names[v] for v in (edge.vertex(0).index(), edge.vertex(1).index())))
        for edge in tri.edges()
        if edge.vertex(0).index() in names and edge.vertex(1).index() in names
    )
    assert induced == list(pairwise(range(source_count)))
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
    assert tri.size() == 4 * width + 6 * source_count - 2
    if source_count == width:
        ends = (source[-1], source[0])
        assert len(clock_axes(tri, refs, 1, 3, *ends)) == 0
        assert len(clock_axes(tri, refs, 0, 3, *ends)) == 1
        cap = R.Triangulation3(tri)
        print_clock_edge(cap, refs, 0, 3, *ends)
        verify_charts(cap, refs, width, source_count)
        assert cap.size() == 10 * width and cap.isSphere()
    print(f"width {width}, {source_count} named sources, {tri.size()} tetrahedra")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("width", type=int, nargs="*")
    for width in parser.parse_args().width or [2, 3, 7, 12]:
        for count in sorted({1, max(1, width // 2), width}):
            verify(width, count)
