"""Identify the true intersections of the two halves of a restored clasp corridor."""

from verify_clasped_rear_pole_restoration import restore_clasped_state
from verify_detached_cuff_clasp import clasp_detached_state
from verify_two_registered_rear_clasps import cuffs_at
from verify_two_sparse_private_handle_exchanges import first_detached


def face_components(mesh, cells, banned=()):
    remaining = set(cells)
    components = []
    while remaining:
        start = remaining.pop()
        region, stack = {start}, [start]
        while stack:
            tet = mesh.tetrahedron(stack.pop())
            for k in range(4):
                neighbor = tet.adjacentTetrahedron(k).index()
                if tet.triangle(k).index() not in banned and neighbor in remaining:
                    remaining.remove(neighbor)
                    region.add(neighbor)
                    stack.append(neighbor)
        components.append(region)
    return sorted(components, key=len, reverse=True)


def tag_gate_chambers(state,outside,step):
    mesh, p, _, _, _, _, rows = state
    new = set(range(mesh.size())) - set(outside.values())
    gate_corners = {p[key] for key in ("b", "m", "w", "a", "k")}
    cuts = {
        f.index()
        for f in mesh.triangles()
        if {f.vertex(k).index() for k in range(3)} <= gate_corners
    }
    sides = face_components(mesh, new, cuts)
    assert [len(side) for side in sides] == [368, 86]
    for j, side in enumerate(sides):
        rows.update({f"chamber {step} {j} {i}": i for i in side})


def gate(*, return_chart=False):
    mesh, rows, _, _ = first_detached(52, 38, 10, additional_reds=(19,))
    dormant = set(range(52)) - {*range(1, 7), 37, 38}
    state, _, outside = clasp_detached_state(
        mesh, rows, cuffs_at(mesh, rows, 1), dormant
    )
    tag_gate_chambers(state,outside,0)
    mesh, rings, p, rows = restore_clasped_state(state, dormant, detach_mount=False)
    a, b = [{i for k, i in rows.items() if k.startswith(f"chamber 0 {j} ")} for j in (0, 1)]
    assert [len(a), len(b)] == [360, 78] and face_components(mesh, a | b) == [a, b]

    def common_faces(kind, count):
        def collect(region):
            return {
                getattr(mesh.tetrahedron(i), kind)(k).index()
                for i in region
                for k in range(count)
            }

        return collect(a) & collect(b)

    assert common_faces("vertex", 4) == {p["w"], p["m"]}
    (shared,) = common_faces("edge", 6)
    assert {mesh.edge(shared).vertex(k).index() for k in (0, 1)} == {p["w"], p["m"]}
    assert not common_faces("triangle", 4)
    if return_chart:
        return mesh, rings, p, rows, a, b
    return (len(a), len(b)), shared


if __name__ == "__main__":
    print("Surviving chambers and their sole shared edge", gate())
