"""Replay a mixed two-face pillow, a publication fold and two fillings in S^3."""

import json
from collections import defaultdict
from pathlib import Path

from verify_coaxial_class_writes import data_circle, fill_cycle, station
from verify_compressed_radial_scar import rotation
from verify_folding_an_embedded_bigon import R, fold_bigon
from verify_native_permutation_path_fillings import ends
from verify_repeated_radial_splices import link_data


def mixed_pillow(tri, flags):
    """Slit the two stamped X-X-D faces on their distinct physical carriers."""
    sheets = []
    for index, order in flags:
        tet = tri.tetrahedron(index)
        peer = tet.adjacentTetrahedron(order[3])
        gluing = tet.adjacentGluing(order[3])
        sheets.append([(index, order), (peer.index(), [gluing[c] for c in order])])
    for index, order in flags:
        tri.tetrahedron(index).unjoin(order[3])
    cells = [tri.newTetrahedron(), tri.newTetrahedron()]
    for i in (0, 1):
        cells[0].join(i, cells[1], R.Perm4())
    for i, sheet in enumerate(sheets):
        for side, (index, order) in enumerate(sheet):
            corners = list(order)
            if i:
                corners[2], corners[3] = corners[3], corners[2]
            cells[side ^ i].join(3-i, tri.tetrahedron(index), R.Perm4(*corners))


def edge_sectors(tri, endpoint):
    return {e.index(): rotation(e) for e in tri.edges()
            if e.vertex(0).index() == e.vertex(1).index() == endpoint}


def both_shores(tri, flag, endpoint):
    e = tri.tetrahedron(flag[0]).edge(*flag[1:])
    d = [e.vertex(j).index() for j in (0, 1)]
    assert d[0] != d[1]
    # Gather every sector, including multiple occurrences on the same true loop.
    words = edge_sectors(tri, endpoint)
    return [[(i, pos) for i, word in words.items() for pos, v in enumerate(word)
             if v == tip] for tip in d]


def routes(tri, pole, endpoint, live):
    """Read all station -> qX -> qX -> station paths, labelled by the central XX."""
    link, inc, material = link_data(tri, pole)
    adjacent = defaultdict(set)
    bridges = []
    for edge in link.edges():
        em = edge.embedding(0)
        i, p = em.simplex().index(), em.vertices()
        perm = inc.facetPerm(i)
        tet = tri.tetrahedron(inc.simpImage(i))
        c, a, b = perm[3], perm[p[0]], perm[p[1]]
        u, v = tet.edge(c, a).index(), tet.edge(c, b).index()
        adjacent[u].add(v)
        adjacent[v].add(u)
        if u != v and all(material[edge.vertex(h).index()] == endpoint for h in (0, 1)):
            axis = tet.edge(a, b).index()
            bridges.extend([(u, v, axis), (v, u, axis)])
    tips = {i: station(tri, mark)[1] for i, mark in live.items()}
    return {(i, j): sorted({e for u, v, e in bridges
                            if u in adjacent[a] and v in adjacent[b]})
            for i, a in tips.items() for j, b in tips.items() if i != j}


def interval_star(tri, flag):
    i, (q, g, tip, guard) = flag
    tet = tri.tetrahedron(i)
    edge = tet.edge(tip, guard)
    cells, ring = set(), {}
    for emb in edge.embeddings():
        cell, p = emb.simplex(), emb.vertices()
        endpoints = frozenset(cell.vertex(p[j]).index() for j in (2, 3))
        assert len(endpoints) == 2 and endpoints not in ring
        ring[endpoints] = cell.edge(p[2], p[3]).index()
        cells.add(cell.index())
    assert edge.degree() == len(cells) == len(ring) == 5
    assert len(set().union(*ring)) == 5
    assert len({edge.vertex(j).index() for j in (0, 1)} - set().union(*ring)) == 2
    assert ring[frozenset(tet.vertex(j).index() for j in (q, g))] == tet.edge(q, g).index()
    return cells, ring


def check_cut_misses_intervals(tri, live, cut):
    intervals = {tri.tetrahedron(i).edge(c[2], c[3]).index() for i, c in live.values()}
    assert all(face.edge(j).index() not in intervals for face in cut for j in range(3))


def check_interval_extensions(tri, live, pole, endpoint, register, expected_cells):
    # A new station sees exactly the qX edge opposite its subdivided interval.
    # Verify the middle face for those specific directions, independent of the
    # potentially larger route sets at the two original interval endpoints.
    qx = {}
    wv = tri.tetrahedron(register[0]).edge(*register[1][:2])
    wv_ends = frozenset(wv.vertex(j).index() for j in (0, 1))
    for station_number, flag in live.items():
        cells, ring = interval_star(tri, flag)
        assert cells == expected_cells[station_number] and ring[wv_ends] == wv.index()
        qx[station_number] = ring[frozenset((pole, endpoint))]
    faces = defaultdict(set)
    for tri_face in tri.triangles():
        verts = [tri_face.vertex(j).index() for j in range(3)]
        if sorted(verts) != sorted((pole, endpoint, endpoint)):
            continue
        vertex = verts.index(pole)
        rays = frozenset(tri_face.edge(j).index() for j in range(3) if j != vertex)
        faces[rays].add(tri_face.edge(vertex).index())
    for i in (9, 10, 11):
        for j in (13, 20, 23):
            assert faces[frozenset((qx[i], qx[j]))] == ({249, 255} if j == 20 else {249})


def verify():
    path = Path(__file__).with_name("fixtures") / "mixed-carrier-before-publication.json"
    data = json.loads(path.read_text())
    tri = R.Triangulation3.tightDecoding(data["table"])
    n = tri.size()
    assert n == 351 and tri.isSphere()
    guard_rail = data["guard_rail"][0], tuple(data["guard_rail"][1])
    guards = data_circle(tri, guard_rail)
    assert len(guards) == len(set(guards)) == data["stations"]
    live = {int(i): (v[0], tuple(v[1])) for i, v in data["live_stations"].items()}
    pole = tri.tetrahedron(live[9][0]).vertex(live[9][1][0]).index()
    columns = {j: interval_star(tri, flag)[0] for j, flag in live.items()}
    assert len(set().union(*columns.values())) == sum(map(len, columns.values()))
    flags = data["stamped_faces"]
    endpoint = tri.tetrahedron(flags[0][0]).vertex(flags[0][1][0]).index()
    stamp = tri.tetrahedron(flags[0][0]).vertex(flags[0][1][2]).index()
    old_axes = []
    for i, (a, b, d, _) in flags:
        tet = tri.tetrahedron(i)
        assert tet.vertex(a).index() == tet.vertex(b).index() == endpoint
        assert tet.vertex(d).index() == stamp
        old_axes.append(tet.edge(a, b).index())
    assert old_axes == [249, 255]
    # Keep all old angular occurrences for the split-carrier audit at the end.
    occurrences = [[(em.simplex().index(), em.vertices()[0], em.vertices()[1])
                    for em in tri.edge(edge).embeddings()] for edge in old_axes]

    check_cut_misses_intervals(tri, live, [tri.tetrahedron(i).triangle(c[3]) for i, c in flags])
    mixed_pillow(tri, flags)
    stitch = (n, 2, 3)
    assert tri.tetrahedron(n).edge(2, 3).degree() == 2
    assert tri.isValid() and tri.isOrientable()
    assert [v.linkEulerChar() for v in tri.vertices() if v.linkEulerChar() != 2] == [-2]
    check_cut_misses_intervals(tri, live, [tri.triangle(i) for i in data["publication_faces"]])
    fold_bigon(tri, data["publication_faces"], pole, endpoint)
    assert len({tri.tetrahedron(n).vertex(j).index() for j in (2, 3)}) == 2

    for trace, expected in ((data["first_cap"], [0]), (data["second_cap"], [])):
        assert all(ends(tri, flag)[1] == ends(tri, trace[(j + 1) % len(trace)])[0]
                   for j, flag in enumerate(trace))
        check_cut_misses_intervals(tri, live, [tri.tetrahedron(i).triangle(f) for i, f, _ in trace])
        fill_cycle(tri, trace)
        assert [v.linkEulerChar() for v in tri.vertices() if v.linkEulerChar() != 2] == expected
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isConnected()
    recognized = R.Triangulation3(tri)
    recognized.simplify()
    assert recognized.isSphere()

    assert data_circle(tri, guard_rail) == guards
    assert tri.tetrahedron(n).edge(2, 3).degree() == 4
    new = both_shores(tri, stitch, endpoint)
    assert new == [[(249, 5), (249, 24)], [(249, 6), (249, 23)]]
    prior = [both_shores(tri, flag, endpoint) for flag in data["prior_stitches"]]
    assert prior == [
        [[(252, 5), (283, 2)], [(252, 4), (283, 3)]],
        [[(249, 18), (255, 6)], [(249, 19), (255, 5)]],
        [[(252, 14), (255, 14)], [(252, 13), (255, 15)]],
    ]
    assert [{tri.tetrahedron(i).edge(a, b).index() for i, a, b in bank}
            for bank in occurrences] == [{249, 252}, {249}]
    words = edge_sectors(tri, endpoint)
    receipts = {t: [e for e, w in words.items() if guards[t-1] in w and guards[t] in w]
                for t in data["target_stations"]}
    assert receipts == {18: [249], 14: [249]}
    check_interval_extensions(tri, live, pole, endpoint, guard_rail, columns)
    available = routes(tri, pole, endpoint, live)
    remaining = {(i, j): available[i, j] for i in (9, 10, 11) for j in (13, 20, 23)}
    assert all(carriers == ([249, 255] if j == 20 else [249])
               for (_, j), carriers in remaining.items())
    print(f"S^3 recognised, {n} -> {tri.size()} tetrahedra. "
          f"The new edge has endpoint sectors {new}.")
    print(f"Target carriers {receipts}. Remaining source-target routes {remaining}.")


if __name__ == "__main__":
    verify()
