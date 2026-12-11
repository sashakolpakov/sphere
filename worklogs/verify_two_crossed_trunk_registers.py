"""Test both ordered paths and the green stations after two supported face switches."""

from itertools import pairwise

from verify_crossed_trunk_support_switch import sphere_component, support_switch
from verify_paired_corridor_isomorphism import bank_join, cone_boundary, image_vertex
from verify_two_successive_paired_meridian_clocks import (
    CUFFS, R, coords, edge_ref, exterior_rows, run, support, tower_pair,
)


def crush_middle_disks(source, schedule):
    caps = {}
    for tet in source.tetrahedra():
        fields = tet.description().split()
        if 'private-cap' in fields:
            pos = fields.index('private-cap')
            sign, row = map(int, fields[pos + 1:])
            if sign == 1:
                caps[row] = tet.triangle(3)
    front = exterior_rows(source)
    regions = []
    for time, green in enumerate(schedule):
        row = front[green + 1]
        outside = row[0].vertex(row[2])
        faces = {}
        for incidence in edge_ref(row).embeddings():
            tet = incidence.tetrahedron()
            slot, = (k for k in range(4) if tet.vertex(k) == outside)
            face = tet.triangle(slot)
            faces[face.index()] = face
        for cuff in CUFFS[2 * time:2 * time + 2]:
            for row in cuff:
                faces[caps[row].index()] = caps[row]
        regions.append(support(faces)[:3])
    assert not regions[0][0] & regions[1][0]
    coordinates, kept = coords(source, *(a | b for a, b in zip(*regions, strict=True)))
    normal = R.NormalSurface(source, R.NormalCoords.Standard, coordinates)
    assert normal.embedded() and len(normal.components()) == 2
    assert all(surface.eulerChar() == 2 for surface in normal.components())
    sphere, old = sphere_component(normal.crush(), kept[front[0][0].index()])
    return sphere, {i: old[j] for i, j in kept.items() if j in old}


def terminal_ports(source, mesh, image, height, schedule):
    ports = []
    surviving = {i: mesh.tetrahedron(j) for i, j in image.items()}
    for time, green in enumerate(schedule):
        banks = tower_pair(source, surviving, green, height)[height - 1 - time]
        tet, shallow, deep, _, slot = banks[0]
        wanted = sorted((tet.vertex(deep).index(), tet.vertex(deep).index(), tet.vertex(slot).index()))
        owners = [
            (cell.index(), facet)
            for cell in mesh.tetrahedra() for facet in range(4)
            if cell.vertex(facet) == tet.vertex(shallow)
            and sorted(cell.vertex(k).index() for k in range(4) if k != facet) == wanted
            and cell.triangle(facet).triangleType() == R.TriangleType.Cone
        ]
        owner, = owners
        ports.append((*owner, [(cell.index(), *roles) for cell, *roles in banks]))
    return ports


def path_marks(mesh, histories):
    marks = []
    for refs in histories:
        path = []
        for corners in refs:
            images = {mesh.tetrahedron(tet).edge(slot).index() for tet, slot in corners}
            edge, = images
            path.append(mesh.edge(edge))
        ends = [{edge.vertex(k).index() for k in (0, 1)} for edge in path]
        first, = ends[0] - ends[1]
        last, = ends[-1] - ends[-2]
        vertices = [first]
        for left, right in pairwise(ends):
            middle, = left & right
            vertices.append(middle)
        vertices.append(last)
        for endpoints, edge in zip(pairwise(vertices), path, strict=True):
            copies = [e.index() for e in mesh.edges() if {e.vertex(k).index() for k in (0, 1)} == set(endpoints)]
            assert copies == [edge.index()]
        marks.extend(vertices)
    return marks


def switched_fixture(height, schedule):
    source = run(height, *schedule)
    mesh, image = crush_middle_disks(source, schedule)
    pending = terminal_ports(source, mesh, image, height, schedule)
    histories = []
    while pending:
        upper, cap, banks = pending.pop(0)
        mesh, path, old = support_switch(mesh, upper, cap, banks)
        image = {i: old[j] for i, j in image.items() if j in old}
        pending = [(old[u], f, [(old[t], *roles) for t, *roles in b]) for u, f, b in pending]
        histories = [[[(old[t], s) for t, s in corners if t in old] for corners in route] for route in histories]
        histories.append([[(ep.tetrahedron().index(), ep.edge()) for ep in mesh.edge(e).embeddings()] for e in path])

    marks = path_marks(mesh, histories)
    surviving = {i: mesh.tetrahedron(j) for i, j in image.items()}
    for green in sorted(schedule):
        tet, _, _, _, slot = tower_pair(source, surviving, green, height)[0][0]
        marks.append(tet.vertex(slot).index())
    assert len(set(marks)) == 12

    rows = (49, 53, 54, 58)
    coned, shell = cone_boundary(mesh, bank_join(source, surviving, height, rows), height, len(rows))
    coned_marks = []
    for index in marks:
        vertices = set()
        for corner in mesh.vertex(index).embeddings():
            tet, slot = corner.tetrahedron().index(), corner.vertex()
            for side in range(4):
                if slot != side and (tet, side) in shell:
                    vertices.add(shell[tet, side].vertex(slot).index())
        vertex, = vertices
        coned_marks.append(vertex)
    # In either mesh the five vertices of a route determine its four edges.
    for start in (0, 5):
        for a, b in pairwise(coned_marks[start:start + 5]):
            copies = [e for e in coned.edges() if {e.vertex(k).index() for k in (0, 1)} == {a, b}]
            assert len(copies) == 1
    return (mesh, marks), (coned, coned_marks)


if __name__ == '__main__':
    for height in (3, 4):
        first = switched_fixture(height, (50, 55))
        second = switched_fixture(height, (55, 50))
        for stage, (a, am), (b, bm) in zip(('protected paths', 'coned'), first, second, strict=True):
            iso, = a.findAllIsomorphisms(b)
            assert [image_vertex(a, b, iso, v) for v in am] == bm
            print(height, stage, a.size(), 'unique isomorphism preserves both ordered paths and green stations')
