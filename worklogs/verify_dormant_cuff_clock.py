"""Trace a fixed lower red clock edge into an unexchanged cuff after two nested slits."""

from verify_paired_hole_closed_meridian_exchange import (
    R, check, edge_ref, exterior_rows, old_chart, refill_closed, triangulation, two_holes,
)
from verify_paired_hole_cap_union import cap_data, support
from verify_released_disk_marked_bypass import disk_crush, mark_tuple_path

DORMANT_LAYOUT = dict(
    total=38,
    pairs=((1, 26), (14, 20), (7, 12)),
    cuffs=((*range(2, 7), 13, *range(21, 26)), tuple(range(15, 20)), tuple(range(8, 12))),
    slits=((5, 32), (17, 29)),
)


def material_corner(mesh, row, offset):
    term = str(row)
    for tet in mesh.tetrahedra():
        fields = tet.description().split()
        if 'material' in fields and 'on' not in fields:
            start = fields.index('material')
            if fields[start + 1] == term:
                return tet.vertex(int(fields[start + 3 + offset])).index()
    raise ValueError(f'missing material rim row {row}')


def lower_cone(mesh, clock_row, sample_row):
    """Return the actual lower cone edge and the specified public and private tips."""
    x = exterior_rows(mesh)[0][0].vertex(3).index()
    a, b = (material_corner(mesh, sample_row, j) for j in range(2))
    clock = material_corner(mesh, clock_row, 0)
    choices = []
    for tet in mesh.tetrahedra():
        desc = tet.description().split()
        if 'on' not in desc or 'front' in desc:
            continue
        indices = {tet.vertex(j).index(): j for j in range(4)}
        if {x, a, b} < indices.keys():
            bottom, = indices.keys() - {x, a, b}
            choices.append(edge_ref((tet, indices[x], indices[bottom])))
    edge, = choices
    return edge, x, clock, a


def install_clock(mesh, clock_row, sample_row):
    """Replace X*D0 with X*D1 and the cone over D0 glued to D1 at their rims."""
    edge, x, clock, target = lower_cone(mesh, clock_row, sample_row)
    source, names = old_chart(edge, clock)
    size = len(names)
    root, = [j for j, v in names.items() if v == clock]
    tip, = [j for j, v in names.items() if v == target]
    assert root == size - 1 and 0 < tip < size - 2
    tet = mesh.tetrahedron(next(iter(source)))
    xname = source[tet.index()][next(j for j in range(4) if tet.vertex(j).index() == x)]
    bottom, = {'c', 'd'} - {xname}
    cells = [('q', bottom, j, (j + 1) % size) for j in range(size)]
    faces = [(root, j, j + 1) for j in range(size - 2)]
    cells.extend((apex, *face) for apex in ('q', xname) for face in faces)
    result, ports = triangulation(cells)
    marked = result.tetrahedron(next(j for j, c in enumerate(cells)
                                         if c[0] == xname and {root, tip} <= set(c)))
    labels = cells[marked.index()]
    marked.setDescription(f'fixed-red-clock {labels.index(root)} {labels.index(tip)}')
    outside = {}
    for old in mesh.tetrahedra():
        if old.index() not in source:
            copy = result.newTetrahedron()
            copy.setDescription(old.description())
            outside[old.index()] = copy

    def boundary(t, i):
        if t in outside:
            return outside[t], i, list(range(4))
        lab = source[t]
        new, newlab, missing = ports[frozenset(lab[:i] + lab[i + 1:])]
        return new, missing, [missing if k == i else newlab.index(v) for k, v in enumerate(lab)]

    for old in mesh.tetrahedra():
        t = old.index()
        for i in range(4):
            mate = old.adjacentTetrahedron(i)
            gluing = old.adjacentGluing(i)
            u, j = mate.index(), gluing[i]
            if (t, i) > (u, j) or (t in source and source[t][i] not in ('c', 'd')):
                continue
            left, li, lmap = boundary(t, i)
            right, _, rmap = boundary(u, j)
            perm = [0] * 4
            for k in range(4):
                perm[lmap[k]] = rmap[gluing[k]]
            left.join(li, right, R.Perm4(*perm))
    assert result.isValid() and result.isSphere()
    assert result.size() - mesh.size() == 2 * (size - 2)
    return result


def check_dormant(height):
    mesh = check(height, return_mesh=True, **DORMANT_LAYOUT)
    result = install_clock(mesh, 0, 9)
    public = material_corner(result, 0, 0)
    private = material_corner(result, 9, 0)
    marked, = [tet for tet in result.tetrahedra() if tet.description().startswith('fixed-red-clock')]
    source, destination = map(int, marked.description().split()[1:])
    assert (marked.vertex(source).index(), marked.vertex(destination).index()) == (public, private)
    tether = edge_ref((marked, source, destination))
    rows = exterior_rows(result)
    middle = edge_ref(rows[29])
    outer = edge_ref(rows[0])
    assert outer != middle
    assert all(edge_ref(rows[j]) == middle for j in (8, 9, 10, 11, 29, 30, 31))
    assert private in [rows[9][0].vertex(j).index() for j in range(4)]
    return mesh.size(), result.size(), middle.degree(), tether.degree()



def stellar_clock(mesh):
    """Retain a tetrahedron witnessing the marked edge with just one cap corner."""
    marked, = [q for q in mesh.tetrahedra() if q.description().startswith('fixed-red-clock')]
    red, private = map(int, marked.description().split()[1:])
    exterior = exterior_rows(mesh)[0][0].vertex(3)
    x, = [j for j in range(4) if marked.vertex(j) == exterior]
    opposite = 6 - red - private - x
    side, perm = marked.adjacentTetrahedron(opposite), marked.adjacentGluing(opposite)
    face, u, v = perm[opposite], perm[red], perm[private]
    assert mesh.pachner(marked)
    result, gluing = side.adjacentTetrahedron(face), side.adjacentGluing(face)
    return result, gluing[u], gluing[v]


def check_direct_gate(height):
    tri, trunk, x = two_holes(height, archive_branch=False, **DORMANT_LAYOUT)
    source, _ = refill_closed(tri, trunk, x, height, return_mesh=True)
    mesh = install_clock(source, 0, 9)
    marked, red, private = stellar_clock(mesh)
    rows, caps = cap_data(mesh)
    front = exterior_rows(mesh)
    middle = {}
    x = front[6][0].vertex(3)
    for slot in edge_ref(front[6]).embeddings():
        cell = slot.tetrahedron()
        opposite, = [i for i in range(4) if cell.vertex(i) == x]
        face = cell.triangle(opposite)
        middle[face.index()] = face
    cell, t, a, _, _ = rows[2]
    terminal, corner = cell.vertex(t), cell.vertex(a)
    joint, = [face for face in mesh.triangles()
              if sum(face.vertex(j) == terminal for j in range(3)) == 2
              and any(face.vertex(j) == corner for j in range(3))]
    pieces = {joint.index(): joint, **middle}
    for j in range(2, 26):
        cell, _, _, _, opposite = rows[j]
        face = cell.triangle(opposite)
        pieces[face.index()] = face
    for a, face in caps.items():
        if a not in range(8, 12):
            pieces[face.index()] = face
    vertices, edges, faces, _ = support(pieces)
    assert len(vertices) - len(edges) + len(faces) == 0
    pieces.update({face.index(): face for face in caps.values()})
    vertices, edges, faces, _ = support(pieces)
    assert (len(vertices), len(edges), len(faces)) == (29, 90, 62)
    irregular = {
        face.index() for face in mesh.triangles()
        if face.index() not in faces and all(face.vertex(j).index() in vertices for j in range(3))
        and sum(face.edge(j).index() in edges for j in range(3)) >= 2
    }
    refined, _, face_map, _, intact = mark_tuple_path(mesh, [], irregular, set())
    result, _, kept = disk_crush(refined, {face_map[f] for f in faces}, [])
    image = {o: result.tetrahedron(kept[k]) for o, k in intact.items() if k in kept}
    gates = []
    for station in (28, 32):
        cell, _, a, b, _ = rows[station]
        other = cell.vertex(a if station == 28 else b)
        outside, _, x = front[station]
        row = outside.adjacentTetrahedron(x)
        f = int(row.description().split()[-1])
        z = 1 - f
        for _ in range(height - 1):
            gluing = row.adjacentGluing(f)
            row = row.adjacentTetrahedron(f)
            f, z = gluing[z], gluing[f]
        d, = [j for j in range(4) if row.vertex(j) == other]
        gates.append((image[row.index()], (f, z, d, 6 - f - z - d)))
    (left, first), (right, second) = gates
    left.unjoin(first[2])
    right.unjoin(second[2])
    perm = [0] * 4
    for j, k in zip(first, second, strict=True):
        perm[j] = k
    left.join(first[2], right, R.Perm4(*perm))
    green, pole = left.vertex(first[3]), left.vertex(first[1])
    assert green != pole
    survived = image[marked.index()]
    assert survived.vertex(private) == pole and survived.vertex(red) not in (green, pole)
    assert survived.component() == left.component()
    assert result.triangulateComponents()[left.component().index()].isSphere()
    return len(irregular), refined.size() - mesh.size(), left.component().size()


if __name__ == '__main__':
    for height in (1, 2, 3, 5):
        print(height, *check_dormant(height), *check_direct_gate(height), flush=True)
