"""Track the three C-r midpoints that allow a fresh A-Q contraction."""
from verify_data_side_binding_arch import (
    base, base_rows, qn, r, w, l, p, R, actual, physical_edge, exact, edge_choices,
)
from verify_forced_switch_port_order import switch_at
from binding_guard_charts import cutstage, edge_star, subdivide_face
from verify_refined_opposite_page import fold_page


def prepare(arch_port):
    tri = R.Triangulation3(base)
    rows = [row[:] for row in base_rows]
    tracks = []
    for edge in edge_choices(tri, rows, 'C', r).values():
        ports = list(edge.embeddings())
        tips = [rows[em.simplex().index()][em.vertices()[2]] for em in ports]
        if qn in tips:
            tracks.append((edge, ports, tips))
    (edge, ports, tips), = tracks
    q_port, = [i for i, tip in enumerate(tips) if tip == qn]
    assert tips[arch_port] == 'A'
    size = tri.size()
    witnesses = [(ports[i].simplex().index(), ports[i].vertices()[2])
                 for i in (arch_port, q_port)]
    assert tri.zeroTwoMove(edge, arch_port, q_port)
    tips = {tri.tetrahedron(i).vertex(j).index() for i,j in witnesses}
    cell = tri.tetrahedron(size)
    fresh, = [e for e in (cell.edge(j) for j in range(6))
              if {e.vertex(i).index() for i in (0,1)} == tips]
    assert fresh.degree() == 2 and tri.collapseEdge(fresh) and tri.isSphere()

    v = 'vextra'
    for left, middle in ((r, v), (v, 'prew')):
        front = exact(rows, ('A','U+',left,w))
        edge = physical_edge(tri, rows, front, left, w)
        tri, rows = edge_star(tri, rows, edge, left, w, middle)
    rows = [['origH'+r if a == 'H'+r else a for a in row] for row in rows]
    anchor = exact(rows, ('A','C',l,r))
    tet = tri.tetrahedron(anchor)
    f = rows[anchor].index(l)
    neighbor = tet.adjacentTetrahedron(f).index()
    perm = tet.adjacentGluing(f)
    # At port 2 the actual A across this face has printed role Q; that
    # tetrahedron's remaining corner is the old A. Keep the physical corner
    # map when printing the pickup role, and identify the old AQ edge by its
    # unaffected w-end tetrahedra below.
    neighbor_roles = rows[neighbor][:]
    for j, role in enumerate(rows[anchor]):
        neighbor_roles[perm[j]] = 'guard_source_apex' if j == f else role
    rows[neighbor] = neighbor_roles
    tri, rows = subdivide_face(tri, rows, anchor, f, 'H'+r)
    rim = p[0][:-1]+[r,v,'prew']+p[2][2:]
    return cutstage(tri, rows, rim, [p[0][2],r,p[2][4],p[2][6]])


def check(arch_port):
    tri, rows, pieces = prepare(arch_port)
    for j in (1,3):
        tri, rows = switch_at(tri, rows, pieces, j, marked=True, guard_at_right=True)
    tri, rows, _ = fold_page(tri, rows, pieces, 2, working_source=True)
    assert tri.isSphere()
    verts = actual(tri)
    tag = 'old'+qn
    loop, = {physical_edge(tri, rows, i, 'A', tag).index()
             for i, row in enumerate(rows) if {'A', 'C', w, tag} == set(row)}
    incident = {em.simplex().index() for em in tri.edge(loop).embeddings()}
    def station_flags(role, cells):
        return {verts[i][rows[i].index(role)] for i in cells if role in rows[i]}
    loop_r = station_flags(r, incident)
    loop_w = station_flags(w, incident)
    central_r = station_flags(r, [i for i,row in enumerate(rows)
                                  if 'T+' in row or 'T-' in row])
    assert len(loop_r) == len(loop_w) == len(central_r) == 1
    assert loop_r.isdisjoint(central_r)
    h = 'H'+r
    tag_h = station_flags(h, incident)
    assert len(tag_h) == int(arch_port == 2)
    if tag_h:
        h_cells = [i for i,row in enumerate(rows)
                   if h in row and verts[i][row.index(h)] in tag_h]
        assert station_flags(r, h_cells) == loop_r
        rails = {physical_edge(tri, rows, i, 'A', 'C').index()
                 for i in h_cells if {'A','C'} <= set(rows[i])}
        assert len(rails) == 1
    print(dict(arch=arch_port, cells=tri.size(), AQ=loop, tagged_r=loop_r,
               central_r=central_r, guard_H=tag_h), flush=True)


if __name__ == '__main__':
    for arch_port in (2,6,8):
        check(arch_port)
