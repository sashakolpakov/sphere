"""Split native ear-cap centres and verify two successive pairs of terminal exchanges."""

from functools import partial
from itertools import product

from verify_crossed_ear_portal import (
    cap_word,
    carry,
    check_numerical_rail,
    incident_faces,
    prepare_ear,
    switch_ears,
)
from verify_crossing_ear_matchings import chart
from verify_native_permutation_path_fillings import ends, face_flag
from verify_printed_pair_on_private_radial_pages import local_move
from verify_private_axis_radial_print import material
from verify_repeated_radial_splices import (
    R,
    bisect_map,
    blowup,
    cycle,
    images,
    link_data,
)
from verify_single_cone_slit import insert_cone

ROWS = (
    (0, 24, list(range(2, 25))),
    (12, 36, list(range(12, 0, -1)) + list(range(26, 37))),
    (3, 27, list(range(5, 14)) + list(range(36, 28, -1))),
    (15, 39, list(range(15, 3, -1)) + list(range(29, 40))),
)
JUNCTIONS = ((1, "A", 12, 11), (1, "C", 36, 35), (2, "A", 5, 6), (2, "C", 29, 30))
PAIRS = [(x + 1, y + 1) for x, y, _ in ROWS]


def q(i):
    return f"q{i}"


def direct_cap(tri, names, word):
    choices = []
    for a, b in cycle(word):
        roles = ("m", a, b)
        choices.append(
            [
                face_flag(tri, face, tuple(names[v] for v in roles))
                for face in incident_faces(tri, names, roles)
            ]
        )
    for flags in product(*choices):
        if len({ends(tri, f)[0] for f in flags}) != len(flags):
            continue
        if any(ends(tri, f)[1] != ends(tri, g)[0] for f, g in cycle(flags)):
            continue
        if len({tri.tetrahedron(k).triangle(j).index() for k, j, _ in flags}) != len(
            flags
        ):
            continue
        out = R.Triangulation3(tri)
        panels = [("m", j, (j + 1) % len(flags)) for j in range(len(flags))]
        start, _ = insert_cone(out, panels, flags, check_closed=False)
        return out, carry(tri, out, names), out.tetrahedron(start).vertex(0).index()
    raise AssertionError(f"No simple true cycle for {word}")


def history():
    tri, names, _ = chart(16)
    spent = set()
    for row, (x, y, interval) in enumerate(ROWS):
        path = [q(i) for i in interval if i % 3 != 1 or i in spent]
        for site in (x, y):
            names = prepare_ear(tri, names, tuple(q(site + j) for j in range(3)))
        tri, names = switch_ears(tri, names, q(x + 1), q(y + 1))
        names[f"h{row}"] = names["middle"]
        tri, names, centre = direct_cap(tri, names, ("middle", *path))
        names[f"z{row}"] = centre
        start = tri.size()
        tri, names = cap_word(tri, names, "t", ("middle", q(x + 1)))
        names[f"c{row}"] = tri.tetrahedron(start + 4).vertex(0).index()
        for j in range(2):
            names[f"d{row}{j}"] = tri.tetrahedron(start + 2 * j).vertex(0).index()
        check_numerical_rail(tri, names, 48, PAIRS[: row + 1], PAIRS[row])
        spent.update((x + 1, y + 1))
    return tri, names


def split_centre(tri, names, row, *, old=None, bank_guards=(11, 35)):
    tag = f"z{row}"
    link, inclusion, labels = link_data(tri, names[tag])
    if old is None:
        old = PAIRS[row - 1][0]
    breaks = {names[f"h{row}"], names[q(old)]}
    cut = set()
    for edge in link.edges():
        ends = {labels[edge.vertex(j).index()] for j in (0, 1)}
        if names["m"] in ends and ends & breaks:
            em = edge.embedding(0)
            i = em.simplex().index()
            p = inclusion.facetPerm(i)
            cut.add((inclusion.simpImage(i), p[em.edge()], p[3]))
    assert len(cut) == 4
    out = R.Triangulation3(tri)
    seam = blowup(out, names[tag], cut)
    transport = images(tri, out, {i: [(i, range(4))] for i in range(tri.size())})
    assert all(len(transport[v]) == 1 for k, v in names.items() if k != tag)
    labels = {k: next(iter(transport[v])) for k, v in names.items() if k != tag}
    cell = out.tetrahedron(seam)
    for bank, guard in zip(("A", "C"), map(q, bank_guards), strict=True):
        candidates = []
        for j in (0, 1):
            labels["candidate"] = cell.vertex(j).index()
            if incident_faces(out, labels, ("m", "candidate", guard)):
                candidates.append(labels["candidate"])
        (labels[tag + bank],) = candidates
    del labels["candidate"]
    assert labels[tag + "A"] != labels[tag + "C"]
    assert cell.edge(0, 1).degree() == 4
    result, mapping, _ = bisect_map(out, cell.edge(0, 1))
    assert result.size() == tri.size() + 8
    return result, {k: mapping[v] for k, v in labels.items()}


def exchange_at_ends(tri, names, split):
    for row, side, a, b in JUNCTIONS:
        bank = side if split else ""
        centres = {names[f"z{i}{bank}"] for i in (row, row + 1)}
        for f in incident_faces(tri, names, ("m", q(a), q(b))):
            face = tri.triangle(f)
            old = {em.simplex().vertex(em.face()).index() for em in face.embeddings()}
            if old == centres:
                names = local_move(tri, names, partial(tri.pachner, face))
                assert names is not None
                break
        else:
            raise AssertionError(f"Missing common terminal face at {a}, {b}")
    return names


def disk_surface(faces):
    surface = R.Triangulation2()
    sides = {}
    for i, face in enumerate(faces):
        surface.newTriangle()
        em = face.embedding(0)
        tet, p = em.simplex(), em.vertices()
        assert len(set(material(face))) == 3
        for j in range(3):
            a, b = (j + 1) % 3, (j + 2) % 3
            edge = tet.edge(p[a], p[b]).index()
            sides.setdefault(edge, []).append((i, j, tet.vertex(p[a]).index()))
    for occurrences in sides.values():
        if len(occurrences) == 1:
            continue
        (i, j, first), (k, h, other) = occurrences
        perm = [0] * 3
        perm[j] = h
        perm[(j + 1) % 3] = (h + (1 if first == other else 2)) % 3
        perm[(j + 2) % 3] = 3 - h - perm[(j + 1) % 3]
        surface.triangle(i).join(j, surface.triangle(k), R.Perm3(*perm))
    return surface, [
        edge for edge, occurrences in sides.items() if len(occurrences) == 1
    ]


def bounded_disk(tri, names, row, a, b):
    z, y = f"z{row}", f"z{row + 1}"
    h, w, c = f"h{row}", q(PAIRS[row][0]), f"c{row}"
    detours = [f"d{row}{j}" for j in (0, 1)]
    words = [(z, y, q(g)) for g in (a, b)]
    words += [(s, v, q(g)) for s, v in ((z, h), (y, w), (h, w)) for g in (a, b)]
    words += [(h, w, d) for d in detours]
    words += [(c, s, d) for s in (h, w) for d in detours]
    faces = []
    for word in words:
        (f,) = incident_faces(tri, names, word)
        faces.append(tri.triangle(f))
    assert len({f.index() for f in faces}) == 14
    surface, boundary = disk_surface(faces)
    assert surface.isValid() and surface.isConnected() and surface.eulerChar() == 1
    assert surface.countBoundaryComponents() == 1 and len(boundary) == 2
    for e in boundary:
        assert {tri.edge(e).vertex(j).index() for j in (0, 1)} == {names[z], names[y]}
    materials = {v for f in faces for v in material(f)}
    assert surface.countVertices() == len(materials)
    return materials


def check_output(tri, names):
    assert tri.isValid() and tri.isClosed()
    check_numerical_rail(tri, names, 48, PAIRS, PAIRS[-1])
    check = R.Triangulation3(tri)
    check.simplify()
    assert check.isSphere()


def check():
    initial, seed = history()
    tri = R.Triangulation3(initial)
    names = exchange_at_ends(tri, dict(seed), False)
    first = bounded_disk(tri, names, 1, 12, 36)
    second = bounded_disk(tri, names, 2, 5, 29)
    assert first & second == {names["z2"]}
    check_output(tri, names)
    print(
        f"Unsplit: {tri.size()} tetrahedra, two 14-face disks meeting at one material."
    )

    tri, names = initial, seed
    for row in (1, 2, 3):
        tri, names = split_centre(tri, names, row)
    centres = {names[f"z{i}{s}"] for i in (1, 2, 3) for s in "AC"}
    assert not any(
        {e.vertex(j).index() for j in (0, 1)} <= centres for e in tri.edges()
    )
    names = exchange_at_ends(tri, names, True)
    centres = {names[f"z{i}{s}"] for i in (1, 2, 3) for s in "AC"}
    edges = [
        {e.vertex(j).index() for j in (0, 1)}
        for e in tri.edges()
        if {e.vertex(j).index() for j in (0, 1)} <= centres
    ]
    expected = [
        {names[f"z{i}{s}"], names[f"z{i + 1}{s}"]} for i in (1, 2) for s in "AC"
    ]
    assert len(edges) == 4 and all(e in edges for e in expected)
    check_output(tri, names)
    print(
        f"Split: {tri.size()} tetrahedra, four centre edges in two three-vertex paths."
    )


if __name__ == "__main__":
    check()
