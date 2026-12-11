"""Compare the cap sides with the surviving green slot in the true Zw-edge link."""

from collections import defaultdict

from verify_released_disk_marked_bypass import bypass
from verify_sparse_rear_hub_reset import access_chart, contract, mark_vertices


def upper_arm(mesh, disk, arms):
    """The rim edge link is a circle cut by one annulus and one cap triangle."""
    faces = [mesh.tetrahedron(i).triangle(k) for i, k in disk]
    annulus, cap = faces[0], faces[-4]
    (rim_id,) = {annulus.edge(i).index() for i in range(3)} & {
        cap.edge(i).index() for i in range(3)
    }
    adj = defaultdict(set)
    for emb in mesh.edge(rim_id).embeddings():
        tet, p = emb.tetrahedron(), emb.vertices()
        for i in (2, 3):
            face = tet.triangle(p[i])
            if face != annulus and face != cap:
                adj[tet.index()].add(tet.adjacentTetrahedron(p[i]).index())
    (start,) = [t.index() for t in mesh.tetrahedra() if t.description() == "front 2"]
    seen, todo = {start}, [start]
    while todo:
        new = adj[todo.pop()] - seen
        seen.update(new)
        todo.extend(new)
    # In either cap-side prism the third stair tetrahedron is the arm
    # witness; reverse its two internal stair faces to reach the cap base.
    sides = [
        mesh.tetrahedron(i).adjacentTetrahedron(1).adjacentTetrahedron(2)
        for i, _, _ in arms
    ]
    assert {t.index() for t in sides} == {
        e.tetrahedron().index() for e in cap.embeddings()
    }
    (selected,) = [i for i, t in enumerate(sides) if t.index() in seen]
    return selected


def check(n, green, anchor, private_tip):
    source, disk, fixed, arms = access_chart(
        n, green, private_anchor=anchor, private_tip=private_tip
    )
    front_side = upper_arm(source, disk, arms)
    old_tip = source.tetrahedron(arms[front_side][0]).vertex(arms[front_side][2])
    tip_corners = [
        (s.index(), j)
        for s in source.tetrahedra()
        for j in range(4)
        if s.vertex(j) == old_tip
    ]
    tri, merged, marked, kept = bypass(source, disk, fixed, arms, pole_passage=True)
    rows = {
        te.description(): tri.tetrahedron(kept[te.index()])
        for te in source.tetrahedra()
        if te.index() in kept and te.description().startswith("rear ")
    }
    (upper_tip,) = {
        tri.tetrahedron(kept[i]).vertex(k).index() for i, k in tip_corners if i in kept
    }
    old_marks = [tri.edge(i) for i in marked]
    endpoints = mark_vertices(old_marks)
    assert upper_tip in (endpoints[0], endpoints[-1])
    upper_first = endpoints[0] == upper_tip
    z, w = (rows[f"rear {green + 1}"].vertex(i) for i in (0, 1))
    (t,) = [merged.vertex(i) for i in (0, 1) if merged.vertex(i) != z]
    (axis,) = [
        e
        for e in tri.edges()
        if {e.vertex(i).index() for i in (0, 1)} == {w.index(), t.index()}
    ]
    assert axis.degree() == 4
    marks, rows = contract(tri, axis, old_marks, rows)
    trail = mark_vertices(marks)
    z = rows[f"rear {green + 1}"].vertex(0)
    (rear,) = {row.edge(0).index() for row in rows.values()}
    places = trail.index(z.index())
    near = trail[places - 1], trail[places + 1]
    green_vertex = rows[f"rear {green}"].vertex(2).index()
    material = {row.vertex(i).index() for row in rows.values() for i in (2, 3)}
    assert material.isdisjoint(near)
    ring = []
    for em in tri.edge(rear).embeddings():
        value = em.tetrahedron().vertex(em.vertices()[2]).index()
        if value in near or value in material:
            ring.append(value)
    (where,) = [
        i
        for i, x in enumerate(ring)
        if x in near and ring[i - 1] == ring[(i + 1) % len(ring)] == green_vertex
    ]
    assert ring[where] == near[0 if upper_first else 1]
    return near.index(ring[where])


if __name__ == "__main__":
    from collections import Counter

    for n, green, samples in (
        (24, 12, [(a, b) for a in range(1, 8) for b in range(2, 7)]),
        (36, 17, [(4, 5)]),
        (40, 27, [(4, 5)]),
        (64, 32, [(4, 5)]),
    ):
        names = Counter(check(n, green, a, b) for a, b in samples)
        print(
            f"{n} rim slots: upper arm at green in {sum(names.values())} charts; "
            f"first arm {names[0]}, last arm {names[1]}"
        )
