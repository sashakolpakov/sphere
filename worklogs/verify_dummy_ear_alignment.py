"""Check a remote midpoint print, a common layer across its tip, and the flank discrepancy."""

from argparse import ArgumentParser
from functools import partial

from verify_crossed_ear_portal import incident_faces
from verify_mirrored_clock_disks import cochain
from verify_on_demand_guarded_ear_wedges import construct, private_site, tetrahedron
from verify_printed_pair_on_private_radial_pages import local_move, true_edges
from verify_split_guard_ear_sequence import rail


def flip(tri, names, side, opposite):
    (face,) = (
        tri.triangle(i)
        for i in incident_faces(tri, names, side)
        if {e.simplex().vertex(e.face()).index() for e in tri.triangle(i).embeddings()}
        == {names[z] for z in opposite}
    )
    moved = local_move(tri, names, partial(tri.pachner, face))
    assert moved is not None
    return moved


def print_to_dummy(tri, names, slot, row, total):
    left, _, right = private_site(slot)
    e, d, h = f"q{slot}", f"q{(slot - 1) % total}", f"h{row}"
    for side, opposite in (
        (("v", left, right), ("u", h)),
        (("u", "v", left), (h, e)),
        (("u", "v", e), (h, d)),
    ):
        names = flip(tri, names, side, opposite)
    assert len(true_edges(tri, names[h], names[d])) == 1
    return names


def print_midpoint(tri, names, slot, row, total):
    names = print_to_dummy(tri, names, slot, row, total)
    d, h = f"q{(slot - 1) % total}", f"h{row}"
    (axis,) = true_edges(tri, names["u"], names[d])
    directions = [
        em.simplex().vertex(em.vertices()[2]).index() for em in axis.embeddings()
    ]
    assert directions.count(names[h]) == directions.count(names["k"]) == 1
    move = partial(
        tri.zeroTwoMove, axis, directions.index(names[h]), directions.index(names["k"])
    )
    moved = local_move(tri, names, move)
    assert moved is not None
    return moved


def align(tri, names, slot, row):
    left, tip, right = private_site(slot)
    h = f"h{row}"
    for side, opposite in (
        (("v", h, right), ("u", tip)),
        (("v", tip, right), ("u", "rear_mid")),
        (("v", tip, "rear_mid"), ("u", left)),
    ):
        names = flip(tri, names, side, opposite)

    # The front/rear names are those of the wedge fixture. The subdivided
    # numerical edge runs v -- rear_mid -- front_mid -- m.
    for a, b in (("u", "rear_mid"), ("rear_mid", "front_mid"), ("front_mid", "m")):
        flags = []
        for guard in (left, right):
            cell = tetrahedron(tri, names, (a, b, guard, tip))
            corners = [cell.vertex(j).index() for j in range(4)]
            p, q, z = (corners.index(names[role]) for role in (a, b, tip))
            face = cell.triangle(corners.index(names[guard])).index()
            flags.append(
                (face, *(cell.edge(x, y).index() for x, y in ((p, q), (p, z), (q, z))))
            )
        assert flags[0] == flags[1], (slot, a, b, flags)
    return names


def verify(order, other=None):
    total = (9 if other is None else 12) * len(order)
    tri, names, jobs, _, _ = construct(order, other, spacing=3, archive_passive=False)
    for row, pair in enumerate(jobs):
        for slot in pair:
            names = print_midpoint(tri, names, slot, row, total)
    for row, pair in enumerate(jobs):
        for slot in pair:
            names = align(tri, names, slot, row)

    registry, _ = rail(tri, names, "u", "k")
    dummy_rim, _ = rail(tri, names, "k", "t")
    labels = [names[f"q{j}"] for j in range(total)]
    assert len(dummy_rim) == total
    assert any(
        all(
            dummy_rim[(start + direction * j) % total] == z
            for j, z in enumerate(labels)
        )
        for start in range(total)
        for direction in (-1, 1)
    )
    slots = {s for job in jobs for s in job}
    dummy = {s: names[f"q{(s - 1) % total}"] for s in slots}
    for row, pair in enumerate(jobs):
        h = names[f"h{row}"]
        assert registry.count(h) == 2
        assert {s for s, d in dummy.items() if true_edges(tri, h, d)} == set(pair)
        assert len(true_edges(tri, h, names["k"])) == 2
        linking = cochain(tri, {h, names["k"]})
        for slot in pair:
            e, f = f"q{slot}", f"q{(slot + 1) % total}"
            tetrahedron(tri, names, ("m", "u", e, f))
            left, _, right = private_site(slot)
            for z in (names[right], names[e], names[f]):
                assert len(true_edges(tri, names["u"], z)) == 1
            for z in (names[left], dummy[slot]):
                seams = true_edges(tri, names["u"], z)
                assert len(seams) == 2
                assert sum(edge.index() in linking for edge in seams) % 2 == 1
    assert tri.isSphere()
    return tri.size(), len(jobs)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("order", nargs="*", type=int, default=[0, 2, 4, 1, 3])
    parser.add_argument("--short-target-other", nargs="+", type=int)
    args = parser.parse_args()
    size, rows = verify(args.order, args.short_target_other)
    print(
        f"rows={rows} sites={2 * rows} paired_layers={6 * rows} tetrahedra={size} sphere=True"
    )
