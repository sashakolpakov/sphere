"""Check the triple slit links and the two true mP shores at an interior ear."""

from verify_crossed_ear_portal import (
    cap,
    cap_word,
    carry,
    incident_faces,
    prepare_ear,
    shores,
    sphere_chart,
    switch_ears,
)
from verify_crossing_ear_matchings import chart, ear
from verify_mirrored_clock_disks import linking, sides
from verify_mirrored_ear_unlink import confirm_disk, face_index, true_edges
from verify_repeated_radial_splices import R, bisect_map, cycle
from verify_single_cone_slit import insert_cone
from verify_split_guard_ear_sequence import routes_with_pole


def sew(tri, names, tips):
    cuts = [shores(tri, names, x) for x in tips]
    out = R.Triangulation3(tri)
    for s in cuts:
        i, p = s[1]
        out.tetrahedron(i).unjoin(p[3])
    for old, new in cycle(cuts):
        i, p = old[1]
        j, q = new[-1]
        out.tetrahedron(i).join(
            p[3], out.tetrahedron(j), R.Perm4(*(q[p.index(k)] for k in range(4)))
        )
    return out, carry(tri, out, names)


def triple():
    tri, names, _ = chart(8)
    roots = (0, 6, 15)
    for x in roots:
        names = prepare_ear(tri, names, tuple(f"q{i}" for i in range(x, x + 3)))
    out, labels = sew(tri, names, [f"q{x + 1}" for x in roots])
    assert out.size() == 147 and out.isValid() and out.isOrientable()
    assert out.homology().rank() == 4 and out.homology().countInvariantFactors() == 0
    assert {labels[f"q{x + 1}"] for x in roots} == {labels["q1"]}
    assert [
        out.vertex(labels[k]).buildLink().eulerChar() for k in ("m", "t", "q1")
    ] == [-2, -2, 2]
    (axis,) = true_edges(out, labels["m"], labels["t"])
    assert axis.degree() == 9
    assert len(true_edges(out, labels["m"], labels["q1"])) == 1
    assert [e.degree() for e in true_edges(out, labels["v"], labels["q1"])] == [4] * 3


def interior_seed():
    _, _, disk = chart(5)
    rim = [f"q{i}" for i in range(15)]
    outer = next(f for f in disk if f[:2] == ("H", "q6"))
    disk.remove(outer)
    guards = ("G0", "G1", "G2")
    for (a, b), (c, d) in zip(cycle(outer), cycle(guards)):
        disk.extend(((a, b, d), (a, d, c), (c, d, "P")))
    return sphere_chart(rim, disk)


def interior():
    guards = ("G0", "G1", "G2")
    tri, names = interior_seed()
    for face in (ear(0), ("G0", "P", "G1")):
        names = prepare_ear(tri, names, face)
    tri, names = switch_ears(tri, names, "q1", "P")
    start = tri.size()
    tri, names = cap_word(tri, names, "m", ("middle", "P"))
    for j, tag in ((0, "d0"), (2, "d1"), (4, "centre")):
        names[tag] = tri.tetrahedron(start + j).vertex(0).index()
    flags = next(routes_with_pole(tri, names, "t", ("middle", "q0", "H", "G0")))
    sphere = R.Triangulation3(tri)
    panels = [("t", i, (i + 1) % len(flags)) for i in range(len(flags))]
    insert_cone(sphere, panels, flags, check_closed=False)
    names = carry(tri, sphere, names)
    assert sphere.isSphere()

    one = face_index(sphere)
    h, p, a, b, c = [names[x] for x in ("middle", "P", *guards)]
    detours = [names[x] for x in ("d0", "d1")]
    faces = [
        one(h, a, b),
        one(h, a, p),
        one(h, b, p),
        *(one(h, p, z) for z in detours),
        *(one(names["centre"], y, z) for y in (h, p) for z in detours),
        one(p, a, c),
        one(p, b, c),
    ]
    confirm_disk(sphere, faces, {a, b, c})
    regions = sides(sphere, p, {f.index() for f in faces})
    m = names["m"]
    rays = [e.index() for e in true_edges(sphere, m, p)]
    assert len(rays) == 2 and regions[rays[0]].isdisjoint(regions[rays[1]])
    common = regions[next(iter(true_edges(sphere, names["v"], p))).index()]
    assert all(
        regions[e.index()] == common
        for x in ("v", "u", "k", "t")
        for e in true_edges(sphere, names[x], p)
    )
    private = next(regions[e] for e in rays if regions[e].isdisjoint(common))
    assert sum(s == private for s in regions.values()) == 1
    outer_edges = []
    for x, y in cycle([a, b, c]):
        (edge,) = true_edges(sphere, x, y)
        outer_edges.append(edge.index())
    assert abs(linking(sphere, ([a, b, c], outer_edges), ([m, p], rays))) == 1


def selected_waist(tri, names, pole, guards):
    target = {names[g] for g in guards}
    seams = {
        i
        for i in incident_faces(tri, names, (pole, "h", "P"))
        if target.intersection(
            e.simplex().vertex(e.face()).index() for e in tri.triangle(i).embeddings()
        )
    }
    assert len(seams) == 2
    flags = next(
        r
        for r in routes_with_pole(tri, names, pole, ("h", "P"))
        if {tri.tetrahedron(i).triangle(j).index() for i, j, _ in r} == seams
    )
    out = R.Triangulation3(tri)
    base = out.size()
    cap(out, flags, False, False)
    names = carry(tri, out, names)
    for j, tag in ((0, "d0"), (2, "d1"), (4, "apex")):
        names[pole + tag] = out.tetrahedron(base + j).vertex(0).index()
    return out, names


def mixed_packet():
    tri, names = interior_seed()
    for face in (ear(0), ear(1), ("G0", "P", "G1")):
        names = prepare_ear(tri, names, face)
    tri, names = sew(tri, names, ("q1", "q4", "P"))
    (axis,) = true_edges(tri, names["m"], names["t"])
    tri, transport, h = bisect_map(tri, axis)
    names = {k: transport[x] for k, x in names.items()}
    names["h"] = h
    tri, names = selected_waist(tri, names, "m", ("q3", "q5"))
    tri, names = selected_waist(tri, names, "t", ("q0", "q2"))
    for pole, guard in (("m", "q0"), ("t", "q3")):
        flags = next(routes_with_pole(tri, names, pole, ("h", guard, "H", "G0")))
        out = R.Triangulation3(tri)
        base = out.size()
        panels = [(pole, i, (i + 1) % len(flags)) for i in range(len(flags))]
        insert_cone(out, panels, flags, check_closed=False)
        names = carry(tri, out, names)
        names[pole + "Z"] = out.tetrahedron(base).vertex(0).index()
        tri = out
    assert tri.size() == 158 and tri.isSphere()
    one = face_index(tri)
    h, p, a, b, c = [names[x] for x in ("h", "P", "G0", "G1", "G2")]
    faces = [one(h, a, b), one(h, a, p), one(h, b, p), one(p, a, c), one(p, b, c)]
    for pole in ("m", "t"):
        detours = [names[pole + d] for d in ("d0", "d1")]
        faces.extend(one(h, p, d) for d in detours)
        faces.extend(one(names[pole + "apex"], z, d) for z in (h, p) for d in detours)
    confirm_disk(tri, faces, {a, b, c})
    removed = {f.index() for f in faces}
    sectors = sides(tri, p, removed)
    rays = [e.index() for e in true_edges(tri, names["v"], p)]
    assert len(rays) == 2 and sectors[rays[0]].isdisjoint(sectors[rays[1]])
    (contact,) = true_edges(tri, h, names["mZ"])
    assert len(sides(tri, h, removed)[contact.index()]) == 1
    edges = []
    for x, y in cycle([a, b, c]):
        (e,) = true_edges(tri, x, y)
        edges.append(e.index())
    assert abs(linking(tri, ([a, b, c], edges), ([names["v"], p], rays))) == 1


if __name__ == "__main__":
    triple()
    interior()
    mixed_packet()
    print("Verified the genus-two links and the eleven- and seventeen-face disks.")
