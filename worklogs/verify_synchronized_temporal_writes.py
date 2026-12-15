"""Construct one sphere sweep and follow both banks of its receipt disk."""

from collections import Counter, defaultdict

from verify_arbitrary_length_pole_routes import R, lift_banks
from verify_compressed_radial_scar import rotation
from verify_single_cone_slit import insert_cone


def seed(rows, sites):
    tri = R.Triangulation3()
    tri.newTetrahedra(rows * sites)
    for i in range(rows):
        for j in range(sites):
            cell = tri.tetrahedron(i * sites + j)
            cell.join(0, tri.tetrahedron(((i+1) % rows) * sites + j), R.Perm4(1, 0, 2, 3))
            cell.join(2, tri.tetrahedron(i * sites + (j+1) % sites), R.Perm4(0, 1, 3, 2))
    return tri


def v(tri, flag):
    return tri.tetrahedron(flag[0]).vertex(flag[1]).index()


def face_with_vertices(cell, vertices, *, opposite=None):
    """Orient a specified facet by its three distinct material vertices."""
    assert len(vertices) == len(set(vertices)) == 3
    allowed = [corner for corner in range(4) if corner != opposite]
    materials = {corner: cell.vertex(corner).index() for corner in allowed}
    corners = []
    for name in vertices:
        corner, = [c for c in allowed if materials[c] == name]
        corners.append(corner)
    other, = set(range(4)) - set(corners)
    return cell.index(), other, tuple(corners)


def edges_of(tri, flags):
    counts = Counter()
    vertices = defaultdict(set)
    for raw, _, corners in flags:
        cell = tri.tetrahedron(raw)
        for a, b in zip(corners, (*corners[1:], corners[0])):
            ends = frozenset(cell.vertex(c).index() for c in (a, b))
            edge = cell.edge(a, b).index()
            counts[edge] += 1
            vertices[ends].add(edge)
    return counts, vertices


def sweep(tri, rows, sites, dummy, assignment):
    assert len(set(assignment)) == len(assignment) == rows
    assert dummy not in assignment
    poles = [(i*sites, 0) for i in range(rows)]
    targets = [(j, 2) for j in assignment]
    fan = [('d', i, (i+1) % rows) for i in range(rows)]
    centre = insert_cone(tri, fan, [(i*sites+dummy, 3, (2, 0, 1)) for i in range(rows)])
    initial = tri.size()
    for i in range(rows):
        axis = tri.tetrahedron(i*sites+dummy).edge(0, 1)
        slots = rotation(axis)
        w, a = v(tri, centre), v(tri, targets[i])
        assert slots.count(w) == slots.count(a) == 1
        assert tri.move02(axis, slots.index(w), slots.index(a))
    size = tri.size()
    assert size == initial + 2*rows
    flags = []
    side_flags = []
    w = v(tri, centre)
    for i in range(rows):
        p, q, a = (v(tri, flag) for flag in (poles[i], poles[(i+1) % rows], targets[i]))
        first = tri.tetrahedron(initial + 2*i)
        other = tri.tetrahedron(initial + 2*i+1)
        flags.extend(face_with_vertices(first, vs) for vs in ((w, p, a), (w, a, q)))
        side_flags.append([face_with_vertices(cell, (w, p, q)) for cell in (first, other)])
    counts, vertices = edges_of(tri, flags)
    # The 2m radial edges each occur twice and the simple 2m-edge rim once.
    assert Counter(counts.values()) == {1: 2*rows, 2: 2*rows}
    assert all(len(groups) == 1 for groups in vertices.values())
    banks = lift_banks(tri, flags)
    for i in range(rows):
        assert banks[2*i][0][0] == banks[2*i+1][0][0]
        assert banks[2*i][1][0] == banks[2*i+1][1][0]
        assert {b[0] for b in banks[2*i]} == {initial+2*i, initial+2*i+1}
        rim = {v(tri, poles[i]), v(tri, poles[(i+1) % rows])}
        rails = [e for e in tri.edges() if {e.vertex(c).index() for c in (0, 1)} == rim]
        assert len(rails) == 2
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isConnected()
    return centre, flags, side_flags


def read_orders(tri, disk_faces, boundary_origin, path_edges, path_origin):
    counts, _ = edges_of(tri, disk_faces)
    rim_edges = [edge for edge, multiplicity in counts.items() if multiplicity == 1]

    def walk(edges, origin):
        graph = defaultdict(list)
        for index in edges:
            edge = tri.edge(index)
            left, right = (edge.vertex(c).index() for c in (0, 1))
            graph[left].append(right)
            graph[right].append(left)
        order = list(origin)
        assert order[1] in graph[order[0]]
        while len(order) < len(graph):
            successor, = [y for y in graph[order[-1]] if y != order[-2]]
            order.append(successor)
        assert len(set(order)) == len(graph)
        return order

    path = walk(path_edges, path_origin)
    # A root temporal vertex and the positive orientation of the rim select the
    # departing site. No numerical identity is attached to that directed edge.
    rim = walk(rim_edges, boundary_origin)
    return tuple(path.index(site) for site in rim[1::2])


if __name__ == '__main__':
    for rows, sites, assignments in ((3, 9, (2, 0, 5)), (4, 12, (5, 2, 1, 4)),
                                     (7, 16, (3, 6, 2, 0, 5, 1, 4))):
        table = seed(rows, sites)
        _, flags, _ = sweep(table, rows, sites, sites-1, assignments)
        route = [table.tetrahedron(j).edge(2, 3).index() for j in range(sites-2)]
        path_origin = (v(table, (0, 2)), v(table, (0, 3)))
        cell, _, corners = flags[0]
        rim_origin = tuple(v(table, (cell, c)) for c in corners[1:])
        assert read_orders(table, flags, rim_origin, route, path_origin) == assignments
        assert table.size() == rows * (sites+4) and table.isSphere()
        print(f'{rows} rows, {sites} sites, {table.size()} tetrahedra; one embedded receipt disk.')
