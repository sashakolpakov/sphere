"""Test the pentagonal dummy exchange and measure the two actual spatial chords."""

from functools import partial

from verify_dummy_ear_alignment import flip, print_to_dummy
from verify_mirrored_clock_disks import cochain
from verify_on_demand_guarded_ear_wedges import (
    activate,
    cycle,
    fill_row,
    jobs,
    marked_spokes,
    private_site,
    sphere_chart,
    subdivide,
    tetrahedron,
)
from verify_printed_pair_on_private_radial_pages import local_move, true_edges
from verify_split_guard_ear_sequence import rail


def packet(slot, total):
    return tuple(f"q{(slot + offset) % total}" for offset in (-2, -1, 0, 1))


def replace_dummy(tri, names, slot, row, total):
    g, d, e, _ = packet(slot, total)
    h = f"h{row}"
    names = print_to_dummy(tri, names, slot, row, total)
    (axis,) = true_edges(tri, names["v"], names[d])
    orbit = [em.simplex().vertex(em.vertices()[2]).index() for em in axis.embeddings()]
    wanted = [names[z] for z in ("m", g, "u", h, e)]
    assert len(orbit) == 5 and any(
        all(orbit[(start + step * i) % 5] == vertex for i, vertex in enumerate(wanted))
        for start in range(5)
        for step in (-1, 1)
    )
    names = flip(tri, names, ("v", d, "u"), (g, h))
    names = flip(tri, names, ("v", d, e), ("m", h))
    (axis,) = true_edges(tri, names["v"], names[d])
    assert axis.degree() == 3
    names = local_move(tri, names, partial(tri.pachner, axis))
    assert names is not None
    for a in ("u", "m"):
        faces = []
        for end in (g, e):
            cell = tetrahedron(tri, names, (a, d, h, end))
            opposite = next(k for k in range(4) if cell.vertex(k).index() == names[end])
            faces.append(cell.triangle(opposite).index())
        assert faces[0] == faces[1]
    return names


def construct(order):
    total = 9 * len(order)
    rim = [f"q{i}" for i in range(total)]
    tri, names = sphere_chart(rim, [("H", a, b) for a, b in cycle(rim)])
    schedule = [(3 * a, 3 * b) for a, b in jobs(order)]
    for row, pair in enumerate(schedule):
        for slot in pair:
            names = activate(tri, names, rim, slot, total, True)
            _, _, end, far = packet(slot, total)
            left, tip, right = private_site(slot)
            names = flip(tri, names, ("m", "v", "u"), (right, far))
            start = rim.index(end) + 1
            assert rim[start : start + 4] == [left, tip, right, "u"]
            rim.pop(start + 3)
        tri, names, _ = fill_row(tri, names, rim, schedule, row, spacing=3)
        for slot in pair:
            names = replace_dummy(tri, names, slot, row, total)
            rim[rim.index(packet(slot, total)[1])] = f"h{row}"
        spokes = marked_spokes(tri, names, rim)
        first, second = (rim.index(private_site(slot)[1]) for slot in pair)
        assert len(set(spokes)) == len(spokes) - 1 and spokes[first] == spokes[second]
    tri, names = subdivide(tri, names, ("m", "v"), "front_mid")
    tri, names = subdivide(tri, names, ("front_mid", "v"), "rear_mid")
    return tri, names, schedule, total


def cone_paths(tri, names, hub, partner, interval):
    """Enumerate the two true endpoint rays for every occurrence in this edge link."""
    wanted = [names[z] for z in interval]
    for axis in true_edges(tri, names[hub], names[partner]):
        flags = list(axis.embeddings())
        orbit = [em.simplex().vertex(em.vertices()[2]).index() for em in flags]
        for start in range(len(orbit)):
            for step in (-1, 1):
                indices = [(start + step * i) % len(orbit) for i in range(len(wanted))]
                if [orbit[i] for i in indices] != wanted:
                    continue
                path = []
                for i in (indices[0], indices[-1]):
                    em = flags[i]
                    cell, permutation = em.simplex(), em.vertices()
                    endpoint = next(
                        k
                        for k in (permutation[0], permutation[1])
                        if cell.vertex(k).index() == names[hub]
                    )
                    path.append(cell.edge(endpoint, permutation[2]).index())
                yield tuple(path)


def verify():
    tri, names, schedule, total = construct([0, 3, 5, 1, 4, 2])
    corners, _ = rail(tri, names, "k", "t")
    assert len(corners) == total and any(
        all(corners[(start + step * i) % total] == names[f"q{i}"] for i in range(total))
        for start in range(total)
        for step in (-1, 1)
    )
    concrete = 0
    for row, pair in enumerate(schedule):
        h = f"h{row}"
        dummies = [packet(slot, total)[1] for slot in pair]
        assert all(len(true_edges(tri, names[d], names[h])) == 1 for d in dummies)
        linking = cochain(tri, {names[z] for z in ("k", h, *dummies)})
        for slot in pair:
            g, d, e, f = packet(slot, total)
            before = (g, d, e, f)
            after = (g, h, e, *private_site(slot), f)
            values = []
            for window, rows in (
                (before, range(row)),
                (after, range(row + 1, len(schedule))),
            ):
                values.append(
                    {
                        (a in linking) ^ (b in linking)
                        for i in rows
                        for a, b in cone_paths(tri, names, "m", f"centre{i}", window)
                    }
                )
            terminal = {
                (a in linking) ^ (b in linking)
                for a, b in cone_paths(tri, names, "m", "front_mid", after)
            }
            assert len(terminal) == 1 and len(values[0]) <= 1
            assert values[1] <= terminal and values[0].isdisjoint(terminal)
            if all(values):
                concrete += 1
                if (row, slot) == (2, 12):
                    assert values[0] != values[1]
    assert concrete >= 1 and tri.isSphere()
    return tri.size(), concrete


if __name__ == "__main__":
    size, count = verify()
    print(
        f"tetrahedra={size} sites_with_both_full_historical_intervals={count} sphere=True"
    )
