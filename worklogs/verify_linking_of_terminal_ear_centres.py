"""Check the mod-two linking of a terminal contact cycle in the CD bank with the numbered rim."""

from collections import defaultdict, deque
from functools import partial

from verify_crossed_ear_portal import (
    cap_word,
    carry,
    check_numerical_rail,
    incident_faces,
    prepare_ear,
    switch_ears,
)
from verify_crossing_ear_matchings import chart, ear, factorial_jobs, tip
from verify_ear_carrier import boundary, check_complex, face_edges
from verify_native_permutation_path_fillings import ends, face_flag
from verify_printed_pair_on_private_radial_pages import local_move, true_edges
from verify_repeated_radial_splices import R, cycle
from verify_single_cone_slit import insert_cone


def cap_boundary(tri, names, positions, *, opposite=None):
    options = []
    for a, b in cycle(positions):
        role = ("m", a, b)
        required = opposite(a, b) if opposite is not None else None
        options.append(
            [
                face_flag(tri, i, tuple(names[z] for z in role))
                for i in incident_faces(tri, names, role)
                if required is None
                or any(
                    em.simplex().vertex(em.face()).index() == required
                    for em in tri.triangle(i).embeddings()
                )
            ]
        )

    def simple_closed_path(index, flags, visited):
        if index == len(options):
            return flags if ends(tri, flags[0])[0] == ends(tri, flags[-1])[1] else None
        for f in options[index]:
            start = ends(tri, f)[0]
            if start in visited or (flags and start != ends(tri, flags[-1])[1]):
                continue
            answer = simple_closed_path(index + 1, flags + [f], visited | {start})
            if answer is not None:
                return answer
        return None

    flags = simple_closed_path(0, [], set())
    assert flags is not None
    boundary = [("m", j, (j + 1) % len(flags)) for j in range(len(flags))]
    filled = R.Triangulation3(tri)
    index, _ = insert_cone(filled, boundary, flags, check_closed=False)
    return (
        filled,
        carry(tri, filled, names),
        filled.tetrahedron(index).vertex(0).index(),
    )


def history(width, seed):
    jobs = factorial_jobs(width, seed)
    tri, names, _ = chart(4 * width)
    spent = set()
    previous = None
    for j, (s, d) in enumerate(jobs):
        x, y = 3 * s, 3 * d
        if previous is None:
            positions = list(range(x + 2, y + 1))
        else:
            a, b = previous
            left = range(x, a, -1) if a < x else range(x + 2, a + 2)
            right = range(b + 2, y + 1) if b < y else range(b, y + 1, -1)
            positions = [*left, *right]
        labels = [f"q{v}" for v in positions if v % 3 != 1 or v in spent]
        for site in (s, d):
            names = prepare_ear(tri, names, ear(site))
        tri, names = switch_ears(tri, names, tip(s), tip(d))
        names[f"h{j}"] = names["middle"]
        tri, names, centre = cap_boundary(tri, names, ["middle", *labels])
        names[f"z{j}"] = centre
        base = tri.size()
        tri, names = cap_word(tri, names, "t", ("middle", tip(s)))
        for offset, name in ((0, f"d{j}a"), (2, f"d{j}b"), (4, f"c{j}")):
            names[name] = tri.tetrahedron(base + offset).vertex(0).index()
        spent.update((x + 1, y + 1))
        previous = (x, y)
    pairs = [(3 * s + 1, 3 * d + 1) for s, d in jobs]
    check_numerical_rail(tri, names, 12 * width, pairs, pairs[-1])
    check = R.Triangulation3(tri)
    check.simplify()
    assert check.isSphere()
    return tri, names, pairs


def numerical_cycles(tri, names, pairs, n):
    (rail,) = true_edges(tri, names["m"], names["v"])
    intervals = defaultdict(list)
    for emb in rail.embeddings():
        tet, p = emb.simplex(), emb.vertices()
        x, y = (tet.vertex(p[j]).index() for j in (2, 3))
        intervals[frozenset((x, y))].append((tet.index(), p[2], p[3]))
    paths = []
    for a, b in [(0, n), *pairs]:
        path = []
        for i in range(a, b):
            x, y = (names[f"q{j % n}"] for j in (i, i + 1))
            ((k, s, t),) = intervals[frozenset((x, y))]
            path.append(
                (k, s, t) if tri.tetrahedron(k).vertex(s).index() == x else (k, t, s)
            )
        paths.append(path)
    return paths


def dual_push_off(tri, path):
    """Return the triangles met an odd number of times by a push-off of the edge walk."""
    crossed = set()
    for (k, _, terminal), (j, initial, _) in cycle(path):
        root, goal = (k, terminal), (j, initial)
        queue = deque([root])
        parent = {root: None}
        while goal not in parent:
            cell, corner = queue.popleft()
            tet = tri.tetrahedron(cell)
            for f in range(4):
                if f == corner:
                    continue
                next_flag = (
                    tet.adjacentTetrahedron(f).index(),
                    tet.adjacentGluing(f)[corner],
                )
                if next_flag not in parent:
                    parent[next_flag] = ((cell, corner), tet.triangle(f).index())
                    queue.append(next_flag)
        while goal != root:
            goal, face = parent[goal]
            crossed.symmetric_difference_update((face,))
    return crossed


def linking_reduction(tri, paths):
    intersections = [dual_push_off(tri, path) for path in paths]
    pivots = {}

    def reduce_chain(chain, parity=0):
        while chain and (h := chain.bit_length() - 1) in pivots:
            row, signature = pivots[h]
            chain ^= row
            parity ^= signature
        return chain, parity

    for face in tri.triangles():
        boundary = 0
        for j in range(3):
            boundary ^= 1 << face.edge(j).index()
        parity = sum(
            (face.index() in hits) << i for i, hits in enumerate(intersections)
        )
        boundary, parity = reduce_chain(boundary, parity)
        if boundary:
            pivots[boundary.bit_length() - 1] = (boundary, parity)
        else:
            assert parity == 0
    return reduce_chain


def pole_bigon(tri, names, row):
    spokes = true_edges(tri, names["m"], names[f"z{row}"])
    assert len(spokes) == 2
    return boundary(e.index() for e in spokes)


def verify_rear_link(tri, names, row, pair, rim):
    """Read the two slot directions on the four-sector link of the rear centre edge."""
    (axis,) = true_edges(tri, names["k"], names["t"])
    p = names[f"q{pair[0]}"]
    slot_spokes = []
    for x in pair:
        flags = {}
        for emb in axis.embeddings():
            tet, order = emb.simplex(), emb.vertices()
            tips = (order[2], order[3])
            for a, b in (tips, tips[::-1]):
                if tet.vertex(a).index() != p:
                    continue
                edge = tet.edge(a, b).index()
                if edge in (rim[x - 1], rim[x]):
                    t = next(
                        j
                        for j in (order[0], order[1])
                        if tet.vertex(j).index() == names["t"]
                    )
                    flags[edge] = tet.edge(a, t).index()
        assert set(flags) == {rim[x - 1], rim[x]} and len(set(flags.values())) == 1
        slot_spokes.append(flags[rim[x]])
    assert slot_spokes[0] != slot_spokes[1]
    (cp,) = true_edges(tri, p, names[f"c{row}"])
    detours = [names[f"d{row}{side}"] for side in ("a", "b")]
    sectors = []
    for emb in cp.embeddings():
        tet, order = emb.simplex(), emb.vertices()
        corner = next(j for j in (order[0], order[1]) if tet.vertex(j).index() == p)
        opposite = (order[2], order[3])
        d = next(j for j in opposite if tet.vertex(j).index() in detours)
        t = next(j for j in opposite if tet.vertex(j).index() == names["t"])
        sectors.append(
            (
                detours.index(tet.vertex(d).index()),
                slot_spokes.index(tet.edge(corner, t).index()),
            )
        )
    assert sorted(sectors) == [(0, 0), (0, 1), (1, 0), (1, 1)]


def verify_core(tri, names, pairs):
    def faces(count, *word):
        matches = incident_faces(tri, names, word)
        assert len(matches) == count
        return set(matches)

    rim = [
        tri.tetrahedron(k).edge(a, b).index()
        for k, a, b in numerical_cycles(tri, names, [], 48)[0]
    ]
    core = set()
    for i, (x, _) in enumerate(pairs):
        h, p, c = f"h{i}", f"q{x}", f"c{i}"
        row = faces(2, "m", f"z{i}", h) | faces(2, "m", h, p)
        for detour in (f"d{i}a", f"d{i}b"):
            row |= faces(1, h, p, detour)
            row |= faces(1, c, h, detour) | faces(1, c, p, detour)
        expected = pole_bigon(tri, names, i)
        if i + 1 < len(pairs):
            row |= faces(2, "m", f"z{i + 1}", p)
            expected ^= pole_bigon(tri, names, i + 1)
        assert boundary(e for f in row for e in face_edges(tri.triangle(f))) == expected
        verify_rear_link(tri, names, i, pairs[i], rim)
        core |= row
    (rail,) = true_edges(tri, names["m"], names["v"])
    star = {
        emb.simplex().triangle(j).index() for emb in rail.embeddings() for j in range(4)
    }
    assert (len(core), len(star)) == (94, 144)
    assert [check_complex(tri, s)[1] for s in (core, star, core | star)] == [0, 7, 5]


def verify():
    tri, names, pairs = history(4, 13)
    verify_core(tri, names, pairs)
    flips = [(2, 5, 42, 41), (5, 4, 36, 35), (4, 3, 29, 30), (3, 2, 36, 35)]
    for a, b, g, h in flips:
        opposite = {names[f"z{a}"], names[f"z{b}"]}
        (face,) = [
            tri.triangle(j)
            for j in incident_faces(tri, names, ("m", f"q{g}", f"q{h}"))
            if {
                em.simplex().vertex(em.face()).index()
                for em in tri.triangle(j).embeddings()
            }
            == opposite
        ]
        names = local_move(tri, names, partial(tri.pachner, face))
        assert names is not None
    reduce_chain = linking_reduction(tri, numerical_cycles(tri, names, pairs, 48))
    circuit = 0
    for a, b, _, _ in flips:
        (e,) = true_edges(tri, names[f"z{a}"], names[f"z{b}"])
        circuit ^= 1 << e.index()
    assert reduce_chain(circuit) == (0, 16)
    for row in range(8):
        assert reduce_chain(pole_bigon(tri, names, row)) == (
            0,
            sum(1 << (j + 1) for j in range(row, 8)),
        )
    print(
        f"{tri.size()} tetrahedra; the CD contact cycle 2–5–4–3–2 links precisely the numerical subarc {pairs[3]}."
    )
    print("Each of the eight pole bigons links its own and every later matched subarc.")


if __name__ == "__main__":
    verify()
