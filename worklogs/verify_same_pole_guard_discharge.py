"""Replay receipt printing with a single repeated spoke on the original rear pole."""

import argparse
from collections import Counter, defaultdict
from functools import partial
from itertools import combinations, product

from verify_crossed_ear_portal import carry, incident_faces, prepare_ear, switch_ears
from verify_crossing_ear_matchings import chart
from verify_mirrored_clock_disks import sides
from verify_mirrored_ear_unlink import material, q
from verify_printed_pair_on_private_radial_pages import local_move, true_edges
from verify_printed_rose_exterior_disks import check_disk, independent_orders
from verify_repeated_radial_splices import R, bisect_map
from verify_scar_forest_windows import Components
from verify_single_cone_slit import insert_cone
from verify_split_guard_ear_sequence import (
    circular_equal,
    opposite,
    propagate,
    rail,
    routes,
    routes_with_pole,
)
from verify_twisted_rear_ear_transversals import fill


def angles(edge):
    return [em.simplex().vertex(em.vertices()[2]).index() for em in edge.embeddings()]


def check_guard_sector(tri, names, source, guard, tip, pair, outside):
    (axis,) = (
        e
        for e in true_edges(tri, names["t"], names[guard])
        if angles(e).count(names["k"]) == 2
    )
    orbit = angles(axis)
    lo, hi = pair
    sector = [names[tag] for tag in (source, "k", lo, tip, hi, "k", outside)]
    assert any(
        all(orbit[(start + step * j) % len(orbit)] == v for j, v in enumerate(sector))
        for start in range(len(orbit))
        for step in (-1, 1)
    )


def pinch_profile(tri, names):
    vertices, spokes = rail(tri, names, "t", "k")
    return Counter(
        vertices[spokes.index(s)] for s, n in Counter(spokes).items() if n == 2
    ), max(Counter(spokes).values())


def print_receipt(tri, names, numerical, tip, row):
    tags = (f"a{row}.0", f"a{row}.1")
    positions = [i for i, tag in enumerate(numerical) if names[tag] == names[tip]]
    assert len(positions) == 2
    for count, tag in zip((2, 1), tags, strict=True):
        edges = true_edges(tri, names["k"], names[tip])
        assert len(edges) == count and all(names["t"] in angles(e) for e in edges)
        assert edges[0].degree() == 4
        tri, moved, midpoint = bisect_map(tri, edges[0])
        names = {key: moved[vertex] for key, vertex in names.items()}
        names[tag] = midpoint
    (axis,) = (
        e
        for e in true_edges(tri, names["t"], names[tip])
        if all(names[tag] in angles(e) for tag in tags)
    )
    orbit = angles(axis)
    assert all(orbit.count(names[tag]) == 1 for tag in tags)
    changed = R.Triangulation3(tri)
    assert changed.move02(
        changed.edge(axis.index()), *(orbit.index(names[tag]) for tag in tags)
    )
    names = carry(tri, changed, names)
    assert len(true_edges(changed, *(names[tag] for tag in tags))) == 1
    rim, _ = rail(changed, names, "t", "k")
    for pair in (tags, tags[::-1]):
        updated = numerical.copy()
        for i, tag in zip(positions, pair, strict=True):
            updated[i] = tag
        if circular_equal(rim, [names[tag] for tag in updated]):
            return changed, names, updated, pair
    raise AssertionError(
        "The two new midpoint slots have no consistent numerical order"
    )


def numerical_words(numerical, history, job, spent):
    x, y = job
    if not history:
        return [[q(x), "H", q(y)], [q(x), "H", q(y + 2)]]
    old_x, old_y, _, old_guard, _ = history[-1]
    goals = [i for i, tag in enumerate(numerical) if tag == old_guard]
    assert len(goals) == 2 and (old_x - x) * (old_y - y) > 0
    arms = []
    for root, goal in zip(job, goals, strict=True):
        start = numerical.index(q(root + 1))
        step = 1 if goal > start else -1
        arms.append(
            [
                tag
                for i in range(start + step, goal, step)
                if not (
                    (tag := numerical[i]).startswith("q")
                    and int(tag[1:]) % 3 == 1
                    and tag not in spent
                )
            ]
        )
    return [[*arms[0], old_guard, *reversed(arms[1])]]


def cap_row(tri, names, numerical, history, job, spent):
    x, y = job
    tip = q(x + 1)
    for fi in incident_faces(tri, names, ("t", "middle", tip)):
        opposites = opposite(tri.triangle(fi))
        source = next(q(j) for j in (x, x + 2) if names[q(j)] in opposites)
        guard = next(q(j) for j in (y, y + 2) if names[q(j)] in opposites)
        assert (source == q(x)) != (guard == q(y))
        work = R.Triangulation3(tri)
        labels = local_move(work, names, partial(work.pachner, work.triangle(fi)))
        assert labels is not None
        labels = propagate(work, labels, source, guard, tip)
        expanded = numerical.copy()
        expanded.insert(expanded.index(source) + (source == q(x)), guard)
        assert circular_equal(
            rail(work, labels, "t", "k")[0], [labels[tag] for tag in expanded]
        )
        for word in numerical_words(expanded, history, job, spent):
            for flags in routes(work, labels, ["middle", *word]):
                out = R.Triangulation3(work)
                base = out.size()
                panels = [("pole", j, (j + 1) % len(flags)) for j in range(len(flags))]
                insert_cone(out, panels, flags, check_closed=False)
                try:
                    moved = carry(work, out, labels)
                except AssertionError:
                    continue
                if pinch_profile(out, moved) != (
                    Counter([moved[tip], moved[guard]]),
                    2,
                ):
                    continue
                welded = incident_faces(out, moved, ("t", tip, guard))
                if not any(opposite(out.triangle(j)) == {moved["k"]} for j in welded):
                    continue
                compact = R.Triangulation3(out)
                compact.simplify()
                assert compact.isSphere()
                moved[f"time{len(history)}"] = out.tetrahedron(base).vertex(0).index()
                return out, moved, expanded, source, guard
    raise ValueError(f"No true rear contour for job {job}")


def construct(width, seed):
    sites, jobs = independent_orders(width, seed)
    tri, names, _ = chart(sites)
    order = [q(i) for i in range(3 * sites)]
    history = []
    spent = set()
    for row, (x, y) in enumerate(jobs):
        for root in (x, y):
            triad = tuple(q(root + j) for j in range(3))
            names = prepare_ear(tri, names, triad)
        tri, names = switch_ears(tri, names, q(x + 1), q(y + 1))
        base = tri.size()
        front = next(routes_with_pole(tri, names, "m", ("middle", q(x + 1))))
        names, _ = fill(tri, names, front, direct=False)
        names[f"h{row}"] = names["middle"]
        for tag, offset in (("D0", 0), ("D1", 2), ("F", 4)):
            names[f"{tag}_{row}"] = tri.tetrahedron(base + offset).vertex(0).index()
        tri, names, order, source, guard = cap_row(
            tri, names, order, history, (x, y), spent
        )
        tri, names, order, pair = print_receipt(tri, names, order, q(x + 1), row)
        outside = q((y - 1 if guard == q(y) else y + 3) % (3 * sites))
        check_guard_sector(tri, names, source, guard, q(x + 1), pair, outside)
        history.append((x, y, source, guard, pair))
        spent.update((q(x + 1), q(y + 1)))
        assert pinch_profile(tri, names) == (Counter([names[guard]]), 2)
        assert circular_equal(rail(tri, names, "u", "k")[0], [names[z] for z in order])
    red = {names["t"], *(names[f"time{j}"] for j in range(len(jobs)))}
    assert sum(
        all(e.vertex(i).index() in red for i in range(2)) for e in tri.edges()
    ) == 2 * len(jobs)
    assert all(not set(material(f)) <= red for f in tri.triangles())
    assert tri.isSphere()
    return tri, names, history, order, red


def disk_options(tri, names, history, by_material, red, row):
    x, y, _, guard, pair = history[row]
    other = next(q(i) for i in (y, y + 2) if q(i) != guard)
    h, tip, z = f"h{row}", q(x + 1), f"time{row}"
    single = [
        ("m", other, tip),
        ("m", tip, guard),
        ("m", guard, other),
        (h, other, tip),
        (h, other, guard),
        ("t", h, tip),
        ("t", h, guard),
        ("t", tip, guard),
    ]
    corners = [("t", z, h)]
    centres = [z]
    if row + 1 < len(history):
        centres.append(f"time{row + 1}")
        corners.append(("t", centres[-1], guard))
    boundary = {
        e.index() for tag in centres for e in true_edges(tri, names["t"], names[tag])
    }
    assert len(boundary) == 2 * len(centres)

    def lookup(word):
        return by_material[frozenset(names[tag] for tag in word)]

    for station in pair:
        choices = [lookup(word) for word in single]
        choices.extend(
            combinations(lookup(word), 2) for word in [*corners, ("t", tip, station)]
        )
        for flags in product(*choices):
            faces = [
                *flags[: len(single)],
                *(f for group in flags[len(single) :] for f in group),
            ]
            counts = Counter(f.edge(k).index() for f in faces for k in range(3))
            if (
                max(counts.values()) != 2
                or {k for k, n in counts.items() if n == 1} != boundary
            ):
                continue
            try:
                points = check_disk(faces, red)
            except (AssertionError, ValueError):
                continue
            sectors = sides(tri, names[station], {face.index() for face in faces})
            other_station = next(tag for tag in pair if tag != station)
            (receipt,) = true_edges(tri, names[station], names[other_station])
            for pole in ("u", "k"):
                (ray,) = true_edges(tri, names[station], names[pole])
                assert sectors[receipt.index()].isdisjoint(sectors[ray.index()])
            yield faces, points
            break
        else:
            raise AssertionError(
                f"No certified collar through station {station} of row {row}"
            )


def cut_registration(tri, names, history, order, red, disks):
    """Identify cut blue vertices by face-side germs and read the two original rails."""
    blocked = {f.index() for faces in disks for f in faces}
    cut = Components()
    for tet in tri.tetrahedra():
        for i in range(4):
            if tet.vertex(i).index() in red:
                continue
            for j in range(4):
                if i != j and tet.triangle(j).index() not in blocked:
                    cut.join(
                        (tet.index(), i),
                        (tet.adjacentTetrahedron(j).index(), tet.adjacentGluing(j)[i]),
                    )
    vertex = {}
    neighbours = defaultdict(set)
    for tet in tri.tetrahedra():
        germs = []
        for i in range(4):
            value = tet.vertex(i).index()
            if value not in red:
                germ = cut.root((tet.index(), i))
                germs.append(germ)
                vertex[germ] = value
        for a, b in combinations(germs, 2):
            neighbours[a].add(b)
            neighbours[b].add(a)
    # The first two root blocks are the source bank. Each write inserts one extra guard there.
    boundary = 4 * len(history)
    bank = defaultdict(set)
    old_tip = {tag: q(x + 1) for x, _, _, _, pair in history for tag in pair}
    for axis, lookup in [
        (("u", "k"), order),
        (("v", "u"), [old_tip.get(z, z) for z in order]),
    ]:
        (edge,) = true_edges(tri, *(names[tag] for tag in axis))
        ring = [
            cut.root((em.simplex().index(), em.vertices()[2]))
            for em in edge.embeddings()
        ]
        assert len(ring) == len(lookup)
        matches = [
            [(start + step * i) % len(ring) for i in range(len(ring))]
            for start in range(len(ring))
            for step in (-1, 1)
            if all(
                vertex[ring[(start + step * i) % len(ring)]] == names[tag]
                for i, tag in enumerate(lookup)
            )
        ]
        (ordering,) = matches
        for i, position in enumerate(ordering):
            bank[ring[position]].add(i >= boundary)
    for row, (x, y, _, _, pair) in enumerate(history):
        allowed = {names[q(i + j)] for i in (x, y) for j in range(3)}
        allowed.update(
            names[z] for z in (*pair, f"h{row}", f"D0_{row}", f"D1_{row}", f"F_{row}")
        )
        remaining = {v for v, role in vertex.items() if role in allowed}
        observed = []
        while remaining:
            first = remaining.pop()
            component = [first]
            for node in component:
                more = neighbours[node] & remaining
                component.extend(more)
                remaining.difference_update(more)
            observed.append(set().union(*(bank[v] for v in component)))
        assert {frozenset(side) for side in observed if side} == {
            frozenset([False]),
            frozenset([True]),
        }, (row, observed)


def verify(width, seed):
    tri, names, history, order, red = construct(width, seed)
    by_material = defaultdict(list)
    for face in tri.triangles():
        by_material[frozenset(material(face))].append(face)
    groups = [
        list(disk_options(tri, names, history, by_material, red, i))
        for i in range(len(history))
    ]
    used = set()
    for choices in groups:
        assert len(choices) == 2
        marked = set().union(*(points for _, points in choices))
        assert not ((marked & used) - {("v", names["m"])})
        used.update(marked)
    for side in range(2):
        disks = [options[side][0] for options in groups]
        lengths = [len(faces) for faces in disks]
        assert lengths == [14] * (len(history) - 1) + [12]
        cut_registration(tri, names, history, order, red, disks)
    return tri.size(), len(history), lengths


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=4)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()
    size, rows, lengths = verify(args.width, args.seed)
    print(
        f"width={args.width} seed={args.seed} rows={rows} tetrahedra={size} disks={lengths} sphere=True"
    )
