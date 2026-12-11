"""Track all the selectable cuff clasps through one schedule of sparse handle exchanges."""

from itertools import combinations, permutations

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


def repeated_clasps(
    n,
    starts,
    order,
    *,
    detach_mount=True,
    tag_chambers=None,
    bucket_splits=(),
    report_split=None,
):
    assert len(starts) == len(order) and len(starts) >= 2 and starts[0] == 1
    mesh, rows, strand, corners = first_detached(
        n, order[0], starts[1], additional_reds=starts[2:]
    )
    splits = set(bucket_splits)
    assert not splits or not detach_mount
    assert all(0 < index < len(starts) for index in splits)
    mount_offsets = []
    spent, watches, lengths, sizes, turns = set(), [], [], [], []
    for step, (red, green) in enumerate(zip(starts, order, strict=True)):
        if step:
            prefix = f"later {red} "
            if step > 1:
                rows.update(
                    {
                        k[len(prefix) :]: v
                        for k, v in rows.items()
                        if k.startswith(prefix)
                    }
                )
                corners.update(
                    {
                        k[len(prefix) :]: v
                        for k, v in corners.items()
                        if k.startswith(prefix)
                    }
                )
            parts, carry, names = second_fold(
                mesh, rows, strand, corners, red, green, extra_marks=watches
            )
            pending = {
                k: v
                for k, v in names.items()
                if k.startswith("later ") and int(k.split()[1]) in starts[step + 1 :]
            }
            if tag_chambers:
                pending.update(
                    {k: v for k, v in names.items() if k.startswith("chamber ")}
                )
            mesh, rows, old, new, _ = second_detached(
                n, green, red, spent, parts, carry, keep_rows=pending
            )
            watches = old[len(strand) :]
            strand = new
            rows = {
                k: v
                for k, v in rows.items()
                if k.startswith(("front ", "rear ", "mount ", "later ", "chamber "))
            }
        spent.update({*range(red, red + 6), green - 1, green})
        dormant = set(range(n)) - spent
        state, marked, outside = clasp_detached_state(
            mesh, rows, cuffs_at(mesh, rows, red), dormant, watch=[*strand, *watches]
        )
        if tag_chambers:
            tag_chambers(state, outside, step)
        mesh, group, poles, rows, marked = restore_clasped_state(
            state,
            dormant,
            watch=marked,
            detach_mount=detach_mount,
            record_turn=turns.append,
        )
        strand, watches = marked[: len(strand)], marked[len(strand) :]
        for arc in group:
            watches.extend(occurrences(mesh, arc))
            lengths.append(len(arc))
        sizes.append(mesh.size())
        if not detach_mount:
            mount_offsets.append(
                next(
                    i
                    for i, (u, _) in enumerate(boundary_vertices(mesh, group[1]))
                    if u == poles["m"]
                )
            )
        if step + 1 in splits:
            from verify_sparse_bucket_mount_split import split_bucket

            mesh, rows, marked, stats = split_bucket(
                mesh, rows, [*strand, *watches], poles["w"], poles["m"]
            )
            strand, watches = marked[: len(strand)], marked[len(strand) :]
            assert mesh.size() == sizes[-1] + stats["net"]
            if report_split:
                report_split(stats)
    rings, start = [], 0
    for size in lengths:
        rings.append(
            [
                signed_edge(mesh.tetrahedron(i), a, b)
                for i, a, b in watches[start : start + size]
            ]
        )
        start += size
    assert start == len(watches)
    occupied = []
    for walk in rings:
        pairs = boundary_vertices(mesh, walk)
        used = {a for a, _ in pairs}
        assert is_closed(pairs) and len(used) == len(walk)
        occupied.append(used)
    mounts = [
        boundary_vertices(mesh, rings[3 * i + 1])[at][0]
        for i, at in enumerate(mount_offsets)
    ]
    if mounts:
        assert mounts[-1] == poles["m"] and poles["w"] not in mounts
        for i, j in combinations(range(len(mounts)), 2):
            assert (mounts[i] == mounts[j]) == (
                not any(i < boundary <= j for boundary in splits)
            )
    for j, i in combinations(range(len(rings)), 2):
        if i // 3 == j // 3 and j % 3:
            continue
        expected = set()
        if i % 3 and j % 3:
            expected.add(poles["w"])
            if mounts and mounts[i // 3] == mounts[j // 3]:
                expected.add(mounts[i // 3])
        assert occupied[i] & occupied[j] == expected
    matrix = []
    for i, red in enumerate(rings[::3]):
        cochain = linking_cochain(mesh, red)
        row = tuple(
            int(sum(s * cochain.get(e, 0) for e, s in arc))
            for j, arc in enumerate(rings)
            if j % 3
        )
        assert row == tuple(int(j == 2 * i + 1) for j in range(2 * len(starts)))
        matrix.append(row)
    return mesh, poles, rows, rings, sizes, turns, matrix


def station_register(mesh, rows, pairs):
    pairs = list(pairs)
    return [
        mesh.tetrahedron(rows[name]).vertex(k).index()
        for name, k in (
            *[(f"mount {r - 1}", 3) for r, g in pairs],
            *[(f"front {g}", 2) for r, g in sorted(pairs, key=lambda pair: pair[1])],
        )
    ]


def carries_vertices(source, target, iso, old, new):
    for a, b in zip(old, new, strict=True):
        emb = source.vertex(a).embedding(0)
        i, k = emb.tetrahedron().index(), emb.vertex()
        if (
            target.tetrahedron(iso.simpImage(i)).vertex(iso.facetPerm(i)[k]).index()
            != b
        ):
            return False
    return True


if __name__ == "__main__":
    starts = (1, 10, 19)
    shallow = []
    restored = []
    for order in permutations((32, 38, 45)):
        for detach in (True, False):
            mesh, p, rows, rings, sizes, turns, matrix = repeated_clasps(
                52, starts, order, detach_mount=detach
            )
            print(order, detach, sizes, turns, matrix, flush=True)
            if detach:
                assert all(prev.isIsomorphicTo(mesh) is None for prev in restored)
                restored.append(mesh)
            else:
                reg = station_register(mesh, rows, zip(starts, order, strict=True))
                for prev, prior_order, before in shallow:
                    iso = prev.isIsomorphicTo(mesh)
                    assert (iso is not None) == (order[0] == prior_order[0])
                    if iso is not None:
                        assert carries_vertices(prev, mesh, iso, before, reg)
                shallow.append((mesh, order, reg))
    mesh, _, _, _, sizes, turns, matrix = repeated_clasps(
        72, (1, 10, 19, 28), (57, 41, 65, 49)
    )
    print("four", sizes, turns, matrix, flush=True)
    mesh, _, _, _, sizes, turns, matrix = repeated_clasps(
        104, tuple(1 + 8 * i for i in range(8)), (81, 73, 69, 85, 89, 77, 97, 93)
    )
    print("eight", sizes, turns, matrix, flush=True)
