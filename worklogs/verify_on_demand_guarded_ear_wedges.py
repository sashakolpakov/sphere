"""Activate ear sites in tetrahedra around one marked edge and retain old wedges."""

from argparse import ArgumentParser
from functools import partial
from itertools import pairwise

from verify_crossed_ear_portal import carry, incident_faces, prepare_ear, sphere_chart
from verify_crossing_ear_matchings import link_graph
from verify_native_permutation_path_fillings import reverse
from verify_printed_pair_on_private_radial_pages import local_move, true_edges
from verify_repeated_radial_splices import R, bisect_map, cycle
from verify_split_guard_ear_sequence import rail, routes
from verify_three_ear_hamiltonian_path import jobs, until
from verify_twisted_rear_ear_transversals import fill


def private_site(slot):
    return tuple(f"{role}{slot}" for role in ("left", "tip", "right"))


def tetrahedron(tri, names, labels, edge=None):
    materials = {names[tag] for tag in labels}
    (cell,) = (
        tet
        for tet in tri.tetrahedra()
        if {tet.vertex(j).index() for j in range(4)} == materials
        and (edge is None or any(tet.edge(j).index() == edge for j in range(6)))
    )
    return cell


def stellar(tri, names, labels, new, edge=None):
    cell = tetrahedron(tri, names, labels, edge)
    all_vertices = {i: i for i in range(tri.countVertices())}
    moved = local_move(tri, all_vertices, partial(tri.pachner, cell))
    assert moved is not None
    names = {k: moved[v] for k, v in names.items()}
    (names[new],) = set(range(tri.countVertices())) - set(moved.values())
    return names


def archive(tri, names, slot, total):
    a, b = f"q{slot}", f"q{(slot + 1) % total}"
    (face,) = (
        tri.triangle(i)
        for i in incident_faces(tri, names, ("v", a, b))
        if {
            em.simplex().vertex(em.face()).index()
            for em in tri.triangle(i).embeddings()
        }
        == {names["m"], names["u"]}
    )
    moved = local_move(tri, names, partial(tri.pachner, face))
    assert moved is not None
    return moved


def activate(tri, names, rim, slot, total, wedges):
    if not wedges:
        left, tip, right = private_site(slot)
        a, b = f"q{slot}", f"q{(slot + 1) % total}"
        for ends, tag in (((a, b), left), ((left, b), right), ((left, right), tip)):
            names = stellar(tri, names, ("m", "v", *ends), tag)
        i = rim.index(a)
        rim[i + 1 : i + 1] = [left, tip, right]
        return names
    names = archive(tri, names, slot, total)
    a = f"q{slot}"
    left, tip, right = private_site(slot)
    wedge = tetrahedron(tri, names, ("m", "u", a, f"q{(slot + 1) % total}"))
    (fresh,) = (
        e.index()
        for e in (wedge.edge(j) for j in range(6))
        if {e.vertex(k).index() for k in (0, 1)} == {names["m"], names["u"]}
    )
    names = stellar(tri, names, ("m", "v", a, "u"), left, fresh)
    names = stellar(tri, names, ("m", "v", left, "u"), right)
    names = stellar(tri, names, ("m", "v", left, right), tip)
    i = rim.index(a)
    rim[i + 1 : i + 1] = [left, tip, right, "u"]
    return names


def marked_spokes(tri, names, rim, poles=("m", "v")):
    corners, spokes = rail(tri, names, *poles)
    size = len(rim)
    assert len(corners) == size
    (indices,) = (
        [(start + d * j) % size for j in range(size)]
        for start in range(size)
        for d in (-1, 1)
        if all(corners[(start + d * j) % size] == names[k] for j, k in enumerate(rim))
    )
    return [spokes[i] for i in indices]


def slit_shores(tri, names, tip):
    labels = (names["m"], names["v"], names[tip])
    (face,) = (
        tri.triangle(i)
        for i in incident_faces(tri, names, ("m", "v", tip))
        if any(
            tri.triangle(i).edge(j).degree() == 3
            and {tri.triangle(i).edge(j).vertex(k).index() for k in (0, 1)}
            == set(labels[:2])
            for j in range(3)
        )
    )
    shores = {}
    for em in face.embeddings():
        cell, facet = em.simplex(), em.face()
        p = tuple(
            next(j for j in range(4) if j != facet and cell.vertex(j).index() == v)
            for v in labels
        ) + (facet,)
        shores[cell.orientation() * R.Perm4(*p).sign()] = cell.index(), p
    assert set(shores) == {-1, 1}
    return shores


def switch_private_arcs(tri, names, pair):
    for slot in pair:
        names = prepare_ear(tri, names, private_site(slot))
    left, right = (slit_shores(tri, names, private_site(s)[1]) for s in pair)
    for sign in (-1, 1):
        out = R.Triangulation3(tri)
        for shores in (left, right):
            i, p = shores[1]
            out.tetrahedron(i).unjoin(p[3])
        for side in (-1, 1):
            i, p = left[side]
            j, q = right[side * sign]
            out.tetrahedron(i).join(
                p[3], out.tetrahedron(j), R.Perm4(*(q[p.index(k)] for k in range(4)))
            )
        if out.isOrientable():
            break
    assert out.isValid() and out.countBoundaryComponents() == 2
    names = carry(tri, out, names)
    (axis,) = (e for e in true_edges(out, names["m"], names["v"]) if e.degree() == 6)
    out, moved, h = bisect_map(out, axis)
    names = {k: moved[v] for k, v in names.items()}
    names["middle"] = h
    return out, names


def short_target_jobs(a, b):
    p = len(a)
    assert p and sorted(a) == sorted(b) == list(range(p))
    schedule = []
    for i in range(p):
        target = 4 * p - 2 - 2 * i
        schedule.extend(((a[i], target), (p + b[i], target + 1)))
    return schedule


def front_slope(tri, names, rim, schedule, row, short_target=False, spacing=1):
    pair = schedule[row]
    current = [rim.index(private_site(s)[1]) for s in pair]
    spokes = marked_spokes(tri, names, rim)
    graph = link_graph(tri, names["m"], set())
    (h,) = true_edges(tri, names["m"], names["middle"])

    def flag(a, b, rim_edge=False):
        possible = [f for end, f in graph[a] if end == b]
        if rim_edge:
            possible = [
                f
                for f in possible
                if any(
                    em.simplex().vertex(em.face()).index() == names["v"]
                    for em in tri.tetrahedron(f[0]).triangle(f[1]).embeddings()
                )
            ]
        assert possible
        return possible[0]

    def arm(points):
        return [
            flag(h.index(), spokes[points[0]]),
            *(flag(spokes[a], spokes[b], True) for a, b in pairwise(points)),
        ]

    toward = (
        schedule[row + 1][0] - pair[1]
        if not short_target and row + 1 < len(schedule)
        else 0
    )
    toward = (toward > 0) - (toward < 0)
    if not row:
        segment = min(
            (
                until(len(rim), current[0], d, {current[1]})
                for d in ((-toward,) if toward else (-1, 1))
            ),
            key=len,
        )
        return [*arm(segment[:-1]), flag(spokes[segment[-2]], h.index())]
    old = {rim.index(private_site(s)[1]) for s in schedule[row - 1]}
    if short_target:
        arms = []
        for old_slot, new_slot, at in zip(
            schedule[row - 1], pair, current, strict=True
        ):
            points = until(len(rim), at, 1 if old_slot > new_slot else -1, old)
            assert points[-1] == rim.index(private_site(old_slot)[1])
            arms.append(arm(points))
        assert len(arms[1]) <= 15 * spacing
        return [*arms[0], *(reverse(f) for f in reversed(arms[1]))]
    near = min((until(len(rim), current[0], d, old) for d in (-1, 1)), key=len)
    far = min(
        (
            until(len(rim), current[1], d, old)
            for d in ((toward,) if toward else (-1, 1))
        ),
        key=len,
    )
    assert spokes[near[-1]] == spokes[far[-1]]
    return [*arm(near), *(reverse(f) for f in reversed(arm(far)))]


def validate_wedges(tri, names, archived, total):
    for slot in archived:
        a, b = f"q{slot}", f"q{(slot + 1) % total}"
        cell = tetrahedron(tri, names, ("m", "u", a, b))
        for tag in (a, b):
            (spoke,) = true_edges(tri, names["u"], names[tag])
            assert any(cell.edge(j).index() == spoke.index() for j in range(6))


def subdivide(tri, names, pair, tag):
    (e,) = true_edges(tri, *(names[k] for k in pair))
    tri, moved, mid = bisect_map(tri, e)
    names = {k: moved[v] for k, v in names.items()}
    names[tag] = mid
    return tri, names


def fill_row(tri, names, rim, schedule, row, *, short_target=False, spacing=1):
    pair = schedule[row]
    tri, names = switch_private_arcs(tri, names, pair)
    front = front_slope(
        tri, names, rim, schedule, row, short_target=short_target, spacing=spacing
    )
    names, centre = fill(tri, names, front, True)
    names[f"centre{row}"] = centre
    names[f"h{row}"] = names["middle"]
    rear = next(
        routes(tri, dict(names, t=names["v"]), ("middle", private_site(pair[0])[1]))
    )
    names, _ = fill(tri, names, rear, False)
    return tri, names, len(front)


def construct(order, other=None, *, wedges=True, spacing=1, archive_passive=True):
    assert spacing >= 1
    total = (3 if other is None else 4) * len(order) * spacing
    rim = [f"q{i}" for i in range(total)]
    tri, names = sphere_chart(rim, [("H", a, b) for a, b in cycle(rim)])
    schedule = jobs(order) if other is None else short_target_jobs(order, other)
    schedule = [(spacing * a, spacing * b) for a, b in schedule]
    archived = set()
    lengths = []
    for row, pair in enumerate(schedule):
        for slot in pair:
            assert slot not in archived
            names = activate(tri, names, rim, slot, total, wedges)
            archived.add(slot)
        tri, names, length = fill_row(
            tri, names, rim, schedule, row, short_target=other is not None, spacing=spacing
        )
        spokes = marked_spokes(tri, names, rim)
        tips = [rim.index(private_site(s)[1]) for s in pair]
        assert (
            len(set(spokes)) == len(spokes) - 1 and spokes[tips[0]] == spokes[tips[1]]
        )
        if wedges:
            validate_wedges(tri, names, archived, total)
        compact = R.Triangulation3(tri)
        compact.simplify()
        assert compact.isSphere()
        lengths.append(length)

    before = tri.size()
    if wedges and archive_passive:
        for slot in set(range(total)) - archived:
            names = archive(tri, names, slot, total)
            rim.insert(rim.index(f"q{slot}") + 1, "u")
    tri, names = subdivide(tri, names, ("m", "v"), "front_mid")
    tri, names = subdivide(tri, names, ("front_mid", "v"), "rear_mid")
    marked_spokes(tri, names, rim, ("rear_mid", "v"))
    if wedges:
        validate_wedges(tri, names, range(total) if archive_passive else archived, total)
    groups = {}
    for slot in archived:
        groups.setdefault(names[private_site(slot)[1]], []).append(slot)
    assert {frozenset(ss) for ss in groups.values()} == {frozenset(p) for p in schedule}
    assert tri.isSphere()
    return tri, names, schedule, before, lengths


def verify(order, other=None):
    tri, _, _, before, lengths = construct(order, other)
    return before, tri.size(), lengths


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("order", nargs="*", type=int, default=[0, 2, 4, 1, 3])
    parser.add_argument(
        "--short-target-other",
        nargs="+",
        type=int,
        help="Second source permutation in the short-target stock",
    )
    args = parser.parse_args()
    before, final, lengths = verify(args.order, args.short_target_other)
    print(f"Before_terminal={before} final={final} front_lengths={lengths}")
