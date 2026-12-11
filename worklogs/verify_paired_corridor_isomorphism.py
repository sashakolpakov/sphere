"""Compare the two paired-release schedules, with both orders marked."""

from collections import defaultdict

from verify_two_successive_paired_meridian_clocks import (
    R, crush, exterior_rows, reconnect, run, tip,
)


def bank_join(source, images, height, rows):
    """Label the corners of each surviving grid tetrahedron by its two path coordinates."""
    front = exterior_rows(source)
    cells = {}
    for column, row in enumerate(rows):
        cap, _, outside = front[row]
        tet = cap.adjacentTetrahedron(outside)
        shallow = int(tet.description().split()[-1])
        deep = 1 - shallow
        start, end = tip(source, row), tip(source, row + 1)
        for depth in range(height):
            labels = [None] * 4
            left, = (k for k in range(4) if tet.vertex(k).index() == start)
            right, = (k for k in range(4) if tet.vertex(k).index() == end)
            labels[left], labels[right] = column, column + 1
            labels[shallow] = len(rows) + 1 + depth
            labels[deep] = labels[shallow] + 1
            carrier = images[tet.index()].index()
            assert carrier not in cells and len(set(labels)) == 4
            cells[carrier] = labels
            gluing = tet.adjacentGluing(shallow)
            tet = tet.adjacentTetrahedron(shallow)
            shallow, deep = gluing[deep], gluing[shallow]
    return cells


def face_key(labels, missing):
    return frozenset(labels[:missing] + labels[missing + 1:])


def parameter_shell(mesh, cells):
    faces = defaultdict(list)
    for index, labels in cells.items():
        for slot in range(4):
            faces[face_key(labels, slot)].append((index, slot))
    shell = []
    for occurrences in faces.values():
        if len(occurrences) == 1:
            shell.extend(occurrences)
            continue
        (index, slot), (other, partner_slot) = occurrences
        tet = mesh.tetrahedron(index)
        gluing = tet.adjacentGluing(slot)
        assert tet.adjacentTetrahedron(slot).index() == other
        assert gluing[slot] == partner_slot
        assert all(cells[index][k] == cells[other][gluing[k]] for k in range(4) if k != slot)
    return shell


def cone_boundary(mesh, cells, height, width):
    shell = parameter_shell(mesh, cells)
    assert len(cells) == height * width and len(shell) == 2 * (height + width)
    component = mesh.tetrahedron(next(iter(cells))).component()
    replacement = R.Triangulation3()
    boundary_map = {}
    for tet in component.tetrahedra():
        if tet.index() in cells:
            continue
        copy = replacement.newTetrahedron()
        for slot in range(4):
            boundary_map[tet.index(), slot] = copy

    cone_faces = defaultdict(list)
    for index, slot in shell:
        cell = replacement.newTetrahedron()
        boundary_map[index, slot] = cell
        labels = cells[index].copy()
        labels[slot] = -1  # The new cone vertex.
        for side in range(4):
            if side != slot:
                cone_faces[face_key(labels, side)].append((cell, labels, side))
    for (left, a, i), (right, b, j) in cone_faces.values():
        gluing = [j if k == i else b.index(a[k]) for k in range(4)]
        left.join(i, right, R.Perm4(*gluing))

    # Boundary corners retain their original tetrahedron slots. This also
    # replays an exterior pairing between two parameter boundary faces.
    for (index, slot), cell in boundary_map.items():
        old = mesh.tetrahedron(index)
        gluing = old.adjacentGluing(slot)
        mate = old.adjacentTetrahedron(slot).index(), gluing[slot]
        if (index, slot) < mate:
            cell.join(slot, boundary_map[mate], gluing)
    assert replacement.size() == component.size() - len(cells) + len(shell)
    assert replacement.isValid() and replacement.isSphere()
    return replacement, boundary_map


def ordered_marks(source, images, joins, schedule):
    roots, terminals, green = [], [], {}
    for time, ((tet, _, terminal, _, slot), _) in enumerate(joins):
        terminals.append(tet.vertex(terminal).index())
        green[schedule[time]] = tet.vertex(slot).index()
        branch_roots = set()
        for old in source.tetrahedra():
            fields = old.description().split()
            if 'lowerclock' not in fields or 'on' in fields or old.index() not in images:
                continue
            pos = fields.index('lowerclock')
            row, tip_slot, rim_slot = map(int, fields[pos + 1:])
            if row in (8 + 23 * time, 14 + 23 * time):
                surviving = images[old.index()]
                assert surviving.vertex(rim_slot) == tet.vertex(terminal)
                branch_roots.add(surviving.vertex(tip_slot).index())
        root, = branch_roots
        roots.append(root)
    marks = roots + terminals + [green[row] for row in sorted(green)]
    assert len(set(marks)) == 6
    return marks


def fixtures(height, schedule):
    source = run(height, *schedule)
    result, images = crush(source, height, schedule)
    _, joins = reconnect(result, images, source, schedule, height)
    rows = (49, 53, 54, 58)
    cells = bank_join(source, images, height, rows)
    coned, boundary_map = cone_boundary(result, cells, height, len(rows))
    main = result.tetrahedron(next(iter(cells))).component()
    repaired = result.triangulateComponents()[main.index()]
    # Component extraction keeps the old tetrahedron and corner orders.
    indices = sorted(t.index() for t in main.tetrahedra())
    ordinal = {index: i for i, index in enumerate(indices)}
    repaired_marks, coned_marks = [], []
    for vertex in ordered_marks(source, images, joins, schedule):
        before, after = set(), set()
        for corner in result.vertex(vertex).embeddings():
            index, slot = corner.tetrahedron().index(), corner.vertex()
            before.add(repaired.tetrahedron(ordinal[index]).vertex(slot).index())
            for side in range(4):
                if side != slot and (index, side) in boundary_map:
                    after.add(boundary_map[index, side].vertex(slot).index())
        first, = before
        second, = after
        repaired_marks.append(first)
        coned_marks.append(second)
    return (repaired, repaired_marks), (coned, coned_marks)


def image_vertex(source, target, iso, vertex):
    corner = source.vertex(vertex).embedding(0)
    index = corner.tetrahedron().index()
    return target.tetrahedron(iso.simpImage(index)).vertex(iso.facetPerm(index)[corner.vertex()]).index()


if __name__ == '__main__':
    for height in (3, 4):
        first = fixtures(height, (50, 55))
        second = fixtures(height, (55, 50))
        for stage, (a, marks_a), (b, marks_b) in zip(('repaired', 'coned'), first, second, strict=True):
            iso, = a.findAllIsomorphisms(b)
            assert [image_vertex(a, b, iso, v) for v in marks_a] == marks_b
            print(height, stage, a.size(), 'unique isomorphism fixes all six ordered stations')
