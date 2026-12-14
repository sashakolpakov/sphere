"""Sew a regular donor to the multiply pinched cap beside two retained numerical receipts."""

from collections import Counter, defaultdict
from itertools import product

from verify_linking_at_a_notched_radial_pair import shared_tip_stock
from verify_printed_pair_on_private_radial_pages import receipt_wings
from verify_repeated_radial_splices import glue
from verify_zero_span_radial_pairs import (
    R,
    images,
    material,
    points,
    sew_disks,
    true_edges,
)


def normalize(tri, faces):
    if len(set(faces)) < len(faces):
        return None
    table = [tri.triangle(f) for f in faces]
    sectors = defaultdict(list)
    for i, face in enumerate(table):
        for j in range(3):
            sectors[face.edge(j).index()].append((i, j))
    surface = R.Triangulation2()
    cells = [surface.newTriangle() for _ in table]
    for occ in sectors.values():
        if len(occ) == 1:
            continue
        if len(occ) != 2:
            return None
        (i, j), (k, l) = occ
        src, dst = material(table[i]), material(table[k])
        perm = [l if n == j else dst.index(src[n]) for n in range(3)]
        cells[i].join(j, cells[k], R.Perm3(*perm))
    if not (
        surface.isValid()
        and surface.isConnected()
        and surface.isOrientable()
        and surface.countBoundaryComponents() == 1
        and surface.eulerChar() == 1
    ):
        return None
    projection = {}
    for i, face in enumerate(cells):
        for j, vertex in enumerate(material(table[i])):
            key = face.vertex(j).index()
            assert projection.setdefault(key, vertex) == vertex
    counts = Counter(projection.values())
    if any(
        not surface.vertex(d).isBoundary()
        for d, m in projection.items()
        if counts[m] > 1
    ):
        return None
    return surface, projection


def pad(tri, names, faces):
    surface, labels = normalize(tri, faces)
    assert Counter(labels.values())[names["a"]] == 2
    assert len(set(labels.values())) + 1 == len(labels)
    new = R.Triangulation3(tri)
    cuts = []
    for i in faces:
        face = tri.triangle(i)
        flags = sorted(
            face.embeddings(),
            key=lambda e: e.simplex().vertex(e.face()).index() != names["tip"],
        )
        assert flags[0].simplex().vertex(flags[0].face()).index() == names["tip"]
        assert flags[1].simplex().vertex(flags[1].face()).index() != names["tip"]
        cuts.append(
            [
                (
                    e.simplex().index(),
                    [
                        next(
                            j
                            for j in range(4)
                            if j != e.face() and v == points(e.simplex())[j]
                        )
                        for v in material(face)
                    ]
                    + [e.face()],
                )
                for e in flags
            ]
        )
    for (i, order), _ in cuts:
        new.tetrahedron(i).unjoin(order[3])
    cones = [[new.newTetrahedron() for _ in faces] for _ in (0, 1)]
    for i, pair in enumerate(cuts):
        for side, (j, perm) in enumerate(pair):
            cones[side][i].join(3, new.tetrahedron(j), R.Perm4(*perm))
    for i, face in enumerate(surface.triangles()):
        for j in range(3):
            other = face.adjacentTriangle(j)
            if other is None:
                cones[0][i].join(j, cones[1][i], R.Perm4())
            elif i < other.index():
                p = face.adjacentGluing(j)
                for side in (0, 1):
                    cones[side][i].join(
                        j, cones[side][other.index()], R.Perm4(p[0], p[1], p[2], 3)
                    )
    assert new.isSphere() and new.size() == tri.size() + 2 * len(faces)
    change = images(tri, new, {i: [(i, range(4))] for i in range(tri.size())})
    outside = {}
    for tet in tri.tetrahedra():
        verts = points(tet)
        if names["tip"] not in verts:
            for j, vertex in enumerate(verts):
                outside.setdefault(
                    vertex, new.tetrahedron(tet.index()).vertex(j).index()
                )
    names = {
        k: next(iter(change[v])) if len(change[v]) == 1 else outside[v]
        for k, v in names.items()
    }
    return new, names, [t.triangle(3).index() for t in cones[0]]


def gate(tri, names, site, cap):
    pole = ("u", "v", "m", "w_" + site, "t", "k")
    words = [(s, pole[(i + 1) % 6], site) for i, s in enumerate(pole)]
    words += [("m", "a", "b"), ("w_" + site, "m", "b")]
    choices = [
        [
            f.index()
            for f in tri.triangles()
            if set(material(f)) == {names[k] for k in w}
        ]
        for w in words
    ]
    expected = {names[k] for k in ("u", "a", "t")}
    for selected in product(*choices):
        faces = list(selected) + cap
        result = normalize(tri, faces)
        if result:
            surface, labels = result
            counts = Counter(labels.values())
            if {p for p, n in counts.items() if n > 1} == expected and max(
                counts.values()
            ) == 2:
                return faces, surface, labels
    raise ValueError(site)


def donor(surface, labels, clock):
    words = [tuple(f.vertex(j).index() for j in range(3)) for f in surface.triangles()]
    mesh = [w + (p,) for w in words for p in (-1, -2)]
    for e in surface.edges():
        if e.isBoundary():
            mesh.append((-1, -2, e.vertex(0).index(), e.vertex(1).index()))
    tri = R.Triangulation3()
    ports = defaultdict(list)
    table = {}
    for i, w in enumerate(mesh):
        tet = tri.newTetrahedron()
        table[i] = 0, w
        if w[:2] == (-1, -2) and {labels[n] for n in w[2:]} == clock:
            tet.setDescription("new receipt")
        for j in range(4):
            ports[frozenset(w[:j] + w[j + 1 :])].append((i, j))
    for first, second in ports.values():
        glue(tri, table, first, second)
    names = {
        n: tri.tetrahedron(i).vertex(j).index()
        for i, w in enumerate(mesh)
        for j, n in enumerate(w)
    }
    assert tri.isSphere()
    return (tri, names), (
        [tri.tetrahedron(2 * i).triangle(3).index() for i in range(len(words))],
        words,
    )


def prepared_stock():
    stock, v = shared_tip_stock()
    # These nine faces lie opposite the shared tip in the strip between its triangular
    # and quadrilateral link circuits. The normalization verifies their incidences.
    cap = [725, 737, 745, 751, 760, 799, 801, 816, 817]
    return pad(stock, v, cap)


def verify():
    tri, v, inner = prepared_stock()
    for i in range(4, 16):
        faces, surface, labels = gate(tri, v, f"x{i}", inner)
        assert len(faces) == 17
        sample, (other_faces, words) = donor(surface, labels, {v["k"], v["t"]})
        for sign in (-1, 1):
            result = sew_disks(
                (tri, labels), sample, (faces, words), (other_faces, words), sign
            )
            mapping = images(
                tri, result, {j: [(j, range(4))] for j in range(tri.size())}
            )
            names = {
                k: next(iter(mapping[n])) for k, n in v.items() if len(mapping[n]) == 1
            }
            assert receipt_wings(result, names, {names["tip"]}) == {
                2: names["tip"],
                3: names["tip"],
            }
            (edge,) = true_edges(result, names["k"], names["t"])
            assert (
                sum(
                    g.simplex().description() == "new receipt"
                    for g in edge.embeddings()
                )
                == 1
            )
            assert result.size() == 473 and result.isSphere()


def face_flag(face):
    flag = face.embedding(0)
    return flag.simplex().index(), flag.face()


def follow_charts(tri, result, active, site, surface, labels, names):
    """Lift each remaining chart to a coherent shore wherever it meets this cut."""
    banks = {}
    for index, face in enumerate(active[site]):
        model = surface.triangle(index)
        vertices = [labels[model.vertex(j).index()] for j in range(3)]
        copies = {}
        for emb in tri.triangle(face).embeddings():
            tet = emb.simplex()
            facet = emb.face()
            order = [
                next(j for j in range(4) if j != facet and points(tet)[j] == v)
                for v in vertices
            ] + [facet]
            side = tet.orientation() * R.Perm4(*order).sign() * model.orientation()
            copies[side] = result.tetrahedron(tet.index()).triangle(facet).index()
        assert set(copies) == {-1, 1}
        banks[face] = copies

    next_charts = {}
    pinches = {names[c] for c in ("u", "a", "t")}
    for other, chart in active.items():
        if other == site:
            continue
        for side in (-1, 1):
            candidate = []
            for face in chart:
                if face in banks:
                    candidate.append(banks[face][side])
                else:
                    i, j = face_flag(tri.triangle(face))
                    candidate.append(result.tetrahedron(i).triangle(j).index())
            normalized = normalize(result, candidate)
            if normalized:
                counts = Counter(normalized[1].values())
                if (
                    max(counts.values()) == 2
                    and {v for v, n in counts.items() if n == 2} == pinches
                ):
                    next_charts[other] = candidate
                    break
        assert other in next_charts, (site, other)
    return next_charts


def write_site(state, site, stamp):
    tri, names, active = state
    faces = active[site]
    surface, labels = normalize(tri, faces)
    sample, (other_faces, words) = donor(surface, labels, {names["k"], names["t"]})
    donor_tri, donor_names = sample
    for tet in donor_tri.tetrahedra():
        if {donor_names[-1], donor_names[-2]} <= set(points(tet)):
            tet.setDescription(f"rim receipt {stamp}")
    result = sew_disks((tri, labels), sample, (faces, words), (other_faces, words), 1)
    change = images(tri, result, {i: [(i, range(4))] for i in range(tri.size())})
    current = {
        s: next(iter(change[v])) for s, v in names.items() if len(change[v]) == 1
    }
    assert receipt_wings(result, current, {current["tip"]}) == {
        2: current["tip"],
        3: current["tip"],
    }
    assert result.size() == tri.size() + 45
    return (
        result,
        current,
        follow_charts(tri, result, active, site, surface, labels, current),
    )


def ordered_rim_receipts(tri, flag):
    """Return the chronological labels and the actual opposite edge of each marked flag."""
    i, j = flag
    edge = tri.tetrahedron(i).edge(j)
    labels, opposites = [], {}
    for emb in edge.embeddings():
        tet = emb.simplex()
        description = tet.description()
        if description.startswith("rim receipt "):
            stamp = int(description.split()[-1])
            assert stamp not in opposites
            labels.append(stamp)
            opposites[stamp] = tet.edge(5 - emb.edge()).index()
    return labels, opposites


def circular_orders(word):
    return {tuple(v[i:] + v[:i]) for v in (word, word[::-1]) for i in range(len(v))}


def verify_sequence():
    tri, names, inner = prepared_stock()
    charts = {i: gate(tri, names, f"x{i}", inner)[0] for i in range(4, 16)}
    model, _ = normalize(tri, charts[4])
    rims = set()
    for i in range(8, 17):
        for j in range(3):
            if model.triangle(i).edge(j).isBoundary():
                rims.add(tri.triangle(charts[4][i]).edge(j).index())
    (numerical,) = true_edges(tri, names["k"], names["t"])
    clock = numerical.index()
    rims.add(clock)
    # KT and VA, together with the distinct four edges of A-U-G-T-A.
    assert len(rims) == 6
    flag = {}
    for edge in rims:
        emb = tri.edge(edge).embedding(0)
        flag[edge] = (emb.simplex().index(), emb.edge())
    sequence = [9, 5, 12, 4, 7, 11, 14, 6, 10, 13, 8, 15]
    state = tri, names, charts
    for i, site in enumerate(sequence):
        state = write_site(state, site, i)
        tri, _, charts = state
        expected = sorted(range(i + 1), key=sequence.__getitem__)
        admissible = circular_orders(expected)
        clock_edges = ordered_rim_receipts(tri, flag[clock])[1]
        for edge in rims:
            word, private_edges = ordered_rim_receipts(tri, flag[edge])
            assert tuple(word) in admissible
            assert private_edges == clock_edges
        if i == 0:
            across = [(p, q) for p in charts for q in charts if p < site < q]
            assert all(set(charts[p]).isdisjoint(charts[q]) for p, q in across)
            # The two sibling orders can be compared without keeping the stamp colours.
            reverse = write_site(write_site(state, 12, 1), 5, 2)
        if i == 2:
            assert tri.isoSig() == reverse[0].isoSig()
    assert tri.size() == 968
    assert expected == [3, 1, 7, 4, 10, 0, 8, 5, 2, 9, 6, 11]


if __name__ == "__main__":
    verify()
    print("12 recovered numerical sites, both donor sewings, 473 tetrahedra each")
    verify_sequence()
    print(
        "12 consecutive writes, 968 tetrahedra, matching angular orders on all six edges"
    )
