"""Join the working outward guard's two physical AC rails."""
from verify_binding_pending_marker import (
    tri as default_tri, rs as default_rows, p, l, r, w, z, qn, actual,
    physical_edge, exact, replace_patch,
)
from verify_open_pair_bridge import R, switch


def register_r(tri, rows, rear_marker):
    front = exact(rows, ('A', 'U+', r, w))
    fine = physical_edge(tri, rows, front, r, w)
    working, = [em.simplex().index() for em in fine.embeddings()
                if set(rows[em.simplex().index()]) == {'A', 'C', r, w}]
    outer = exact(rows, ('A', 'C', rear_marker, r))
    for pole in ('A', 'C'):
        assert physical_edge(tri, rows, working, pole, r) == physical_edge(tri, rows, outer, pole, r)
    assert physical_edge(tri, rows, working, 'A', 'C') != physical_edge(tri, rows, outer, 'A', 'C')
    switch(tri, rows, (working, rows[working].index(w)), (outer, rows[outer].index(rear_marker)), 'A', r)
    edge = physical_edge(tri, rows, working, 'A', 'C')
    assert edge == physical_edge(tri, rows, outer, 'A', 'C')
    true = actual(tri)
    def sites(name, *roles):
        return {true[i][row.index(name)] for i, row in enumerate(rows) if {name, *roles} <= set(row)}
    assert len(sites(w)) == 1 and sites(w, qn) == sites(w, 'A', 'U+', r)
    assert sites(r, qn).isdisjoint(sites(r, rear_marker)) and len(sites(r)) == 2
    assert sites(r, rear_marker) == sites(r, 'A', 'U+', w) == sites(r, 'C', 'U-', w)
    assert tri.isSphere()
    return edge.index()


tri = R.Triangulation3(default_tri)
rs = [row[:] for row in default_rows]
global_ac = register_r(tri, rs, z)
if __name__ == '__main__':
    print(dict(tetrahedra=tri.size(), working_global_AC=global_ac, uncut_data_site=w))
