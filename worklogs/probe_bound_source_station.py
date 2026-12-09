"""Test whether binding an old H station retains a readable source loop.

An exploratory local probe; failures are printed as failures, not theorems.
"""
import regina as R
from verify_open_pair_bridge import initial, physical_edge, occurrence, switch, disk_inflate
from verify_refined_passive_bridge import install_pages, refined_pillow
from verify_stellar_marked_page_fold import marked_fold


def run(side):
    tri, rows, paths = initial([7, 7, 8, 7, 8, 7])
    tri, rows = install_pages(tri, rows, paths)
    x, y = paths[1][0], paths[1][-1]
    h = 'H' + x
    ds = sorted({z for row in rows if h in row for z in row if z.startswith('D')})
    d = ds[side]
    t, = [i for i, row in enumerate(rows) if set(row) == {d, h, 'A', 'C'}]
    e = physical_edge(tri, rows, t, d, 'C')
    fids = [tri.tetrahedron(t).triangle(rows[t].index(z)).index() for z in ['A', h]]
    ports = []
    for f in fids:
        j, = [j for j, em in enumerate(e.embeddings())
              if em.simplex().triangle(em.vertices()[3]).index() == f]
        ports.append(j)
    endpoints = {tri.tetrahedron(t).vertex(rows[t].index(z)).index() for z in [h, 'A']}
    size = tri.size()
    assert tri.zeroTwoMove(e, *ports) and tri.isSphere()
    fresh, = [tri.tetrahedron(size).edge(k) for k in range(6)
              for ed in [tri.tetrahedron(size).edge(k)]
              if {ed.vertex(j).index() for j in [0, 1]} == endpoints]
    assert fresh.degree() == 2
    legal = tri.hasCollapseEdge(fresh)
    print('arch', side, 'collapse legal', legal, flush=True)
    if not legal:
        return
    assert tri.collapseEdge(fresh) and tri.size() == size and tri.isSphere()
    oldloop = physical_edge(tri, rows, t, h, 'A')
    print('old loop', oldloop.isLoop(), oldloop.degree(), flush=True)
    assert oldloop.isLoop()
    centre, _ = refined_pillow(tri, rows, x, y)
    print('refined pillow', tri.size(), tri.isSphere(), flush=True)
    for pole, sign in [('A', '+'), ('C', '-')]:
        face = [pole, x, y]
        switch(tri, rows, occurrence(tri, rows, face, 'U' + sign),
               centre[frozenset(face)][0], pole, x)
    axis = disk_inflate(tri, rows, ['B0', x, y, 'B2'])
    cell, = [i for i, row in enumerate(rows) if set(row) == {'A', 'U+', *paths[0][-2:]}]
    live = tri.tetrahedron(cell).vertex(rows[cell].index(x)).index()
    tri, rows, info = marked_fold(tri, rows, axis, x, y, 'B0', 'B2', live, prefix='source.')
    print('fold', tri.size(), tri.isSphere(), flush=True)
    def ids(z):
        return {tri.tetrahedron(i).vertex(row.index(z)).index()
                for i, row in enumerate(rows) if z in row}
    print('vertices', {z: ids(z) for z in [h, 'A', 'C', x, y, 'Hx2']}, flush=True)
    for i, row in enumerate(rows):
        if {h, 'A', 'C'} <= set(row):
            print('HAC', i, row,
                  [tri.tetrahedron(i).vertex(j).index() for j in range(4)],
                  'AC', physical_edge(tri, rows, i, 'A', 'C').index(), flush=True)
    edges = {}
    for i, row in enumerate(rows):
        if {h, 'A'} <= set(row):
            ed = physical_edge(tri, rows, i, h, 'A')
            edges[ed.index()] = ed
    for ed in edges.values():
        print('HA', ed.index(), ed.isLoop(), ed.degree(),
              [(em.simplex().index(), rows[em.simplex().index()]) for em in ed.embeddings()], flush=True)


if __name__ == '__main__':
    import traceback
    for side in [0, 1]:
        try:
            run(side)
        except Exception:
            traceback.print_exc()
