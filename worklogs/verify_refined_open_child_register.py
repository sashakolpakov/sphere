"""Check the refined passive trunk of the first class-zero spatial merger."""
from collections import defaultdict
from verify_doubled_fan_pair_merger import join_named, replace_patch
from verify_open_pair_bridge import disk_inflate, initial, occurrence, physical_edge, switch
from verify_refined_passive_bridge import install_pages, refined_pillow


def check(widths):
    tri, names, paths = initial(widths)
    tri, names = install_pages(tri, names, paths)
    left, gap, right = paths[:3]
    x, y = gap[0], gap[-1]
    central, _ = refined_pillow(tri, names, x, y)
    for pole, temporal in [('A', 'U+'), ('C', 'U-')]:
        face = [pole, x, y]
        switch(tri, names, occurrence(tri, names, face, temporal),
               central[frozenset(face)][0], pole, x)
    axis = disk_inflate(tri, names, ['B0', x, y, 'B2'])
    tri.tetrahedron(axis[0]).unjoin(3)
    tri.tetrahedron(axis[3]).unjoin(3)
    join_named(tri, names, (axis[0], 3), (axis[2], 2), {'B0': 'B2'})
    join_named(tri, names, (axis[3], 3), (axis[5], 2), {'B2': 'B0'})
    assert tri.isSphere()
    corners = [[tri.tetrahedron(i).vertex(j).index() for j in range(4)]
               for i in range(tri.size())]
    def vertex(i, label):
        return corners[i][names[i].index(label)]
    def original_flank(pole, first, second):
        rows = [i for i, row in enumerate(names) if {pole, first, second} <= set(row)
                and any(name.startswith('D') for name in row)]
        assert len(rows) == 1
        return rows[0]
    arms = []
    pole_ids = set()
    for path in (left, right):
        sites = []
        for first, second in zip(path, path[1:]):
            i = original_flank('A', first, second)
            j = original_flank('C', first, second)
            assert [vertex(i, z) for z in (first, second)] == [vertex(j, z) for z in (first, second)]
            if sites:
                assert sites[-1] == vertex(i, first)
            else:
                sites.append(vertex(i, first))
            sites.append(vertex(i, second))
            pole_ids.add((vertex(i, 'A'), vertex(j, 'C')))
        arms.append(sites)
    assert len(pole_ids) == 1
    a, c = pole_ids.pop()
    b, up, um = [vertex(axis[0], s) for s in ('B0', 'U+', 'U-')]
    replacement = [[u, b, vertex(i, x), vertex(i, y)]
                   for i in (axis[1], axis[4]) for u in (up, um)]
    tri, cells, _ = replace_patch(tri, corners, axis, replacement)
    assert tri.isSphere()
    by_set = defaultdict(list)
    for i, row in enumerate(cells):
        by_set[frozenset(row)].append(i)
    def cell(*vertices):
        hits = by_set[frozenset(vertices)]
        assert len(hits) == 1, (vertices, hits)
        return hits[0]
    def edge(i, u, v):
        return physical_edge(tri, cells, i, u, v).index()
    def match(i, j, face):
        missing = [k for k, v in enumerate(cells[i]) if v not in face]
        assert len(missing) == 1
        assert tri.tetrahedron(i).adjacentTetrahedron(missing[0]).index() == j
        assert set(cells[i]) & set(cells[j]) == set(face)
    rim = arms[0] + arms[1]
    active = set()
    for u, v in ((a, up), (up, b), (b, um), (um, c)):
        rails = {edge(cell(u, v, l, r), u, v) for l, r in zip(rim, rim[1:])}
        assert len(rails) == 1
        active.update(rails)
    assert len(active) == 4
    trunk = set()
    checked = 0
    for path, arm in zip((left, right), arms):
        for k, station in enumerate(path[1:-1], 1):
            v = arm[k]
            hname = 'H' + station
            incident = [i for i, row in enumerate(names) if hname in row and 'A' in row
                        and 'C' in row and any(z.startswith('D') for z in row)]
            assert len(incident) == 2
            h = vertex(incident[0], hname)
            owner = []
            for i in incident:
                assert vertex(i, hname) == h
                d = vertex(i, next(z for z in names[i] if z.startswith('D')))
                owner.append(d)
                trunk.add(edge(cell(d, h, a, c), a, c))
            for p, temporal in ((a, up), (c, um)):
                face = [h, p, v]
                i, j = [cell(d, *face) for d in owner]
                match(i, j, face)
                page_radial = edge(i, p, v)
                for neighbour in (arm[k - 1], arm[k + 1]):
                    assert edge(cell(p, temporal, v, neighbour), p, v) == page_radial
            match(cell(owner[0], h, a, c), cell(owner[1], h, a, c), [h, a, c])
            checked += 1
    xo, yo = arms[0][-1], arms[1][0]
    candidates = [i for i, row in enumerate(names) if set(row) == {'H' + x, 'A', x, y}
                  and vertex(i, x) == xo and vertex(i, y) == yo]
    assert len(candidates) == 1
    hx = vertex(candidates[0], 'H' + x)
    witnesses = [i for i, row in enumerate(names) if set(row) == {'H' + x, 'H' + y, 'A', y}
                 and vertex(i, 'H' + x) == hx and vertex(i, y) == yo]
    assert len(witnesses) == 1
    hy = vertex(witnesses[0], 'H' + y)
    cap = cell(hx, hy, a, c)
    trunk.add(edge(cap, a, c))
    for p, temporal in ((a, up), (c, um)):
        flank = cell(hx, p, xo, yo)
        side = cell(hx, hy, p, yo)
        match(flank, cell(p, temporal, xo, yo), [p, xo, yo])
        match(flank, side, [hx, p, yo])
        match(side, cap, [hx, hy, p])
    assert len(trunk) == 1 and active.isdisjoint(trunk)
    return dict(tetrahedra=tri.size(), joined_edges=len(rim)-1, physical_active_rails=4,
                physical_passive_trunk=next(iter(trunk)), unqueried_internal_pages=checked,
                retired_gap_cells=5)


if __name__ == '__main__':
    print(check([3, 7, 4, 5, 11, 8, 5, 9]))
