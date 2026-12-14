"""Check the pilot meridians, collapse, and retained late order in a ten-packet sphere."""

from collections import defaultdict
from functools import partial
from itertools import pairwise

from verify_crossed_ear_portal import (
    incident_faces,
    prepare_ear,
    sphere_chart,
    switch_ears,
)
from verify_crossing_ear_matchings import link_graph
from verify_mirrored_ear_unlink import confirm_disk, material, q
from verify_native_permutation_path_fillings import ends
from verify_printed_pair_on_private_radial_pages import local_move, true_edges
from verify_repeated_radial_splices import bisect_map, cycle
from verify_split_guard_ear_sequence import circular_equal, opposite, propagate, rail
from verify_twisted_rear_ear_transversals import fill

# Each pair identifies the incoming true polar edge and the ambient triangle
# of that step. Material words alone have multiple lifts in these links.
CERTIFICATE = [
    (
        6,
        [(432, 754), (442, 761), (443, 756), (108, 643), (407, 645), (119, 736)],
        [(436, 730), (343, 716), (432, 717), (347, 739)],
    ),
    (
        2,
        [
            (498, 876),
            (508, 883),
            (509, 878),
            (36, 628),
            (411, 826),
            (483, 819),
            (104, 102),
            (101, 579),
            (86, 84),
            (83, 571),
            (68, 66),
            (65, 563),
            (50, 48),
            (47, 858),
        ],
        [(510, 860), (317, 751), (466, 752), (321, 869)],
    ),
    (
        8,
        [
            (572, 1012),
            (582, 1019),
            (583, 1014),
            (136, 133),
            (133, 586),
            (118, 115),
            (115, 855),
            (496, 939),
            (549, 934),
            (410, 683),
            (147, 994),
        ],
        [(581, 993), (349, 762), (471, 763), (353, 1002)],
    ),
    (
        0,
        [
            (656, 1168),
            (666, 1175),
            (667, 1170),
            (165, 597),
            (409, 1119),
            (636, 1113),
            (559, 941),
            (30, 29),
            (27, 533),
            (12, 11),
            (9, 1150),
        ],
        [(665, 1149), (301, 737), (476, 738), (305, 1158)],
    ),
    (
        4,
        [
            (734, 1312),
            (744, 1319),
            (745, 1314),
            (62, 998),
            (565, 1254),
            (714, 1248),
            (646, 1134),
            (508, 826),
            (94, 91),
            (91, 554),
            (76, 73),
            (73, 1294),
        ],
        [(744, 1294), (321, 739), (478, 740), (325, 1303)],
    ),
    (
        9,
        [
            (814, 1460),
            (824, 1467),
            (825, 1462),
            (140, 135),
            (137, 1163),
            (653, 1399),
            (793, 1393),
            (725, 1258),
            (461, 671),
            (151, 1442),
        ],
        [(822, 1440), (346, 748), (481, 749), (350, 1449)],
    ),
    (
        3,
        [
            (892, 1604),
            (902, 1611),
            (903, 1606),
            (44, 1005),
            (571, 1284),
            (730, 1552),
            (873, 1546),
            (802, 1394),
            (58, 55),
            (55, 1586),
        ],
        [(900, 1584), (311, 721), (482, 722), (315, 1593)],
    ),
    (
        7,
        [
            (939, 1692),
            (949, 1699),
            (950, 1694),
            (104, 99),
            (101, 836),
            (516, 1428),
            (806, 1641),
            (922, 1638),
            (879, 1538),
            (661, 1101),
            (115, 1674),
        ],
        [(948, 1673), (330, 726), (483, 727), (334, 1682)],
    ),
    (
        1,
        [
            (988, 1784),
            (998, 1791),
            (999, 1786),
            (12, 1291),
            (739, 1552),
            (885, 1733),
            (970, 1730),
            (929, 1630),
            (575, 912),
            (26, 24),
            (23, 1766),
        ],
        [(997, 1765), (296, 697), (484, 698), (300, 1774)],
    ),
    (
        5,
        [
            (1037, 1876),
            (1047, 1883),
            (1048, 1878),
            (68, 1443),
            (816, 1641),
            (934, 1822),
            (1019, 1819),
            (977, 1722),
            (520, 793),
            (82, 76),
            (79, 1858),
        ],
        [(1046, 1857), (314, 704), (485, 705), (318, 1866)],
    ),
]
PILOTS = 5


def stock(count):
    rim = [q(i) for i in range(6 * count + 1)]
    faces, anchors = [], []
    for i in range(count):
        b, n, g, target, p, d = rim[6 * i : 6 * i + 6]
        faces.extend(((b, n, g), (target, p, d), (b, g, target), (b, target, d)))
        anchors.extend((b, d))
    faces.extend(("H", a, b) for a, b in cycle([*anchors, rim[-1]]))
    tri, names = sphere_chart(rim, faces)
    return tri, names, anchors, rim


def move(tri, names, simplex):
    new = local_move(tri, names, partial(tri.pachner, simplex))
    assert new is not None
    return new


def prepare(tri, names, packet):
    x = 6 * packet
    b, tip, g, target, other_tip, d = [q(x + j) for j in range(6)]
    for site in ((b, tip, g), (target, other_tip, d)):
        names = prepare_ear(tri, names, site)
    tri, names = switch_ears(tri, names, tip, other_tip)
    (face,) = (
        tri.triangle(i)
        for i in incident_faces(tri, names, ("t", "middle", tip))
        if names[g] in opposite(tri.triangle(i))
    )
    assert opposite(face) == {names[g], names[target]}
    names = move(tri, names, face)
    names = propagate(tri, names, g, target, tip)
    (face,) = (
        tri.triangle(i)
        for i in incident_faces(tri, names, ("v", g, tip))
        if opposite(tri.triangle(i)) == {names["m"], names[target]}
    )
    names = move(tri, names, face)
    (edge,) = true_edges(tri, names[g], names[tip])
    assert edge.degree() == 3
    names = move(tri, names, edge)

    strip = ("m", "v", tip)
    (face,) = (
        tri.triangle(i)
        for i in incident_faces(tri, names, strip)
        if opposite(tri.triangle(i)) == {names[b], names[target]}
    )
    (cell,) = (
        em.simplex()
        for em in face.embeddings()
        if em.simplex().vertex(em.face()).index() == names[b]
    )
    mapping = move(tri, {i: i for i in range(tri.countVertices())}, cell)
    names = {key: mapping[v] for key, v in names.items()}
    (names["D"],) = set(range(tri.countVertices())) - set(mapping.values())
    (face,) = (
        tri.triangle(i)
        for i in incident_faces(tri, names, strip)
        if opposite(tri.triangle(i)) == {names[target], names["D"]}
    )
    return tri, move(tri, names, face)


def cap_flags(tri, pole, circuit):
    choices = {}
    for a, entries in link_graph(tri, pole, set()).items():
        for _, flag in entries:
            tetrahedron, facet, _ = flag
            face = tri.tetrahedron(tetrahedron).triangle(facet).index()
            choices[a, face] = flag
    loop = [choices[x] for x in circuit]
    assert len({ends(tri, f)[0] for f in loop}) == len(loop)
    assert all(ends(tri, a)[1] == ends(tri, b)[0] for a, b in cycle(loop))
    return loop


def retire(tri, names, material_name, row):
    j = 0
    while edges := true_edges(tri, names["m"], names[material_name]):
        tri, mapping, new = bisect_map(tri, edges[0])
        names = {key: mapping[v] for key, v in names.items()}
        names[f"proxy{row}_{j}"] = new
        j += 1
    return tri, names


def cores(tri, names, red):
    chain = ["H", *(f"centre{i}" for i in range(PILOTS + 1))]
    disks = []
    for a, b in pairwise(chain):
        (edge,) = true_edges(tri, names[a], names[b])
        assert edge.degree() == 4
        rim, faces = set(), []
        for em in edge.embeddings():
            cell, p = em.simplex(), em.vertices()
            rim.add(cell.vertex(p[2]).index())
            corner = next(j for j in (p[0], p[1]) if cell.vertex(j).index() == names[b])
            faces.append(cell.triangle(corner))
        assert len(rim) == 4 and rim <= red
        confirm_disk(tri, faces, rim)
        assert {v for f in faces for v in material(f)} - red == {names[a]}
        disks.append(faces)
    return disks


def collapse(tri, red, disks):
    cells = [
        set(red),
        {
            e.index()
            for e in tri.edges()
            if {e.vertex(j).index() for j in (0, 1)} <= red
        },
        {f.index() for f in tri.triangles() if set(material(f)) <= red},
        {
            c.index()
            for c in tri.tetrahedra()
            if {c.vertex(j).index() for j in range(4)} <= red
        },
    ]
    for disk in disks:
        for f in disk:
            cells[2].add(f.index())
            cells[1].update(f.edge(j).index() for j in range(3))
            cells[0].update(material(f))

    def boundary(d, i):
        if d == 3:
            return [tri.tetrahedron(i).triangle(j).index() for j in range(4)]
        if d == 2:
            return [tri.triangle(i).edge(j).index() for j in range(3)]
        return [tri.edge(i).vertex(j).index() for j in (0, 1)]

    for d in (3, 2, 1):
        cofaces = defaultdict(set)
        for i in cells[d]:
            faces = boundary(d, i)
            assert len(set(faces)) == len(faces)
            for f in faces:
                cofaces[f].add(i)
        pending = [i for i in cells[d - 1] if len(cofaces[i]) == 1]
        while pending:
            i = pending.pop()
            if len(cofaces[i]) != 1:
                continue
            (cell,) = cofaces[i]
            cells[d].remove(cell)
            cells[d - 1].remove(i)
            for f in boundary(d, cell):
                cofaces[f].remove(cell)
                if len(cofaces[f]) == 1:
                    pending.append(f)
        assert not cells[d]
    assert len(cells[0]) == 1


def verify():
    tri, names, anchors, numeric = stock(len(CERTIFICATE))
    late = []
    for j, (packet, m_steps, t_steps) in enumerate(CERTIFICATE):
        x = 6 * packet
        tri, names = prepare(tri, names, packet)
        front = cap_flags(tri, names["m"], m_steps)
        names, centre = fill(tri, names, front, direct=True)
        names[f"centre{j}"] = centre
        back = cap_flags(tri, names["t"], t_steps)
        names, _ = fill(tri, names, back, direct=True)
        assert tri.isValid() and tri.isClosed() and tri.isSphere()
        if j <= PILOTS:
            tri, names = retire(tri, names, "H" if not j else f"centre{j - 1}", j)
        numeric.insert(numeric.index(q(x + 2)), q(x + 3))
        assert circular_equal(
            rail(tri, names, "v", "u")[0], [names[k] for k in numeric]
        )
        if j >= PILOTS:
            late.append((f"centre{j}", q(x + 3)))
    assert tri.isSphere()
    red = {names[k] for k in anchors} | {
        v for k, v in names.items() if k.startswith("proxy")
    }
    disks = cores(tri, names, red)
    collapse(tri, red, disks)
    removed = red | {v for disk in disks for f in disk for v in material(f)}
    marked = {names["v"], names["u"]}
    for i, (c, receipt) in enumerate(late):
        assert len(incident_faces(tri, names, ("v", "u", receipt))) == 2
        assert true_edges(tri, names[c], names[receipt])
        if i:
            assert true_edges(tri, names[c], names[late[i - 1][0]])
        marked.update((names[c], names[receipt]))
    assert marked.isdisjoint(removed)
    return tri.size(), len(disks), [item[0] for item in CERTIFICATE[PILOTS:]]


if __name__ == "__main__":
    size, count, order = verify()
    print(f"Tetrahedra={size} pilot_disks={count} retained_late_order={order}")
