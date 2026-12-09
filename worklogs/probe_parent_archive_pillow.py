"""Inspect direct source-Q/temporal-T ports before the front shield.

This is a diagnostic, not an asserted enrichment construction.
"""
from verify_open_pair_bridge import initial, switch, occurrence, disk_inflate, physical_edge
from verify_refined_passive_bridge import install_pages, refined_pillow
from verify_stellar_marked_page_fold import marked_fold

tri, rows, paths = initial([7, 7, 8, 7, 8, 7])
tri, rows = install_pages(tri, rows, paths)
x, y = paths[1][0], paths[1][-1]
centre, _ = refined_pillow(tri, rows, x, y)
for pole, sign in [('A', '+'), ('C', '-')]:
    face = [pole, x, y]
    switch(tri, rows, occurrence(tri, rows, face, 'U' + sign),
           centre[frozenset(face)][0], pole, x)
axis = disk_inflate(tri, rows, ['B0', x, y, 'B2'])
cell, = [i for i, row in enumerate(rows) if set(row) == {'A', 'U+', *paths[0][-2:]}]
live = tri.tetrahedron(cell).vertex(rows[cell].index(x)).index()
tri, rows, info = marked_fold(tri, rows, axis, x, y, 'B0', 'B2', live, prefix='source.')

for u in ['U+', 'U-']:
    by_edge = {}
    for t, row in enumerate(rows):
        for b in ['B0', 'B2']:
            if {u, b} <= set(row):
                e = physical_edge(tri, rows, t, u, b)
                by_edge[e.index()] = e
    for e in by_edge.values():
        sectors = []
        for em in e.embeddings():
            t = em.simplex().index()
            sectors.append((t, [rows[t][em.vertices()[j]] for j in [2, 3]]))
        names = {z for _, zz in sectors for z in zz}
        if any(z.startswith('source.Q') for z in names):
            print('Q rail', u, e.index(), e.degree(), 'T?', names & {'T+', 'T-'}, flush=True)
            print(sectors, flush=True)
