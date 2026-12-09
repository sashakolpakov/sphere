"""Build the one-corner marked tetrahedral ball and verify its four link disks."""
from collections import defaultdict
from itertools import combinations
from math import prod

import regina

from verify_vertex_merge import inverse, insert_arch


def orient(vertices, coordinates):
    a, b, c, d = [coordinates[v] for v in vertices]
    rows = [[p[i] - a[i] for i in range(3)] for p in (b, c, d)]
    det = sum((1 if (i - j) % 3 == 2 else -1) *
              prod(rows[r][col] for r, col in enumerate((i, j, 3 - i - j)))
              for i in range(3) for j in range(3) if i != j)
    assert det
    return tuple(vertices if det > 0 else (*vertices[:2], vertices[3], vertices[2]))


def subdivided_ball():
    outer = range(4)
    edges = list(combinations(outer, 2))
    faces = list(combinations(outer, 3))
    corners = [(0, 0, 0), (96, 0, 0), (0, 96, 0), (0, 0, 96)]
    coords = dict(enumerate(corners))
    for i in outer:
        coords[4+i] = tuple((x + 24) // 2 for x in corners[i])

    def average(ids):
        return tuple(sum(coords[i][j] for i in ids) // len(ids) for j in range(3))

    def middle(i, j):
        return 8 + edges.index((i, j))

    for i, j in edges:
        coords[middle(i, j)] = average((i, j, 4+i, 4+j))
    cells = [(4, 5, 6, 7)]
    for pos, face in enumerate(faces):
        center = 14 + pos
        inner = tuple(4 + i for i in face)
        coords[center] = average(face + inner)
        cells.extend((center, *cap) for cap in (face, inner))
        for i, j in combinations(face, 2):
            square = (i, j, 4+j, 4+i)
            for r in range(4):
                cells.append((center, middle(i, j), square[r], square[(r+1) % 4]))
    cells = [orient(cell, coords) for cell in cells]
    at = defaultdict(list)
    for n, cell in enumerate(cells):
        for f in range(4):
            at[tuple(sorted(v for h, v in enumerate(cell) if h != f))].append((n, f))
    table = [None] * (4 * len(cells))
    for face, pair in at.items():
        if len(pair) == 1:
            assert set(face) <= set(outer)
            continue
        (i, f), (j, g) = pair
        p = tuple(g if v == cells[i][f] else cells[j].index(v) for v in cells[i])
        table[4*i+f] = j, p
        table[4*j+g] = i, inverse(p)

    joins = [((4, 5, 6), 4, 5), ((4, 6, 7), 4, 6), ((4, 5, 7), 4, 7)]
    joins.extend(((middle(i, j), 4+i, 4+j), middle(i, j), 4+i) for i, j in edges)
    for pos, (i, j, _) in enumerate(faces):
        center = 14 + pos
        joins.append(((center, 4+i, 4+j), center, 4+i))
    joins.append(((0, middle(0, 1), 14), 0, middle(0, 1)))
    return table, cells, at, joins


def build(table):
    tri = regina.Triangulation3()
    tets = tri.newTetrahedra(len(table) // 4)
    for r, row in enumerate(table):
        if row is None:
            continue
        i, f = divmod(r, 4)
        j, p = row
        if r < 4*j + p[f]:
            tets[i].join(f, tets[j], regina.Perm4(*p))
    return tri


def finished_ball():
    table, cells, at, joins = subdivided_ball()
    assert len(cells) == 57 and len(joins) == 14
    shell = build(table)
    assert shell.isOriented() and shell.isBall() and shell.countVertices() == 18
    for face, x, y in joins:
        i, f = at[tuple(sorted(face))][0]
        x, y = cells[i].index(x), cells[i].index(y)
        tri = build(table)
        assert tri.tetrahedron(i).vertex(x) != tri.tetrahedron(i).vertex(y)
        table = insert_arch(table, i, f, x, y)
    return table, cells, at


def check_mixed_transversal():
    from mixed_cyclic_links import D, reduced_part, symbolic_sector
    from dessin_census import rotate

    def tetrads(matching):
        remaining = set(matching)
        projected = []
        while remaining:
            first = min(remaining)
            orbit = [first]
            remaining.remove(first)
            for dart in orbit:
                for other in (rotate(dart, 1), matching[dart]):
                    if other in remaining:
                        remaining.remove(other)
                        orbit.append(other)
            assert len(orbit) == 12
            corners = {x // 3 for x in orbit}
            assert len(corners) == 4
            projected.append(tuple(sorted(c % 12 for c in corners)))
        return sorted(projected)

    sphere, _ = symbolic_sector(3)
    sphere_types = tetrads({x: y for x, (y, _) in sphere.items()})
    symmetric_pairs = tetrads(reduced_part(D, 1, 6))
    assert sphere_types == [(0, 1, 2, 3), (4, 5, 6, 7), (8, 9, 10, 11)]
    assert symmetric_pairs == sorted([(0, 4, 9, 10), (2, 6, 8, 11), (1, 3, 5, 7)] * 2)
    assert all(sum(x in (0, 5, 8) for x in corners) == 1
               for corners in sphere_types + symmetric_pairs)
    print('Explicit shared corner transversal: types 0, 5, 8 on every sheet.')


def check():
    table, cells, at = finished_ball()
    ball = build(table)
    assert ball.isOriented() and ball.isValid() and ball.isBall()
    assert ball.countVertices() == ball.countBoundaryTriangles() == 4
    outer = {}
    for face, pair in at.items():
        if len(pair) == 1:
            i, f = pair[0]
            for v in face:
                outer[v] = ball.tetrahedron(i).vertex(cells[i].index(v))
    assert len({v.index() for v in outer.values()}) == 4
    for i in range(4):
        assert ball.tetrahedron(0).vertex(i) == outer[0]
        assert ball.tetrahedron(70).vertex(i) == outer[0]
    assert ball.tetrahedron(70).adjacentTetrahedron(0).index() < 57
    for v in outer.values():
        disk = v.buildLink()
        assert disk.isValid() and disk.isConnected() and disk.isOrientable()
        assert disk.eulerChar() == 1 and disk.countBoundaryComponents() == 1
        assert disk.countBoundaryEdges() == 3
    degrees = [outer[v].degree() for v in range(4)]
    assert degrees[1] == degrees[2] == degrees[3] and sum(degrees) == 4 * 71
    print(f'{len(cells)} shell tetrahedra, 14 arches, 71 total; '
          f'outer corner links have {degrees} triangles')
    print('Common marked face: tetrahedron 70, opposite corner 0, neighbor',
          ball.tetrahedron(70).adjacentTetrahedron(0).index())


if __name__ == '__main__':
    check()
    check_mixed_transversal()
