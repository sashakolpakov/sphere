"""Check the actual tips, new axes and linked numerical spokes of a two-panel sweep."""

from functools import partial

from verify_crossed_ear_portal import incident_faces
from verify_mirrored_clock_disks import cochain
from verify_on_demand_guarded_ear_wedges import construct, private_site, tetrahedron
from verify_printed_pair_on_private_radial_pages import local_move
from verify_repeated_radial_splices import R, link_data


def edge_in(tet, names, a, b):
    corners = {tet.vertex(j).index(): j for j in range(4)}
    return tet.edge(corners[names[a]], corners[names[b]]).index()


def flip_panel(tri, names, guard, tip, midpoint):
    (face,) = (
        tri.triangle(i)
        for i in incident_faces(tri, names, (guard, tip, midpoint))
        if {em.simplex().vertex(em.face()).index() for em in tri.triangle(i).embeddings()}
        == {names["v"], names["m"]}
    )
    moved = local_move(tri, names, partial(tri.pachner, face))
    assert moved is not None
    return moved


def register_sectors(tri, names, tip, axes):
    link, inclusion, labels = link_data(tri, names[tip])
    boundary = set()
    for edge in link.edges():
        em = edge.embedding(0)
        i = em.simplex().index()
        tet = tri.tetrahedron(inclusion.simpImage(i))
        p = inclusion.facetPerm(i)
        a, b = (p[em.vertices()[j]] for j in (0, 1))
        if tet.edge(a, b).index() in axes:
            boundary.add(edge.index())
    assert len(boundary) == 2
    unseen = set(range(link.size()))
    sectors = []
    while unseen:
        queue = [next(iter(unseen))]
        faces = set(queue)
        while queue:
            face = link.triangle(queue.pop())
            for j in range(3):
                if face.edge(j).index() in boundary:
                    continue
                other = face.adjacentTriangle(j).index()
                if other not in faces:
                    faces.add(other)
                    queue.append(other)
        unseen -= faces
        directions = {
            link.triangle(i).vertex(j).index() for i in faces for j in range(3)
        }
        sectors.append(sum(labels[v] == names["rear_mid"] for v in directions))
    return sorted(sectors)


def check_slot(base, names, schedule, slot, row):
    tri = R.Triangulation3(base)
    left, tip, right = private_site(slot)
    h = f"h{row}"
    guards = (left, right)
    for anchor in ("m", "v"):
        panels = [tetrahedron(tri, names, (anchor, h, tip, g)) for g in guards]

        def edges(a, b):
            return {edge_in(tet, names, a, b) for tet in panels}

        assert len(edges(h, tip)) == 2
        if anchor == "v":
            assert len(edges(anchor, tip)) == 1
        else:
            common_front = len(edges(anchor, tip)) == 1
        assert len(edges(anchor, h)) == (2 if anchor == "m" else 1)

    for g in guards:
        names = flip_panel(tri, names, g, tip, h)
    axes = {
        edge_in(tetrahedron(tri, names, ("v", "m", h, g)), names, "v", "m")
        for g in guards
    }
    assert len(axes) == 2
    if common_front:
        assert register_sectors(tri, names, tip, axes) == [1, 1]
    vector = []
    for source, _ in schedule:
        reader = names[private_site(source)[1]]
        forbidden = {names["rear_mid"], reader}
        induced = [
            edge
            for edge in tri.edges()
            if all(edge.vertex(j).index() in forbidden for j in (0, 1))
        ]
        assert len(induced) == 2 and all(not e.isLoop() for e in induced)
        assert not any(
            all(face.vertex(j).index() in forbidden for j in range(3))
            for face in tri.triangles()
        )
        meridian = cochain(tri, forbidden)
        vector.append(len(axes & meridian) % 2)
    assert vector[row] == 1
    if common_front:
        assert sum(vector) == 1
    return common_front, "".join(map(str, vector))


def verify(order, other=None):
    tri, names, schedule, _, _ = construct(order, other)
    local_disks = 0
    vectors = []
    for row, pair in enumerate(schedule):
        results = [check_slot(tri, names, schedule, slot, row) for slot in pair]
        assert results[0] == results[1]
        local_disks += sum(disk for disk, _ in results)
        vectors.append(results[0][1])
    return len(schedule) * 2, local_disks, vectors


if __name__ == "__main__":
    hamiltonian = verify([0, 2, 4, 1, 3])
    assert hamiltonian == (8, 6, ["1000", "0100", "0011", "0001"])
    short_target = verify([2, 0, 1], [1, 2, 0])
    assert short_target == (12, 2, ["0" * i + "1" * (6 - i) for i in range(6)])
    print("Hamiltonian slots, two-triangle disks and linking vectors", hamiltonian)
    print("Short-target slots, two-triangle disks and linking vectors", short_target)
