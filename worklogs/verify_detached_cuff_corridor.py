"""Cuff-to-cuff face corridors after detaching the measured path from the rear pole."""

from collections import deque

from verify_crossed_trunk_support_switch import sphere_component
from verify_green_gap_limb_linking import signed_edge
from verify_sparse_rear_hub_reset import detached_chart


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
    front = sphere.tetrahedron(rows["front 8"])
    prohibited = {rows[f"{kind} {i}"] for kind in ("front", "rear") for i in dormant}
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
        print(n, green, "7 cells clear of dormant rows, 10 clear of both front poles")
