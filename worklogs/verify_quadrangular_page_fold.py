"""Check the ten-cell page ball and its actual two-page complementary fold."""
from collections import defaultdict
import regina as R
from verify_doubled_fan_pair_merger import (
    from_cells, join_named, labels_after_identifications, edge_inventory,
)


def page_ball_cells():
    cells = []
    for bank in ('L', 'R'):
        x, y = 'x' + bank, 'y' + bank
        cells.extend([[x, 'U', 'A0', 'C0'], [x, 'U', 'C0', 'V'],
                      ['U', 'V', x, y],
                      [y, 'U', 'A1', 'C1'], [y, 'U', 'C1', 'V']])
    return cells


def check():
    cells = page_ball_cells()
    faces = defaultdict(list)
    ball = R.Triangulation3()
    for i, row in enumerate(cells):
        ball.newTetrahedron()
        for f in range(4):
            faces[tuple(sorted(row[:f] + row[f+1:]))].append((i, f))
    boundary = []
    for face, occurrences in faces.items():
        if len(occurrences) == 2:
            join_named(ball, cells, *occurrences)
        else:
            assert len(occurrences) == 1
            boundary.append(face)
    assert ball.isValid() and ball.isOrientable() and ball.isBall()
    assert len(boundary) == 16 and ball.size() == 10
    assert list(edge_inventory(ball, cells, 'U', 'V').values()) == [6]
    expected_boundary = set()
    for bank in ('L', 'R'):
        x, y = 'x' + bank, 'y' + bank
        expected_boundary.update(tuple(sorted(t)) for t in (
            [x, 'U', 'A0'], [x, 'A0', 'C0'], [x, 'C0', 'V'],
            ['U', x, y], ['V', x, y],
            [y, 'U', 'A1'], [y, 'A1', 'C1'], [y, 'C1', 'V']))
    assert set(boundary) == expected_boundary

    # The outside ball is an independent cone on the full marked boundary.
    closed_cells = cells + [['O', *face] for face in boundary]
    tri = from_cells(closed_cells)
    assert tri.size() == 26 and tri.isSphere()
    before = labels_after_identifications(tri, closed_cells)[1]
    assert len(set(before.values())) == len(before)
    pages = []
    for side in (0, 1):
        page = []
        for face in (['U', 'A' + str(side), 'C' + str(side)],
                     ['U', 'C' + str(side), 'V']):
            occ = faces[tuple(sorted(face))]
            assert len(occ) == 2
            by_bank = {}
            for i, f in occ:
                bank = 'L' if any(name.endswith('L') for name in cells[i]) else 'R'
                by_bank[bank] = (i, f)
            assert set(by_bank) == {'L', 'R'}
            page.append(by_bank)
            i, f = by_bank['L']
            tri.tetrahedron(i).unjoin(f)
        pages.append(page)
    assert tri.isValid() and tri.isBall()
    for first, second in zip(*pages):
        for bank in ('L', 'R'):
            join_named(tri, closed_cells, first[bank], second[bank],
                       {'A0': 'A1', 'C0': 'C1'})
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
    after = labels_after_identifications(tri, closed_cells)[1]
    assert after['A0'] == after['A1'] and after['C0'] == after['C1']
    assert len(set(after.values())) == len(after) - 2
    for first, second in ((('U', 'A0'), ('U', 'A1')),
                          (('A0', 'C0'), ('A1', 'C1')),
                          (('C0', 'V'), ('C1', 'V'))):
        e0 = edge_inventory(tri, closed_cells, *first)
        e1 = edge_inventory(tri, closed_cells, *second)
        assert len(e0) == len(e1) == 1 and set(e0) == set(e1)
    assert sorted(edge_inventory(tri, closed_cells, 'U', 'V').values()) == [3, 3]
    assert all(tri.hasPachner(tri.edge(i))
               for i in edge_inventory(tri, closed_cells, 'U', 'V'))
    return dict(inserted_ball=10, boundary_triangles=16, closed_sphere=26,
                merged_vertex_pairs=2, daughter_axis_degrees=(3, 3),
                retained_distinct_station_banks=4)


if __name__ == '__main__':
    print(check())
