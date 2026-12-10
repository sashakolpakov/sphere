"""Exact local Regina check of a buffered polygon cap replacement.

Old: W * (H * C_m).  Select window edges ab and cd in cyclic order,
with both remaining old rim arcs of length at least two.  New top:
rectangle abcd (diagonal ac), plus separate fans on the polygon sectors
b...c and d...a.  Cone that disk from the SAME W.

Checks literal W*C_m interface, native balls, exact +2 tetrahedra,
physical daughter fan edges, a fixed lower continuation, and repeated
replacement inside the two daughter fans.  No compression 2-handle
or global repeated-output routing assertion is made.

Run, for example:
  PYTHONPATH=/tmp/tetra-regina-runtime /opt/homebrew/bin/python3.14 \
    worklogs/verify_buffered_cap_tile.py
"""

import argparse
import json
from collections import defaultdict

try:
    import regina as R
    R.Triangulation3
except AttributeError:
    from regina import engine as R


def cycle_edges(cycle):
    return list(zip(cycle, cycle[1:] + cycle[:1]))


def fan_ball(cycle, tip, backing='W'):
    assert len(cycle) >= 3 and len(set(cycle)) == len(cycle)
    return [(backing, tip, a, b) for a, b in cycle_edges(cycle)]


def tile(cycle, window_a, window_c, prefix='D', backing='W'):
    """Return new cells, daughter (tip,cycle) pairs, and rectangle cells."""
    m = len(cycle)
    # Rotate the first window to 0--1; the second is k--(k+1).
    order = cycle[window_a:] + cycle[:window_a]
    k = (window_c-window_a) % m
    assert 3 <= k <= m-3, (m, k)  # Both old residual arcs >=2 edges.
    a, b, c, d = order[0], order[1], order[k], order[k+1]
    first = order[1:k+1]
    second = order[k+1:] + order[:1]
    assert len(first) >= 3 and len(second) >= 3
    assert set(first).isdisjoint(second)
    assert set(first) | set(second) == set(cycle)
    daughters = [(prefix+'0', first), (prefix+'1', second)]
    rectangle = [(backing, a, b, c), (backing, a, c, d)]
    cells = rectangle + [cell for tip, rim in daughters
                         for cell in fan_ball(rim, tip, backing)]
    assert len(cells) == m+2
    return cells, daughters, rectangle


def native(cells):
    """Glue only equal named triangles, recording all affine face maps."""
    tri = R.Triangulation3()
    faces = defaultdict(list)
    for i, row in enumerate(cells):
        assert len(row) == len(set(row)) == 4
        tri.newTetrahedron()
        for f in range(4):
            faces[frozenset(row[j] for j in range(4) if j != f)].append((i,f))
    for names, occurrences in faces.items():
        assert len(occurrences) in (1,2), (names, occurrences)
        if len(occurrences) == 1:
            continue
        (i,f),(j,g) = occurrences
        perm = [g if x == f else cells[j].index(cells[i][x]) for x in range(4)]
        assert sorted(perm) == list(range(4))
        tri.tetrahedron(i).join(f, tri.tetrahedron(j), R.Perm4(*perm))
    assert tri.isValid() and tri.isOrientable() and tri.isConnected()
    # Named corners have neither unintended identifications nor splits.
    name_to_vertices = defaultdict(set)
    vertex_to_names = defaultdict(set)
    for i,row in enumerate(cells):
        for corner,name in enumerate(row):
            vertex = tri.tetrahedron(i).vertex(corner).index()
            name_to_vertices[name].add(vertex)
            vertex_to_names[vertex].add(name)
    assert all(len(v) == 1 for v in name_to_vertices.values())
    assert all(len(v) == 1 for v in vertex_to_names.values())
    return tri, faces


def boundary_faces(faces):
    return {names for names, occurrences in faces.items() if len(occurrences) == 1}


def physical_edge(tri, cells, x, y):
    hits = [tri.tetrahedron(i).edge(R.Edge3.edgeNumber[row.index(x)][row.index(y)])
            for i,row in enumerate(cells) if x in row and y in row]
    assert hits and len({edge.index() for edge in hits}) == 1
    return hits[0]


def check_daughter(tri, cells, tip, cycle, backing='W'):
    expected = {frozenset(row) for row in fan_ball(cycle, tip, backing)}
    support = [row for row in cells if tip in row]
    assert {frozenset(row) for row in support} == expected
    assert len(support) == len(cycle)
    daughter, faces = native(support)
    assert daughter.isBall()
    wanted_boundary = {frozenset((pole,a,b)) for pole in (backing,tip)
                       for a,b in cycle_edges(cycle)}
    assert boundary_faces(faces) == wanted_boundary
    axis = physical_edge(tri, cells, backing, tip)
    assert not axis.isBoundary() and axis.degree() == len(cycle)
    # The actual pairings around the axis are precisely the rim cycle.
    for vertex in cycle:
        uses = [(i,row.index(next(x for x in row
                                if x not in (backing,tip,vertex))))
                for i,row in enumerate(cells)
                if {backing,tip,vertex} <= set(row)]
        assert len(uses) == 2
        (i,f),(j,g) = uses
        assert tri.tetrahedron(i).adjacentTetrahedron(f).index() == j
        assert tri.tetrahedron(i).adjacentGluing(f)[f] == g
    return axis.index()


def lower_scaffold(cells, cycle, backing='W'):
    """Attach the same passive ball along the whole lower disk."""
    passive = fan_ball(cycle, 'O', backing)
    count = len(cells)
    total = cells + passive
    tri, _ = native(total)
    assert tri.isBall()
    record = []
    for local,row in enumerate(passive):
        i = count+local
        for f in range(4):
            other = tri.tetrahedron(i).adjacentTetrahedron(f)
            if other is None:
                record.append((local,f,'boundary'))
                continue
            perm = tri.tetrahedron(i).adjacentGluing(f)
            j = other.index()
            for x in range(4):
                if x != f:
                    assert total[j][perm[x]] == row[x]
            if j < count:
                assert row[f] == 'O'
                record.append((local,f,'tile',tuple(sorted(row[x] for x in range(4) if x != f))))
            else:
                record.append((local,f,'passive',j-count,tuple(perm[x] for x in range(4))))
    return record


def check_case(m, first, second, name, recurse=False):
    cycle = [f'v{i}' for i in range(m)]
    old = fan_ball(cycle, 'H')
    new, daughters, rectangle = tile(cycle, first, second)
    old_tri, old_faces = native(old)
    new_tri, new_faces = native(new)
    assert old_tri.isBall() and new_tri.isBall()
    assert old_tri.size() == m and new_tri.size() == m+2
    assert old_tri.countVertices() == m+2
    assert new_tri.countVertices() == m+3
    lower = {frozenset(('W',a,b)) for a,b in cycle_edges(cycle)}
    assert {face for face in boundary_faces(old_faces) if 'W' in face} == lower
    assert {face for face in boundary_faces(new_faces) if 'W' in face} == lower
    assert len(boundary_faces(old_faces)) == 2*m
    assert len(boundary_faces(new_faces)) == 2*m+2
    axes = [check_daughter(new_tri,new,tip,rim) for tip,rim in daughters]
    assert len(set(axes)) == 2
    assert lower_scaffold(old,cycle) == lower_scaffold(new,cycle)

    repeat_count = 0
    if recurse:
        for number,(tip,rim) in enumerate(daughters):
            if len(rim) < 6:
                continue
            replacement, grandchildren, _ = tile(rim,0,3,prefix=f'G{number}.')
            before = len(new)
            old_rectangle_cells = [row for row in rectangle if row in new]
            new = [row for row in new if tip not in row] + replacement
            assert len(new) == before+2
            assert all(row in new for row in old_rectangle_cells)
            tri, faces = native(new)
            assert tri.isBall()
            assert {face for face in boundary_faces(faces) if 'W' in face} == lower
            for child,child_rim in grandchildren:
                check_daughter(tri,new,child,child_rim)
            assert lower_scaffold(old,cycle) == lower_scaffold(new,cycle)
            repeat_count += 1
    return dict(name=name, rim_edges=m, windows=[first,second],
                old_tetrahedra=m, new_tetrahedra=m+2, delta=2,
                daughter_rim_edges=[len(rim) for _,rim in daughters],
                old_and_new_balls=True, literal_lower_interface=True,
                fixed_passive_scaffold=True, daughter_replacements=repeat_count)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json', action='store_true', help='Print all checked fields.')
    args = parser.parse_args()
    fixtures = [
        (6,0,3,'minimal_buffer',False),
        (7,0,3,'unequal_2_3_arcs',False),
        (101,0,3,'unequal_2_97_arcs',True),
        (101,73,76,'rotated_unequal_windows',True),
        (18,0,9,'both_daughters_reused',True),
    ]
    # Consecutive logical sides: each side has two interior guard sites,
    # and its selected window joins those sites rather than coarse ends.
    for lengths in ([3,3,3,3],[3,17,4,9]):
        assert all(length >= 3 for length in lengths)
        fixtures.append((sum(lengths),1,lengths[0]+1,
                         'consecutive_logical_sides_'+str(lengths),True))
    results = [check_case(*fixture) for fixture in fixtures]
    if args.json:
        print(json.dumps(results,indent=2))
    else:
        for result in results:
            print(f"PASS {result['name']}: {result['old_tetrahedra']} -> "
                  f"{result['new_tetrahedra']} tets; daughter rims "
                  f"{result['daughter_rim_edges']}; "
                  f"{result['daughter_replacements']} daughter replacements")
    print(f"PASS {len(results)} local fixtures; no compression-handle claim.")


if __name__ == '__main__':
    main()
