"""Clone complete non-index row stars while retaining each indexed row core.

This checks the occurrence-level enrichment, not a new size-growth estimate.
"""
from random import Random
import regina as R

from verify_doubled_fan_pair_merger import join_named
from verify_retained_clone_core import describe, read, vertex_names
from verify_sparse_join_pruning import check as prune


def edges_named(tri, rows, a, b):
    return {tri.tetrahedron(i).edge(row.index(a), row.index(b)).index()
            for i, row in enumerate(rows) if a in row and b in row}


def clone_row(tri, row, fresh, column_ends):
    rows, kinds = read(tri)
    selected = {i for i, names in enumerate(rows)
                if row in names and kinds[i] != 'index'}
    fixed = [i for i, names in enumerate(rows)
             if row in names and kinds[i] == 'index']
    assert len(fixed) == 2 and selected
    seams = []
    excluded = set()
    for i in selected:
        tet = tri.tetrahedron(i)
        for f in range(4):
            if rows[i][f] == row:
                continue
            neighbour = tet.adjacentTetrahedron(f)
            if neighbour.index() in selected:
                continue
            assert neighbour.index() in fixed
            opposite = tet.adjacentGluing(f)[f]
            x, y = [name for j, name in enumerate(rows[i]) if j != f and name != row]
            seams.append((i, f, neighbour.index(), opposite, x, y))
            excluded.update(((i, f), (neighbour.index(), opposite)))
    assert len(seams) == 4
    boundary_names = {x for *_, a, b in seams for x in (a, b)}
    assert len(boundary_names) == 4 and set(column_ends) <= boundary_names

    out = R.Triangulation3()
    newrows = []
    for i, names in enumerate(rows):
        new = [fresh if i in selected and x == row else x for x in names]
        newrows.append(new)
        describe(out.newTetrahedron(), new, kinds[i])
    for i in range(tri.size()):
        for f in range(4):
            if (i, f) in excluded or out.tetrahedron(i).adjacentTetrahedron(f) is not None:
                continue
            old = tri.tetrahedron(i)
            mate = old.adjacentTetrahedron(f)
            out.tetrahedron(i).join(f, out.tetrahedron(mate.index()), old.adjacentGluing(f))

    first = out.size()
    side_faces = {}
    for i, f, j, h, x, y in seams:
        k = out.size()
        names = [row, fresh, x, y]
        newrows.append(names)
        describe(out.newTetrahedron(), names, 'collar')
        join_named(out, newrows, (k, 0), (i, f))
        join_named(out, newrows, (k, 1), (j, h))
        for opposite in (2, 3):
            tip = names[5-opposite]
            if tip in side_faces:
                join_named(out, newrows, (k, opposite), side_faces.pop(tip))
            else:
                side_faces[tip] = (k, opposite)
    assert not side_faces and out.isSphere()
    vertex_names(out)

    collar = out.tetrahedron(first)
    axis = collar.edge(2, 3)
    outer, inner = collar.triangle(1), collar.triangle(0)
    p, = [i for i in range(3) if outer.edge(i) == axis]
    q, = [i for i in range(3) if inner.edge(i) == axis]
    before = out.size()
    assert out.move02(outer, p, inner, q)
    registry = vertex_names(out)
    for i in (before, before+1):
        tet = out.tetrahedron(i)
        describe(tet, [registry[tet.vertex(j).index()] for j in range(4)], f'core:{row}')
    core = collar.edge(0, 1)
    assert core.degree() == 4

    u, v = column_ends
    other = boundary_names - set(column_ends)
    expected = {frozenset((u, v, owner, tip)) for owner in (row, fresh) for tip in other}
    for direction in (0, 1):
        candidate = R.Triangulation3(out)
        assert candidate.fourFourMove(candidate.edge(core.index()), direction)
        registry = vertex_names(candidate)
        cells = [tet for tet in candidate.tetrahedra() if not tet.description()]
        names = [[registry[tet.vertex(j).index()] for j in range(4)] for tet in cells]
        if {frozenset(x) for x in names} != expected:
            continue
        for tet, label in zip(cells, names):
            describe(tet, label, 'portal')
        assert candidate.size() == tri.size()+6 and candidate.isSphere()
        return candidate
    raise AssertionError('The specified column-end portal was not produced')


def check():
    g, t = 11, 9
    rng = Random(20261210)
    chosen = [rng.sample(range(g), 2) for _ in range(t)]
    tri, rows, _, _ = prune(g, t, chosen, rng.sample(range(g), g), return_state=True)
    initial = tri.size()
    for tet, names in zip(tri.tetrahedra(), rows):
        describe(tet, names, 'index' if g in names and g+1 in names else 'old')
    original_index = [tuple(names) for names, kind in zip(*read(tri)) if kind == 'index']
    assert len(original_index) == g
    rows, kinds = read(tri)
    marks = []
    for column, marked in enumerate(chosen):
        for source in marked:
            cell = next(i for i, names in enumerate(rows)
                        if kinds[i] != 'index' and source in names and g+column in names)
            marks.append((cell, rows[cell].index(source), rows[cell].index(g+column), source, column))
    owners = list(range(g))
    for row in range(g):
        fresh = g+t+row
        tri = clone_row(tri, row, fresh, (g, g+1))
        owners[row] = fresh
        rows, kinds = read(tri)
        assert [tuple(names) for names, kind in zip(rows, kinds) if kind == 'index'] == original_index
        assert tri.size() == initial+6*(row+1)
        vertex_names(tri)
        for old in range(row+1):
            e, = edges_named(tri, rows, old, owners[old])
            edge = tri.edge(e)
            assert edge.degree() == 2
            assert all(kinds[em.simplex().index()] == f'core:{old}' for em in edge.embeddings())
        # These original cells survive all collar moves; the same old corners
        # transport each chosen physical incidence even if parallel edges exist.
        actual_marks = set()
        for cell, a, b, source, column in marks:
            assert rows[cell][a] == owners[source] and rows[cell][b] == g+column
            actual_marks.add(tri.tetrahedron(cell).edge(a, b).index())
        assert len(actual_marks) == len(marks)
    return dict(rows=g, columns=t, initial=initial, final=tri.size(),
                indexed_cores=g, marked_incidences=sum(map(len, chosen)))


if __name__ == '__main__':
    print(check())
