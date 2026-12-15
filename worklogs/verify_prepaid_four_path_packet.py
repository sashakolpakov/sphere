"""Replay the 336-cell marked packet and its two 340-cell completions."""

from argparse import ArgumentParser
from collections import Counter, defaultdict

from verify_bulk_meridian_transfer import pages
from verify_bulk_permutation_edge_registers import R, compress, cyclic
from verify_coidentifying_cohort_tips import between
from verify_folding_an_embedded_bigon import fold_bigon
from verify_four_transit_torus import stock
from verify_matching_writes_along_two_face_bridges import cap, triangle_flag
from verify_two_active_rails_with_named_stations import angular_faces
from verify_two_choice_meridian_splice import at


def face(tri, flag):
    return tri.tetrahedron(flag[0]).triangle(flag[1])


def wheel(edge):
    return [
        (em.simplex().index(), em.vertices()[0], em.vertices()[1])
        for em in edge.embeddings()
    ]


def registered_axes(tri):
    return tri.tetrahedron(18).edge(0, 2), tri.tetrahedron(198).edge(0, 2)


def mark_b(tri):
    h_axis, d_axis = registered_axes(tri)
    r, u = at(tri, (18, 2)), at(tri, (198, 0))
    rim = tri.tetrahedron(20).edge(0, 3)
    assert rim == tri.tetrahedron(212).edge(2, 3)
    flags = []
    for rail, tip in ((h_axis, r), (d_axis, u)):
        (flag,) = [
            (f, k)
            for f, k in angular_faces(rim, tip)
            if rail in [f.edge(j) for j in range(3)]
        ]
        flags.extend(flag)
    start = tri.size()
    assert tri.zeroTwoMove(*flags)
    first = tri.tetrahedron(start)
    a, b = [
        next(i for i in range(4) if first.vertex(i).index() == tip) for tip in (r, u)
    ]
    return start, a, b


def exterior_state(tri, mark):
    hr, du = registered_axes(tri)
    r, u = at(tri, (18, 2)), at(tri, (198, 0))
    ru = tri.tetrahedron(mark[0]).edge(*mark[1:])
    for axis, opposite in ((hr, u), (du, r)):
        assert any(
            ru in [f.edge(i) for i in range(3)]
            for f, _ in angular_faces(axis, opposite)
        )
    return tuple(cyclic(wheel(e)) for e in (hr, du))


def check_read(tri, mark, exterior):
    assert exterior_state(tri, mark) == exterior
    src, cap_tip, tgt = [at(tri, f) for f in ((19, 1), (298, 3), (202, 1))]
    hr, du = registered_axes(tri)
    assert len(angular_faces(hr, src)) == len(angular_faces(du, tgt)) == 1
    assert between(tri, src, cap_tip) and between(tri, cap_tip, tgt)


def working_cells(tri):
    q, h, d = [at(tri, f) for f in ((0, 0), (0, 2), (0, 3))]
    rims = {tri.tetrahedron(18 + i).edge(0, 3).index(): i for i in range(3, 18)}
    counts = defaultdict(Counter)
    for hh, dd, edge, _ in pages(tri, q, h, d):
        if edge in rims:
            counts[hh, dd][rims[edge]] += 1
    return counts


def one_working_cell(tri):
    (counts,) = working_cells(tri).values()
    assert counts == Counter({i: 2 for i in range(3, 18)})


def prepare():
    tri, n = stock(auxiliary=True)
    assert n == 18 and tri.size() == 292
    q, h, d = [at(tri, f) for f in ((0, 0), (0, 2), (0, 3))]
    assert tri.vertex(q).linkEulerChar() == -34
    compress(tri, q, h, d, face(tri, (140, 1)).index(), face(tri, (0, 1)).index())
    assert tri.vertex(q).linkEulerChar() == -32
    mark = mark_b(tri)
    exterior = exterior_state(tri, mark)
    flags = [
        (0, 1, (2, 3, 0)),
        (1, 1, (2, 3, 0)),
        (1, 3, (1, 2, 0)),
        (77, 0, (3, 1, 2)),
        (165, 2, (1, 3, 0)),
        (147, 3, (1, 0, 2)),
        (235, 2, (3, 1, 0)),
    ]
    charts = cap(tri, flags, require_sphere=False)
    assert charts[0][0] == 298
    tip = at(tri, (298, 3))
    assert tri.vertex(tip).linkEulerChar() == 2
    assert tri.vertex(q).linkEulerChar() == -30
    cap(
        tri,
        [triangle_flag(face(tri, z), (q, d, tip)) for z in ((298, 0), (309, 0))],
        require_sphere=False,
    )
    ear = [(72, 3), (228, 3)]
    ends = cap(
        tri, [triangle_flag(face(tri, z), (q, d, h)) for z in ear], require_sphere=False
    )
    disk = [(ends[0][0], 2), (201, 0), (306, 3), (224, 3), (ends[1][0], 2), (228, 1)]
    fold_bigon(tri, disk, at(tri, (0, 0)), at(tri, (0, 3)))
    assert tri.size() == 336
    assert [v.linkEulerChar() for v in tri.vertices() if v.isIdeal()] == [-30]
    assert tri.isValid() and tri.isOrientable() and tri.isConnected()
    one_working_cell(tri)
    check_read(tri, mark, exterior)
    return tri, mark, exterior


def triangle_edge(f, u, v):
    vertices = [f.vertex(i).index() for i in range(3)]
    assert u in vertices and v in vertices and u != v
    return f.edge(3 - vertices.index(u) - vertices.index(v))


def payment_words(tri):
    q, h, d, r, u = [at(tri, z) for z in ((0, 0), (0, 2), (0, 3), (18, 2), (198, 0))]
    donor_v, source_w = at(tri, (162, 2)), at(tri, (54, 0))
    for poles, opposite, payments, faces1, faces2, final in (
        (
            (donor_v, u, d),
            h,
            ((176, 1), (235, 3)),
            (463, 535),
            (504, 533),
            (tri.tetrahedron(212).edge(2, 3), tri.tetrahedron(17).edge(1, 2)),
        ),
        (
            (source_w, r, h),
            d,
            ((55, 1), (56, 1)),
            (130, 133),
            (76, 79),
            (tri.tetrahedron(19).edge(0, 3), tri.tetrahedron(20).edge(0, 3)),
        ),
    ):
        first, middle, last = poles
        frontier = [triangle_edge(face(tri, z), first, opposite) for z in payments]
        for a, b, indices in ((first, middle, faces1), (middle, last, faces2)):
            triangles = [tri.triangle(i) for i in indices]
            assert frontier == [triangle_edge(f, a, opposite) for f in triangles]
            assert triangle_edge(triangles[0], a, b) == triangle_edge(
                triangles[1], a, b
            )
            frontier = [triangle_edge(f, b, opposite) for f in triangles]
        assert tuple(frontier) == final


def verify(homology=False):
    tri, mark, ext = prepare()
    payment_words(tri)
    result = {}
    for name, positions, roles in [
        ("donor", [(176, 1), (235, 3)], [(162, 2), (176, 3), (0, 0)]),
        ("source", [(55, 1), (56, 1)], [(54, 0), (0, 3), (0, 0)]),
    ]:
        x = R.Triangulation3(tri)
        order = tuple(at(x, z) for z in roles)
        cap(
            x,
            [triangle_flag(face(x, z), order) for z in positions],
            require_sphere=False,
        )
        assert x.size() == 340 and x.isValid() and x.isOrientable() and x.isConnected()
        assert [v.linkEulerChar() for v in x.vertices() if v.isIdeal()] == [-28]
        check_read(x, mark, ext)
        if name == "donor":
            one_working_cell(x)
        if homology:
            assert x.homology().isFree(15)
        result[name] = x
    return result


if __name__ == "__main__":
    ap = ArgumentParser()
    ap.add_argument("--homology", action="store_true")
    verify(ap.parse_args().homology)
    print(
        "Both 340-tetrahedron tables retain the two marked reads; each has one genus-15 boundary."
    )
