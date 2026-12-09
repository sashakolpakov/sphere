"""Trace two first-live receipt germs through the marked two-parity spatial chart."""
from verify_doubled_fan_pair_merger import replace_patch
from verify_forced_switch_port_order import actual, exact, switch_at
from verify_open_pair_bridge import initial, physical_edge
from verify_opposite_marked_register import mark_opposite
from verify_refined_passive_bridge import install_pages


def star(tri, rows, i, tag):
    row = rows[i]
    children = [[tag] + row[:j] + row[j+1:] for j in range(4)]
    return replace_patch(tri, rows, [i], children)[:2]


def check():
    tri, rows, paths = initial([7]*8)
    tri, rows = install_pages(tri, rows, paths)
    sites = (paths[3][0], paths[3][-1])
    native_arms = (paths[2][-2:], paths[4][:2])
    for j, (g, arm, pole) in enumerate(zip(sites, native_arms, ('B2', 'B4'))):
        # The old receipt is present before the first aperture cuts. Its
        # incoming germ lies in the D-positive tetrahedron of the live arm.
        i, = [t for t, row in enumerate(rows)
              if {'A', *arm} <= set(row) and any(z.startswith('D') for z in row)]
        tri, rows = star(tri, rows, i, 'oldQ'+str(j))
        i = exact(rows, ('T+', 'U+', pole, g))
        tri, rows = star(tri, rows, i, 'oldM'+str(j))

    for k in (1, 3, 5):
        tri, rows = switch_at(tri, rows, paths, k, marked=True)
    for k in (2, 4, 6):
        # The ordinary opposite implementation includes cap vertices. For
        # these two receipts no old or new track uses either opposite cap.
        tri, rows, _ = mark_opposite(tri, rows, paths, k, shield=True)

    num = actual(tri)

    def ids(tag):
        return {r[names.index(tag)] for names, r in zip(rows, num) if tag in names}

    def one(tag):
        value, = ids(tag)
        return value

    def neighbours(v):
        return {w for row in num if v in row for w in row if w != v}

    def proven_edge(v, w):
        edges = {physical_edge(tri, num, t, v, w).index()
                 for t, row in enumerate(num) if {v, w} <= set(row)}
        edge, = edges
        return edge

    caps = ids('event3.L0')
    q_new = one('event3.Q0')
    small, = caps & neighbours(q_new)
    large, = caps - {small}
    outside = []
    inside = []
    for j, g in enumerate(sites):
        q, m = one('oldQ'+str(j)), one('oldM'+str(j))
        live, = ids(g) & neighbours(q)
        central, = ids(g) & neighbours(m)
        z = one('event3.Z'+str(j))
        assert len(ids(g)) == 3 and live != central
        assert central in neighbours(one('T+'))
        proven_edge(one('T+'), m)
        for v, w in ((q, live), (live, z), (z, small), (m, central), (central, large)):
            proven_edge(v, w)
        outside.append((q, live, z))
        inside.append((m, central))

    outer_path = (*outside[0], small, *reversed(outside[1]))
    inner_path = (*inside[0], large, *reversed(inside[1]))
    assert len(set(outer_path + inner_path)) == len(outer_path + inner_path)
    new_guard, = ids(paths[2][-2]) & neighbours(q_new)
    proven_edge(q_new, new_guard)
    assert tri.isSphere()
    return dict(tetrahedra=tri.size(), outer_edges=len(outer_path)-1,
                inner_edges=len(inner_path)-1, distinct_guard_daughters=3,
                new_receipt_guard=paths[2][-2])


if __name__ == '__main__':
    print(check())
