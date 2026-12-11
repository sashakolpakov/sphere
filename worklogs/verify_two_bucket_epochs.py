"""Write a second independently indexed clasp after archiving the first mount pole."""

from itertools import product

from verify_clasped_rear_pole_restoration import restore_clasped_state
from verify_detached_cuff_clasp import clasp_detached_state
from verify_green_gap_limb_linking import (
    boundary_vertices,
    is_closed,
    linking_cochain,
    signed_edge,
)
from verify_two_registered_rear_clasps import cuffs_at, occurrences
from verify_two_sparse_private_handle_exchanges import (
    first_detached,
    second_detached,
    second_fold,
)


def archive_then_write(n, first_green, second_red, second_green, *, split=None):
    if split is None:
        from verify_sparse_bucket_mount_split import split_bucket

        split = split_bucket
    mesh, rows, strand, pending = first_detached(n, first_green, second_red)
    spent = {*range(1, 7), first_green - 1, first_green}
    dormant = set(range(n)) - spent
    state, strand, _ = clasp_detached_state(
        mesh, rows, cuffs_at(mesh, rows, 1), dormant, watch=strand
    )
    mesh, first, poles, rows, strand = restore_clasped_state(
        state, dormant, watch=strand, detach_mount=False
    )
    sizes = [mesh.size()]
    lengths = [len(arc) for arc in first]
    circuits = [ref for arc in first for ref in occurrences(mesh, arc)]
    positions = {
        key: next(
            i
            for i, (u, _) in enumerate(boundary_vertices(mesh, first[1]))
            if u == poles[key]
        )
        for key in ("w", "m")
    }
    mesh, rows, watch, stats = split(
        mesh, rows, [*strand, *circuits], poles["w"], poles["m"]
    )
    assert mesh.isSphere() and mesh.size() == sizes[-1] + stats["net"]
    sizes.append(mesh.size())
    strand, circuits = watch[: len(strand)], watch[len(strand) :]
    station = min(dormant)
    live = mesh.tetrahedron(rows[f"mount {station}"])
    old_w, old_m = [
        mesh.tetrahedron(circuits[lengths[0] + positions[k]][0])
        .vertex(circuits[lengths[0] + positions[k]][1])
        .index()
        for k in ("w", "m")
    ]
    assert live.vertex(1).index() == old_w and live.vertex(0).index() != old_m
    parts, carry, _ = second_fold(
        mesh, rows, strand, pending, second_red, second_green, extra_marks=circuits
    )
    mesh, rows, old, _, available = second_detached(
        n, second_green, second_red, spent, parts, carry
    )
    circuits = old[len(strand) :]
    rows = {
        k: v for k, v in rows.items() if k.startswith(("front ", "rear ", "mount "))
    }
    state, circuits, _ = clasp_detached_state(
        mesh, rows, cuffs_at(mesh, rows, second_red), available, watch=circuits
    )
    mesh, second, poles, rows, circuits = restore_clasped_state(
        state, available, watch=circuits, detach_mount=False
    )
    sizes.append(mesh.size())
    start, first = 0, []
    for length in lengths:
        first.append(
            [
                signed_edge(mesh.tetrahedron(i), a, b)
                for i, a, b in circuits[start : start + length]
            ]
        )
        start += length
    assert start == len(circuits)
    rings = [*first, *second]
    vertices = []
    for arc in rings:
        pairs = boundary_vertices(mesh, arc)
        used = {v for v, _ in pairs}
        assert is_closed(pairs) and len(used) == len(arc)
        vertices.append(used)
    old_w, old_m = [
        boundary_vertices(mesh, first[1])[positions[k]][0] for k in ("w", "m")
    ]
    assert old_w == poles["w"] and len({old_w, old_m, poles["m"]}) == 3
    for i, bucket, other in ((1, old_m, poles["m"]), (4, poles["m"], old_m)):
        for j in (i, i + 1):
            assert {old_w, bucket} <= vertices[j] and other not in vertices[j]
    assert all(vertices[i] & vertices[j] == {old_w} for i, j in product((1, 2), (4, 5)))
    assert vertices[0].isdisjoint(vertices[3])
    assert all(
        vertices[i].isdisjoint(vertices[j]) for i, j in product((0, 3), (1, 2, 4, 5))
    )
    # Read the donor from its independent public green station. Ignore the common
    # pole and the two mount points when looking for a contact with a marked loop.
    for i, green in enumerate((first_green, second_green)):
        slot = mesh.tetrahedron(rows[f"front {green}"]).vertex(2).index()
        neighbors = {
            e.vertex(j).index()
            for e in mesh.edges()
            if any(e.vertex(k).index() == slot for k in (0, 1))
            for j in (0, 1)
        }
        neighbors -= {old_w, old_m, poles["m"]}
        assert [j for j in (1, 2, 4, 5) if neighbors & vertices[j]] == [
            3 * i + 1,
            3 * i + 2,
        ]
    matrix = []
    for j in (0, 3):
        co = linking_cochain(mesh, rings[j])
        matrix.append(
            tuple(int(sum(s * co.get(e, 0) for e, s in rings[k])) for k in (1, 2, 4, 5))
        )
    assert matrix == [(0, 1, 0, 0), (0, 0, 0, 1)]
    assert all(
        len(
            {mesh.tetrahedron(rows[f"{family} {i}"]).edge(0).index() for i in available}
        )
        == 1
        for family in ("front", "rear", "mount")
    )
    return mesh, sizes, stats, matrix


if __name__ == "__main__":
    for data in (
        (36, 23, 10, 30),
        (36, 30, 10, 23),
        (48, 17, 23, 37),
        (48, 37, 23, 17),
    ):
        mesh, sizes, stats, matrix = archive_then_write(*data)
        print(data, sizes, stats, matrix, flush=True)
