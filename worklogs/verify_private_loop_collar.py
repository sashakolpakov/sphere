"""Test a collar whose two ends are archived on a private physical loop.

Equal true endpoint names are not taken to imply a single working rail.
"""
import regina as R
from verify_doubled_fan_pair_merger import from_cells, replace_patch
from verify_open_pair_bridge import physical_edge


def check(width, total):
    assert 2 <= width < total-1
    transverse = ['A', 'U', 'B', 'V', 'C']
    rim = [f'z{i}' for i in range(total)]
    cells = [[a, b, x, y]
             for a, b in zip(transverse, transverse[1:]+transverse[:1])
             for x, y in zip(rim, rim[1:]+rim[:1])]
    tri = from_cells(cells)
    assert tri.isSphere()
    original_size = tri.size()
    path = rim[:width+1]
    left, right = path[0], path[-1]
    removed = [i for i, row in enumerate(cells)
               if row[:2] == ['U', 'B'] and row[2] in path[:-1]]
    collar = [[a, b, x, y] for a, b in [('U', 'm'), ('m', 'B')]
              for x, y in zip(path, path[1:])]
    collar += [['m', 'U', 'B', end] for end in (left, right)]
    tri, cells, _ = replace_patch(tri, cells, removed, collar)
    assert tri.isSphere() and tri.size() == original_size+width+2
    caps = [i for i, row in enumerate(cells)
            if row == ['m', 'U', 'B', left] or row == ['m', 'U', 'B', right]]
    tri, cells, first = replace_patch(tri, cells, caps,
            [['m', 'B', left, right], ['m', 'U', left, right],
             ['B', 'U', left, right]])
    old_core_cell = first[0]
    removed = first[1:]
    kept_old_core = sum(i not in removed for i in range(old_core_cell))
    tri, cells, new = replace_patch(tri, cells, removed,
            [['m', 'B', 'U', left], ['m', 'B', left, right],
             ['m', 'B', right, 'U']])
    assert tri.isSphere()
    old_edge = physical_edge(tri, cells, kept_old_core, 'm', 'B')
    new_edge = physical_edge(tri, cells, new[0], 'm', 'B')
    assert old_edge.index() != new_edge.index()
    assert old_edge.degree() == width+1 and new_edge.degree() == 3
    if not tri.hasCollapseEdge(old_edge):
        return dict(width=width, total=total, old_degree=old_edge.degree(),
                    new_degree=new_edge.degree(), raw_old_collapse=False)
    old_support = {e.tetrahedron().index() for e in old_edge.embeddings()}
    exterior = [(tri.tetrahedron(i), row) for i, row in enumerate(cells)
                if i not in old_support]
    loop_cell = tri.tetrahedron(new[0]); loop_row = cells[new[0]]
    support = [(tet, row) for tet, row in exterior
               if tet.index() in new or
               ('U' in row and 'm' in row and 'B' not in row
                and len(set(row) & set(path)) == 2)]
    assert tri.collapseEdge(old_edge)
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
    loop = loop_cell.edge(R.Edge3.edgeNumber[loop_row.index('m')][loop_row.index('B')])
    assert loop.isLoop()
    local = R.Triangulation3()
    local_ids = {tet.index(): i for i, (tet, _) in enumerate(support)}
    for _ in support:
        local.newTetrahedron()
    boundary = []
    for i, (tet, row) in enumerate(support):
        for f in range(4):
            other = tet.adjacentTetrahedron(f)
            if other.index() in local_ids:
                if local.tetrahedron(i).adjacentTetrahedron(f) is None:
                    local.tetrahedron(i).join(f, local.tetrahedron(local_ids[other.index()]),
                                               tet.adjacentGluing(f))
            else:
                boundary.append(tuple(sorted('B' if v == 'm' else v
                                for k, v in enumerate(row) if k != f)))
    expected = [tuple(sorted([p, x, y])) for p in ('U', 'B')
                for x, y in zip(path, path[1:])]
    expected += [tuple(sorted(['U', 'B', end])) for end in (left, right)]
    assert sorted(boundary) == sorted(expected)
    assert local.isValid() and local.isBall() and local.size() == width+3
    rails = set()
    for tet, row in exterior:
        if 'U' in row and (('m' in row and 'B' not in row) or
                          ('B' in row and 'm' not in row)):
            pole = 'm' if 'm' in row else 'B'
            if len(set(row) & set(rim)) == 2:
                rails.add(tet.edge(R.Edge3.edgeNumber[row.index('U')][row.index(pole)]).index())
    return dict(width=width, total=total, raw_old_collapse=True,
                tetrahedra=tri.size(), original_size=original_size,
                loop_degree=loop.degree(), working_U_B_rails=len(rails),
                relative_ball_cells=local.size(), boundary_faces=len(boundary))


if __name__ == '__main__':
    for width, total in [(3, 9), (7, 13), (31, 40)]:
        print(check(width, total))
