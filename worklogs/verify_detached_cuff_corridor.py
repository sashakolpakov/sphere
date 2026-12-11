"""Cuff-to-cuff face corridors after detaching the measured path from the rear pole."""

from collections import deque

from verify_crossed_trunk_support_switch import sphere_component
from verify_green_gap_limb_linking import signed_edge
from verify_sparse_rear_hub_reset import detached_chart, grow


def detached_cuff_corridor(n=24, green=12, *, clear_front=True):
    """Return (sphere, tet_path, face_path, (green_cuff, red_cuff), positions, named_rows).

    Each oriented cuff entry is an (edge index, sign) pair. positions picks one
    entry of each cuff in its corresponding end tetrahedron. named_rows maps
    the original front/rear/mount descriptions to tetrahedra in the returned
    connected sphere. clear_front excludes every tetrahedron incident to F or Z.
    """
    mesh, original_rows, marks, dormant = detached_chart(n, green)
    sphere, old_to_new = sphere_component(mesh, original_rows["rear 8"].index())
    rows = {name: old_to_new[t.index()] for name, t in original_rows.items()}
    assert len(marks) == 46 and max(edge.degree() for edge in marks) == 3
    assert sum(edge.degree() for edge in marks) == 136
    cuffs = [
        [
            signed_edge(sphere.tetrahedron(rows[f"{kind} {i}"]), 2, 3)
            for i in range(2, 6)
        ]
        for kind in ("front", "rear")
    ]
    return find_cuff_corridor(sphere, rows, cuffs, dormant, clear_front=clear_front)


def find_cuff_corridor(sphere, rows, cuffs, dormant, *, clear_front=True, exclude=()):
    """Find the two cuff-edge occurrences in an existing detached parameter sphere."""
    dormant = set(dormant)
    front = sphere.tetrahedron(rows[f"front {min(dormant)}"])
    prohibited = {rows[f"{kind} {i}"] for kind in ("front", "rear") for i in dormant}
    prohibited.update(exclude)
    if clear_front:
        poles = {front.vertex(i).index() for i in (0, 1)}
        prohibited.update(
            t.index()
            for t in sphere.tetrahedra()
            if any(t.vertex(k).index() in poles for k in range(4))
        )
    for i in dormant:
        before = sphere.tetrahedron(rows[f"front {i}"])
        after = sphere.tetrahedron(rows[f"rear {i}"])
        assert before.adjacentTetrahedron(0) == after
    stars = [
        {
            emb.tetrahedron().index(): j
            for j, (i, _) in enumerate(cuff)
            for emb in sphere.edge(i).embeddings()
            if emb.tetrahedron().index() not in prohibited
        }
        for cuff in cuffs
    ]
    queue = deque(sorted(stars[0]))
    previous = {i: None for i in queue}
    while queue:
        at = queue.popleft()
        if at in stars[1]:
            break
        tet = sphere.tetrahedron(at)
        for k in range(4):
            successor = tet.adjacentTetrahedron(k).index()
            if successor not in previous and successor not in prohibited:
                previous[successor] = at, tet.triangle(k).index()
                queue.append(successor)
    else:
        raise ValueError(
            "No cuff corridor respecting the protected front and rear rows"
        )
    tets, faces = [at], []
    while previous[at] is not None:
        at, facet = previous[at]
        tets.append(at)
        faces.append(facet)
    tets.reverse()
    faces.reverse()
    return sphere, tets, faces, cuffs, (stars[0][tets[0]], stars[1][tets[-1]]), rows


def rear_pillow_faces(mesh, rows, *, station=8, centre=None):
    """Return the two true wMb merger faces and the single wb direction connecting both M copies."""
    mount = mesh.tetrahedron(rows[f"mount {station}"])
    m, w = (mount.vertex(k).index() for k in (0, 1))
    # The pillow is the final eight tetrahedra in the large component.
    if centre is None:
        centres = {
            mesh.tetrahedron(i).vertex(3).index()
            for i in range(mesh.size() - 8, mesh.size())
        }
        (centre,) = centres
    b = centre

    def joining(u, v):
        return [
            edge
            for edge in mesh.edges()
            if {edge.vertex(i).index() for i in (0, 1)} == {u, v}
        ]

    (wb,) = joining(w, b)
    (mb,) = joining(m, b)
    faces = {
        emb.tetrahedron().triangle(emb.vertices()[5 - k]).index()
        for emb in mb.embeddings()
        for k in (2, 3)
        if emb.tetrahedron().vertex(emb.vertices()[k]).index() == w
    }
    assert len(faces) == 2 and wb.degree() == 8 and mb.degree() == 4
    rays = {edge.index() for edge in joining(w, m)}
    assert len(rays) == 2
    hit = set()
    for k in faces:
        edges = {mesh.triangle(k).edge(j).index() for j in range(3)}
        assert {wb.index(), mb.index()} <= edges
        hit.update(edges & rays)
    assert hit == rays
    assert mesh.hasCollapseEdge(wb) and mesh.hasCollapseEdge(mb)
    return faces, wb.index(), mb.index()


def next_detached_lookup(sphere, n, green, rows):
    """Install the next sparse terminal in-place; return (terminal vertex id, private start, remote slot).

    rows maps original front/rear descriptions to surviving tetrahedron indices
    with unchanged corner numbers, as returned by detached_cuff_corridor.
    """
    start = green + 2 if n - green >= 10 else 8
    remote = 8 if start > green else green + 1
    middle = start + 3
    tree = [
        ("w", middle),
        ("w", remote),
        (middle, middle - 1),
        (middle - 1, middle - 2),
        (middle - 2, start),
        (middle, middle + 1),
        (middle + 1, middle + 2),
        (middle + 2, middle + 3),
    ]
    frozen = {}
    for a, b in tree:
        i = b if a == "w" else min(a, b)
        tet = sphere.tetrahedron(rows[f"rear {i}"])
        local_a = 1 if a == "w" else 2 + (a != i)
        local_b = 2 + (b != i)
        frozen[a, b] = tet, 0, local_a, local_b, 6 - local_a - local_b
    size = sphere.size()
    terminal = grow(sphere, tree, frozen).vertex(3).index()
    assert (
        sphere.size() == size + 2 * len(tree) and sphere.isValid() and sphere.isSphere()
    )
    for i in range(start, start + 6):
        front = sphere.tetrahedron(rows[f"front {i}"])
        cover = front.adjacentTetrahedron(0)
        assert {cover.vertex(k).index() for k in range(4)} == {
            terminal,
            *(front.vertex(k).index() for k in (1, 2, 3)),
        }
    return terminal, start, remote


if __name__ == "__main__":
    for n, green in ((24, 12), (36, 17), (40, 27), (64, 32), (128, 64), (256, 128)):
        for clear, expected in ((False, 7), (True, 10)):
            sphere, tets, faces, cuffs, pos, rows = detached_cuff_corridor(
                n, green, clear_front=clear
            )
            assert len(tets) == expected and len(faces) == expected - 1
            for j, t in enumerate((tets[0], tets[-1])):
                assert cuffs[j][pos[j]][0] in {
                    sphere.tetrahedron(t).edge(i).index() for i in range(6)
                }
        rear_pillow_faces(sphere, rows)
        next_detached_lookup(sphere, n, green, rows)
        print(n, green, "7 cells clear of dormant rows, 10 clear of both front poles")
