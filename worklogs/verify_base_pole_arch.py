"""Check old-side gate banks after zero-cell source-pole mergers within one base."""
from verify_forced_switch_port_order import actual, exact
from verify_open_pair_bridge import initial, physical_edge
from verify_refined_passive_bridge import install_pages


def merge_at(tri, rows, g, left, right):
    h = 'H' + g
    occurrences = [exact(rows, (h, g, 'A', d)) for d in (left, right)]
    rail = physical_edge(tri, rows, occurrences[0], h, g)
    stations = []
    poles = set()
    for i, d in zip(occurrences, (left, right)):
        tet, row = tri.tetrahedron(i), rows[i]
        assert physical_edge(tri, rows, i, h, g) == rail
        cut = tet.triangle(row.index('A'))
        station, = [k for k, emb in enumerate(rail.embeddings())
                    if emb.simplex().triangle(emb.vertices()[3]) == cut]
        stations.append(station)
        poles.add(tet.vertex(row.index(d)).index())
    assert len(poles) == 2
    old = tri.size()
    assert tri.zeroTwoMove(rail, *stations)
    tet = tri.tetrahedron(old)
    new, = [tet.edge(k) for k in range(6)
            if {tet.edge(k).vertex(j).index() for j in (0, 1)} == poles]
    assert tri.hasCollapseEdge(new) and tri.collapseEdge(new)
    assert tri.size() == old and tri.isSphere()
    banks = [{physical_edge(tri, rows, i, h, g).index() for i, row in enumerate(rows)
              if {h, g, p} <= set(row) and any(z.startswith('D') for z in row)}
             for p in ('A', 'C')]
    assert all(len(bank) == 1 for bank in banks) and banks[0].isdisjoint(banks[1])


def page_banks(tri, rows, g, d):
    corners = actual(tri)
    h = 'H' + g
    t = exact(rows, ('A', 'C', h, d))
    pole = corners[t][rows[t].index(d)]
    spokes = {}
    cuts = set()
    for u, v in (('A', 'C'), ('A', g), ('C', g)):
        i = exact(rows, (u, v, d, h))
        for w in (u, v):
            e = physical_edge(tri, rows, i, w, d).index()
            assert spokes.setdefault(w, e) == e
        cuts.add(tri.tetrahedron(i).triangle(rows[i].index(h)).index())
    assert len(cuts) == len(set(spokes.values())) == 3
    remaining = {i for i, row in enumerate(corners) if pole in row}
    banks = []
    while remaining:
        todo = [remaining.pop()]
        found = set(todo)
        while todo:
            i = todo.pop()
            tet = tri.tetrahedron(i)
            for f in range(4):
                if corners[i][f] == pole or tet.triangle(f).index() in cuts:
                    continue
                j = tet.adjacentTetrahedron(f).index()
                if j in remaining:
                    remaining.remove(j)
                    found.add(j)
                    todo.append(j)
        banks.append({z for i in found for z in rows[i] if z.startswith('Hs0.')})
    assert len(banks) == 2
    return banks


def check():
    tri, rows, paths = initial([7, 7, 7, 7])
    tri, rows = install_pages(tri, rows, paths)
    points = paths[0][1:-1]
    for j, g in enumerate(points):
        merge_at(tri, rows, g, f'D{j}', f'D{j+1}')
    for j, g in enumerate(points):
        for side in (0, 1):
            split = j + side
            expected = [{'H'+z for z in points[:split]}, {'H'+z for z in points[split:]}]
            got = page_banks(tri, rows, g, f'D{j+side}')
            assert set(map(frozenset, got)) == set(map(frozenset, expected))
    return dict(merged=len(points), pages=2*len(points), cells=tri.size(), sphere=tri.isSphere())


if __name__ == '__main__':
    print(check())
