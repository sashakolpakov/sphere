"""Put a fresh immutable AC page inside the repaired pending connector."""
from verify_data_side_binding_arch import (
    data_tri, data_rows, R, actual, physical_edge, exact, replace_patch, p, l, r, w, qn,
)

tri = R.Triangulation3(data_tri)
rs = [row[:] for row in data_rows]
num = actual(tri)
rear = exact(rs, ['A', 'C', l, r])
left = exact(rs, ['A', 'U+', *p[0][-3:-1]])
right = exact(rs, ['A', 'U+', *p[2][1:3]])
for label, cell in ((l, left), (r, right)):
    assert num[rear][rs[rear].index(label)] == num[cell][rs[cell].index(label)]
    assert physical_edge(tri, rs, rear, 'A', label) == physical_edge(tri, rs, cell, 'A', label)
source = next(i for i, row in enumerate(rs) if {'A', 'C', 'H'+w} <= set(row))
assert physical_edge(tri, rs, rear, 'A', 'C') == physical_edge(tri, rs, source, 'A', 'C')

roles = {name: num[rear][j] for j, name in enumerate(rs[rear])}
z = 'pending_Z'
roles[z] = tri.countVertices()
new_rows = [[z]+rs[rear][:j]+rs[rear][j+1:] for j in range(4)]
before = tri.size()
tri, _, _ = replace_patch(tri, num, [rear], [[roles[name] for name in row] for row in new_rows])
rs = [row for i, row in enumerate(rs) if i != rear] + new_rows
assert tri.size() == before+3 and tri.isSphere()
num = actual(tri)
ac_cells = [i for i, row in enumerate(rs) if {'A', 'C', z} <= set(row)]
assert len(ac_cells) == 2
faces = {tri.tetrahedron(i).triangle(next(j for j, name in enumerate(rs[i])
                                        if name not in {'A', 'C', z})).index() for i in ac_cells}
assert len(faces) == 1
ac, = {physical_edge(tri, rs, i, 'A', 'C').index() for i in ac_cells}
assert ac == physical_edge(tri, rs, source if source < rear else source-1, 'A', 'C').index()
tips = [rs[em.simplex().index()][em.vertices()[2]] for em in tri.edge(ac).embeddings()]
zi, = [i for i, name in enumerate(tips) if name == z]
assert {tips[(zi-1) % len(tips)], tips[(zi+1) % len(tips)]} == {l, r}
zr, = {num[i][rs[i].index(r)] for i in ac_cells if r in rs[i]}
tag_r = {num[i][rs[i].index(r)] for i, row in enumerate(rs) if {qn, r} <= set(row)}
assert tag_r == {zr}
print(dict(tetrahedra=tri.size(), pending_page=next(iter(faces)),
           same_global_AC=ac, link_neighbours=(l, z, r), same_tag_r=True))
