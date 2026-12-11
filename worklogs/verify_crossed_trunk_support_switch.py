"""Route a private edge path through the trunk support face and switch the two bank pairings."""

from itertools import pairwise

from verify_local_meridian_fan_edits import R
from verify_released_disk_marked_bypass import disk_crush, mark_tuple_path


def sphere_component(mesh, corner):
    """Extract a connected component and translate all its old tetrahedron indices."""
    if mesh.isConnected():
        return mesh, {i: i for i in range(mesh.size())}
    component = mesh.tetrahedron(corner).component()
    old = [t.index() for t in mesh.tetrahedra() if t.component() == component]
    result = mesh.triangulateComponents()[component.index()]
    mapping = {i: j for j, i in enumerate(old)}
    for i, j in mapping.items():
        for k in range(4):
            old_t = mesh.tetrahedron(i)
            new_t = result.tetrahedron(j)
            assert (
                mapping[old_t.adjacentTetrahedron(k).index()]
                == new_t.adjacentTetrahedron(k).index()
            )
            assert old_t.adjacentGluing(k) == new_t.adjacentGluing(k)
    return result, mapping


def starred_path(mesh, path, faces, chambers):
    """Protect the entire stars of the three new interior route points."""
    result, marks, face_map, _, old = mark_tuple_path(mesh, path, faces, chambers)
    route = [result.edge(i) for i in marks]
    pending = set()
    for a, b in pairwise(route):
        (middle,) = {a.vertex(i).index() for i in (0, 1)} & {
            b.vertex(i).index() for i in (0, 1)
        }
        pending.add(middle)
    cuts = {
        f.index()
        for f in result.triangles()
        if any(f.vertex(i).index() in pending for i in range(3))
    }
    buff, _, f_map, e_map, safe = mark_tuple_path(result, [], cuts, set())
    return (
        buff,
        [e_map[e] for e in marks],
        {i: f_map[j] for i, j in face_map.items() if j in f_map},
        {i: safe[j] for i, j in old.items() if j in safe},
    )


def support_switch(mesh, upper, cap_facet, banks):
    """Operate on a connected K-only sphere; return (sphere, path IDs, old carrier map).

    upper is the index of [Z,k,t,t]. Its facet cap_facet is [k,t,t].
    Each terminal bank reference contains its tetrahedron and (F,t,other,g) corners.
    """
    assert mesh.isConnected() and mesh.isSphere()
    up = mesh.tetrahedron(upper)
    face = up.triangle(cap_facet)
    (boundary,) = [face.edge(i) for i in range(3) if face.edge(i).isLoop()]
    terminal = boundary.vertex(0)
    (old_green,) = [face.vertex(i) for i in range(3) if face.vertex(i) != terminal]
    assert face.triangleType() == R.TriangleType.Cone
    prepared = []
    for ep in face.embeddings():
        te, pp = ep.tetrahedron(), ep.vertices()
        (k,) = [i for i in range(3) if te.vertex(pp[i]) == old_green]
        other = [i for i in range(3) if i != k]
        prepared.append((te, [pp[i] for i in (k, *other)], pp[3]))
    prepared.sort(key=lambda row: row[0] == up)
    lo, _, lof = prepared[0]
    lo.unjoin(lof)
    wedge = mesh.newTetrahedron()
    for miss, (tet, (k, t, tt), off) in enumerate(prepared):
        perm = [None] * 4
        perm[miss], perm[1 - miss], perm[2], perm[3] = off, k, t, tt
        wedge.join(miss, tet, R.Perm4(*perm))
    wedge.join(2, wedge, R.Perm4(2, 3))
    cap = lo.triangle(lof).index()
    green = wedge.vertex(0)
    (k,) = [i for i in range(4) if up.vertex(i) == green]
    support = up.triangle(k)
    archive = up.adjacentTetrahedron(k)
    d = archive.vertex(up.adjacentGluing(k)[k])
    path = [
        ("v", d.index()),
        ("t", archive.index()),
        ("f", support.index()),
        ("t", up.index()),
        ("v", green.index()),
    ]
    table, marks, f_map, old_map = starred_path(
        mesh, path, {support.index()}, {archive.index(), up.index()}
    )
    result, _, surviving = disk_crush(table, {f_map[cap]}, [])
    original = {i: surviving[j] for i, j in old_map.items() if j in surviving}
    (a, f, z, d, g), (b, ff, zz, dd, gg) = [
        (result.tetrahedron(original[i]), *params) for i, *params in banks
    ]
    cp = a.component().index()
    traces = []
    for q in marks:
        source = table.edge(q)
        images = {
            (surviving[ep.tetrahedron().index()], ep.edge())
            for ep in source.embeddings()
            if ep.tetrahedron().index() in surviving
            and result.tetrahedron(surviving[ep.tetrahedron().index()])
            .component()
            .index()
            == cp
        }
        assert images
        traces.append(images)
    left, right = a.adjacentTetrahedron(d), b.adjacentTetrahedron(dd)
    pa, pb = a.adjacentGluing(d), b.adjacentGluing(dd)
    perm = [None] * 4
    for i, j in zip((f, z, d, g), (ff, zz, dd, gg), strict=True):
        perm[i] = j
    join_banks = R.Perm4(*perm)
    close = pb * join_banks * pa.inverse()
    a.unjoin(d)
    b.unjoin(dd)
    assert result.triangulateComponents()[a.component().index()].isBall()
    a.join(d, b, join_banks)
    assert result.triangulateComponents()[a.component().index()].isBall()
    left.join(pa[d], right, close)
    assert all(c.isSphere() for c in result.triangulateComponents())
    sphere, cmap = sphere_component(result, a.index())
    route = []
    for refs in traces:
        (edge,) = {
            sphere.tetrahedron(cmap[i]).edge(j).index() for i, j in refs if i in cmap
        }
        route.append(edge)
    return sphere, route, {i: cmap[j] for i, j in original.items() if j in cmap}


def one_packet(height):
    from verify_paired_bank_corridor import bank_columns
    from verify_paired_hole_cap_union import cap_data
    from verify_paired_hole_closed_meridian_exchange import (
        edge_ref,
        exterior_rows,
        refill_closed,
        two_holes,
    )

    triang, trunk, exterior = two_holes(height, archive_branch=False)
    source, _ = refill_closed(triang, trunk, exterior, height, return_mesh=True)
    rows, caps = cap_data(source)
    upper = exterior_rows(source)
    x = upper[6][0].vertex(3)
    middle = edge_ref(upper[6])
    faces = {f.index() for f in caps.values()}
    for em in middle.embeddings():
        te = em.tetrahedron()
        (xi,) = [i for i in range(4) if te.vertex(i) == x]
        faces.add(te.triangle(xi).index())
    te, ti, ui, _, _ = rows[2]
    terminal, private = te.vertex(ti), te.vertex(ui)
    (tip,) = [
        f
        for f in source.triangles()
        if sum(f.vertex(i) == terminal for i in range(3)) == 2
        and any(f.vertex(i) == private for i in range(3))
    ]
    (up,) = [
        ep
        for ep in tip.embeddings()
        if ep.tetrahedron().vertex(ep.vertices()[3]).degree() > 8
    ]
    old, cut_facet = up.tetrahedron().index(), up.vertices()[3]
    bank = bank_columns(source, height)
    first, _, surviving = disk_crush(source, faces, [])
    sphere, cmap = sphere_component(first, surviving[old])
    initial = {i: cmap[j] for i, j in surviving.items() if j in cmap}
    registered = [(initial[c[-1][0]], *c[-1][1:]) for c in bank]
    result, route, final = support_switch(sphere, initial[old], cut_facet, registered)
    ids = {i: final[j] for i, j in initial.items() if j in final}
    ed = [{result.edge(e).vertex(i).index() for i in range(2)} for e in route]
    assert len(set.union(*ed)) == 5 and all(len(a & b) == 1 for a, b in pairwise(ed))
    (d,) = ed[0] - ed[1]
    (shadow,) = ed[-1] - ed[-2]
    te, _, _, dv, _ = rows[0]
    assert result.tetrahedron(ids[te.index()]).vertex(dv).index() == d
    retained = set()
    for left, right in zip(*bank, strict=True):
        a, f, z, other, g = left
        b, ff, zz, oth, gg = right
        ta, tb = result.tetrahedron(ids[a]), result.tetrahedron(ids[b])
        retained.update((ta.index(), tb.index()))
        assert ta.triangle(other) == tb.triangle(oth)
        glue = ta.adjacentGluing(other)
        assert [glue[i] for i in (f, z, other, g)] == [ff, zz, oth, gg]
        assert ta.vertex(g).index() != shadow
        assert ta.edge(R.Edge3.edgeNumber[z][g]).degree() == 4
    assert not any(
        em.tetrahedron().index() in retained
        for e in route
        for em in result.edge(e).embeddings()
    )
    return result.size(), [result.edge(i).degree() for i in route]


if __name__ == "__main__":
    for height in (1, 2, 3, 5):
        print(height, *one_packet(height))
