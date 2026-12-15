"""Check material-rim identifications with two private pendant reads."""

from argparse import ArgumentParser
from itertools import product
from random import Random

from verify_bulk_meridian_transfer import pages
from verify_bulk_permutation_edge_registers import R, cyclic
from verify_coidentifying_cohort_tips import between, panel, weld_transversely
from verify_folding_an_embedded_bigon import fold_bigon
from verify_matching_writes_along_two_face_bridges import cap
from verify_private_ghost_register_writes import axis_tips
from verify_single_rail_path_writes import polygon_stock
from verify_two_choice_meridian_splice import at


def stock(groups, seed):
    rng = Random(seed)
    pair_order, singles = list(range(groups)), list(range(groups))
    rng.shuffle(pair_order)
    rng.shuffle(singles)
    perm = [
        s for a, b in zip(pair_order, singles) for s in (3 * a, 3 * a + 1, 3 * b + 2)
    ]
    width = 2 * len(perm)
    tri, donor = polygon_stock(width), polygon_stock(width)
    off = tri.size()
    host = [panel(tri, (0, 0), (0, 2), (2 * i, 3)) for i in range(len(perm))]
    target = [panel(donor, (0, 2), (2 * j, 3), (0, 0)) for j in perm]
    weld_transversely(tri, donor, host, target)
    return tri, width, off, perm


def edge_between(tri, flag, endpoint_a, endpoint_b):
    cell, _, corners = flag
    tet = tri.tetrahedron(cell)
    a, b = [
        next(c for c in corners if tet.vertex(c).index() == v)
        for v in (endpoint_a, endpoint_b)
    ]
    return tet.edge(a, b)


def advance(tri, width, off, perm, i):
    q, h, d = [at(tri, f) for f in ((0, 0), (0, 2), (0, 3))]
    sflag, tflag = (2 * i + 1, 3), (off + 2 * perm[i] + 1, 3)
    s, t = at(tri, sflag), at(tri, tflag)
    edges = [tri.tetrahedron(2 * j).edge(2, 3).index() for j in range(len(perm))]
    rows = list(pages(tri, q, h, d))
    untouched = [j for j in range(len(perm)) if j % 3 == 2 or j > i + 1]
    sector_pairs = [{(a, b) for a, b, e, _ in rows if e == edges[j]} for j in untouched]
    ((main_h, main_d),) = set.intersection(*sector_pairs)
    first, second = [
        [f for a, b, e, f in rows if (a, b, e) == (main_h, main_d, edges[j])]
        for j in (i, i + 1)
    ]
    source = [
        f
        for _, _, _, f in pages(tri, q, s, h)
        if edge_between(tri, f, q, h).index() == main_h
    ]
    target = [
        f
        for _, _, _, f in pages(tri, q, t, d)
        if edge_between(tri, f, q, d).index() == main_d
    ]
    for flags in product(first, second, source, target):
        result = R.Triangulation3(tri)
        pairs = cap(result, flags, require_sphere=False)
        disk = [result.tetrahedron(pair[0]).triangle(2).index() for pair in pairs[:2]]
        fold_bigon(result, disk, h, d)
        daughters = {at(result, (k, 3)) for pair in pairs for k in pair}
        assert len(daughters) == 2
        marked = [
            v
            for v in daughters
            if between(result, v, at(result, sflag))
            and between(result, v, at(result, tflag))
        ]
        if len(marked) != 1:
            continue
        (mark,) = marked
        (outer,) = daughters - {mark}
        qt = between(result, q, outer)
        if len(qt) != 1 or qt[0].degree() != 2:
            continue
        ex_faces = []
        for em in qt[0].embeddings():
            tet, perm4 = em.simplex(), em.vertices()
            other = next(
                perm4[j] for j in (0, 1) if tet.vertex(perm4[j]).index() == outer
            )
            ex_faces.append(tet.triangle(other))
        assert ex_faces[0] != ex_faces[1]
        common = result.tetrahedron(2 * i).edge(2, 3)
        assert common == result.tetrahedron(2 * (i + 1)).edge(2, 3)
        assert all(common in [f.edge(k) for k in range(3)] for f in ex_faces)
        remaining = list(pages(result, q, h, d))
        labels = [result.tetrahedron(2 * j).edge(2, 3).index() for j in untouched]
        working = set.intersection(
            *[{(a, b) for a, b, e, _ in remaining if e == j} for j in labels]
        )
        if not any(
            all(
                sum((a, b, e) == (hh, dd, j) for a, b, e, _ in remaining) == 2
                for j in labels
            )
            for hh, dd in working
        ):
            continue
        mflag = next(
            (k, 3) for pair in pairs for k in pair if at(result, (k, 3)) == mark
        )
        return result, (sflag, mflag, tflag)
    raise AssertionError("no compatible pair of short sectors")


def check_numbered_register(tri, axis, endpoint, opposite, rims, ghosts):
    expected = [
        item for e, g in zip(rims, ghosts) for item in (("rim", e), ("ghost", g))
    ]
    observed = []
    for em in axis.embeddings():
        te, v = em.simplex(), em.vertices()
        tip = te.vertex(v[2]).index()
        if tip == opposite:
            root = next(v[j] for j in (0, 1) if te.vertex(v[j]).index() == endpoint)
            observed.append(("rim", te.edge(root, v[2]).index()))
        else:
            observed.append(("ghost", tip))
    assert cyclic(observed) == cyclic(expected)


def verify(groups, seed):
    tri, width, off, perm = stock(groups, seed)
    marks = []
    for i in range(0, len(perm), 3):
        old = tri.size()
        genus = tri.vertex(at(tri, (0, 0))).linkEulerChar()
        tri, mark = advance(tri, width, off, perm, i)
        marks.append(mark)
        assert tri.size() == old + 16
        assert tri.vertex(at(tri, (0, 0))).linkEulerChar() == genus + 2
        src = axis_tips(tri.tetrahedron(width).edge(0, 2))
        tgt = axis_tips(tri.tetrahedron(off + 3 * width).edge(0, 2))
        edges = [tri.tetrahedron(2 * j).edge(2, 3).index() for j in range(len(perm))]
        donor_edges = [
            tri.tetrahedron(off + 2 * j).edge(0, 3).index() for j in range(len(perm))
        ]
        assert all(edges[j] == donor_edges[perm[j]] for j in range(2, len(perm), 3))
        h, d = at(tri, (0, 2)), at(tri, (0, 3))
        for axis, x, y, rims, shift in (
            (tri.tetrahedron(width).edge(0, 2), h, d, edges, 0),
            (tri.tetrahedron(off + 3 * width).edge(0, 2), d, h, donor_edges, off),
        ):
            ghosts = [at(tri, (shift + 2 * j + 1, 3)) for j in range(len(perm))]
            check_numbered_register(tri, axis, x, y, rims, ghosts)
        for sf, mf, tf in marks:
            s, m, t = [at(tri, f) for f in (sf, mf, tf)]
            assert src.count(s) == tgt.count(t) == 1
            assert between(tri, s, m) and between(tri, m, t)
    return tri, perm


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("groups", type=int, nargs="?", default=4)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()
    table, permutation = verify(args.groups, args.seed)
    print(
        f"{len(permutation) // 3} material paths, {table.size()} tetrahedra, {permutation}"
    )
