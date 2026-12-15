"""Check an outer-ghost torus, its signed cuffs, and its two-edge slopes."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_bulk_meridian_transfer import pages
from verify_coidentifying_cohort_tips import between, panel, weld_transversely
from verify_folding_an_embedded_bigon import fold_bigon
from verify_matching_writes_along_two_face_bridges import cap, triangle_flag
from verify_renewable_midpoint_spares import subdivide_ear
from verify_single_rail_path_writes import polygon_stock


def stock(*, auxiliary=False):
    n = 18
    rng = Random(5)
    twins = list(range(n // 3))
    singles = twins.copy()
    rng.shuffle(twins)
    rng.shuffle(singles)
    order = [x for a, b in zip(twins, singles) for x in (3*a, 3*a+1, 3*b+2)]
    return stock_for_order(order, auxiliary=auxiliary)


def stock_for_order(order, *, auxiliary=False):
    """Build the two transverse, midpoint-subdivided stocks in the given page order."""
    n = len(order)
    assert n >= 3 and sorted(order) == list(range(n))
    tri, donor = polygon_stock(n), polygon_stock(n)
    for side in (tri, donor):
        for j in range(n):
            tet = side.tetrahedron(j)
            subdivide_ear(side, tet.edge(1, 3).index(), tet.vertex(3).index(),
                          tet.vertex(1).index(), 4)
    if auxiliary:
        ghost, neighbour = (4, 1), (5, 3)
        g = donor.tetrahedron(ghost[0]).vertex(ghost[1]).index()
        h = donor.tetrahedron(neighbour[0]).vertex(neighbour[1]).index()
        edge, = between(donor, g, h)
        cell, corner, _ = subdivide_ear(donor, edge.index(), g, h, 4)
    host = [panel(tri, (0, 0), (0, 2), (i, 3)) for i in range(n)]
    target = [panel(donor, (0, 2), (j, 3), (0, 0)) for j in order]
    if auxiliary:
        host.append(panel(tri, (0, 0), (0, 2), (n-1, 1)))
        target.append(panel(donor, (0, 2), (cell, corner), (0, 0)))
    weld_transversely(tri, donor, host, target)
    return tri, n


def material_edge(tri, flag):
    cell, _, (a, b, _) = flag
    return tri.tetrahedron(cell).edge(a, b).index()


def numerical_order(tri, cell):
    axis = tri.tetrahedron(cell).edge(0, 2)
    order = tuple(emb.simplex().index() for emb in axis.embeddings())
    return min(seq[i:] + seq[:i] for seq in (order, order[::-1]) for i in range(len(seq)))


def fill_and_restore(tri, n, q, h, d, p, wheel_orders):
    cap(tri, [triangle_flag(tri.triangle(i), (q, d, p)) for i in (584, 590)],
        require_sphere=False)
    assert not tri.vertex(p).isIdeal()

    # The first two-face disk meets the four-face disk again at H. Retip its
    # two faces through Z by separating their cycle in the spherical H link.
    faces = (216, 318, 372, 515, 520, 522)
    saved = {}
    for i in faces:
        emb = tri.triangle(i).embedding(0)
        saved[i] = emb.simplex().index(), emb.face()
    first = (216, 520)
    flags = [triangle_flag(tri.triangle(i), (q, d, h)) for i in first]
    banks = cap(tri, flags, require_sphere=False)
    for i, (cell, _) in zip(first, banks, strict=True):
        saved[i] = cell, 2

    disk = [tri.tetrahedron(cell).triangle(facet).index() for cell, facet in saved.values()]
    assert disk == [610, 318, 373, 516, 615, 523]
    q, d = [tri.tetrahedron(0).vertex(j).index() for j in (0, 3)]
    # The fold verifies true vertex injectivity, both sides of every
    # interior edge, the disk topology, and equality of the two rim edges.
    fold_bigon(tri, disk, q, d)
    assert tri.size() == 324 and tri.isConnected() and tri.isValid() and tri.isOrientable()
    assert [v.linkEulerChar() for v in tri.vertices() if v.isIdeal()] == [-28]
    assert tri.homology().isFree(15)
    assert [numerical_order(tri, i) for i in (n, 11*n)] == wheel_orders

    h = tri.tetrahedron(0).vertex(2).index()
    remaining = {tri.tetrahedron(n+i).edge(0, 3).index(): i for i in range(3, n)}
    assert len(remaining) == n-3
    supports = {}
    for hh, dd, rim, _ in pages(tri, q, h, d):
        if rim in remaining:
            supports.setdefault((hh, dd), Counter())[remaining[rim]] += 1
    assert supports == {(13, 8): Counter({i: 2 for i in range(3, n)})}
    print("after six-face fold", tri.size(), "tetrahedra, 15 two-bank labels on (13,8)")


def verify():
    tri, n = stock()
    wheel_orders = [numerical_order(tri, i) for i in (n, 11*n)]
    # Original stock numbering, before any cap cells are appended.
    flags = [(0, 1, (2, 3, 0)), (1, 1, (2, 3, 0)),
             (1, 3, (1, 2, 0)), (77, 0, (3, 1, 2)),
             (165, 2, (1, 3, 0)), (147, 3, (1, 0, 2))]
    h, d, q = [tri.tetrahedron(i).vertex(j).index() for i, j in
               ((0, 2), (0, 3), (0, 0))]
    rims = {tri.tetrahedron(n+i).edge(0, 3).index(): i for i in range(n)}
    material = [material_edge(tri, flag) for flag in flags]
    labels = [rims[e] for e in material[:2]]
    for start in (2, 4):
        pair = set(material[start:start+2])
        triangles = [{face.edge(i).index() for i in range(3)}
                     for face in tri.triangles()]
        values = {rims[x] for t in triangles if pair <= t for x in t if x in rims}
        assert len(values) == 1, values
        labels.append(values.pop())
    assert labels == [0, 1, 2, 0]
    pairs = cap(tri, flags, require_sphere=False)
    p = tri.tetrahedron(pairs[0][0]).vertex(3).index()
    assert tri.isValid() and tri.isOrientable() and tri.isConnected()
    assert sorted(v.linkEulerChar() for v in tri.vertices() if v.isIdeal()) == [-28, 0]
    assert tri.vertex(p).linkEulerChar() == 0
    assert tri.homology().rank() == 16
    # Count a subdivided ghost path just once, on its h end.
    cell_label = {k: label for pair, label in zip(pairs, (0, 1, 2, None, 0, None))
                  for k in pair}
    vectors = []
    torus_slopes = []
    for qp in between(tri, q, p):
        cuffs = []
        corners = []
        for emb in qp.embeddings():
            tet, vs = emb.simplex(), emb.vertices()
            x = tet.vertex(vs[2]).index()
            y = tet.vertex(vs[3]).index()
            if x == d:
                # A d-corner, followed by the next oriented ribbon edge.
                qcorner = next(i for i in (vs[0], vs[1]) if tet.vertex(i).index() == q)
                pcorner = next(i for i in (vs[0], vs[1]) if tet.vertex(i).index() == p)
                corners.append((len(cuffs), tet.edge(qcorner, vs[2]).index(),
                                tet.triangle(vs[3]).index(),
                                tet.edge(pcorner, vs[2]).index()))
            label = cell_label[tet.index()]
            if label is not None:
                assert h in (x, y)
                cuffs.append((label, 1 if x == h else -1))
        v = Counter()
        for lab, sign in cuffs:
            v[lab] += sign
        vec = tuple(v[i] for i in range(3))
        vectors.append(vec)
        for (i, ea, fa, da), (j, eb, fb, db) in combinations(corners, 2):
            assert da == db and fa != fb and ea != eb
            w = Counter()
            for lab, sign in cuffs[i:j]:
                w[lab] += sign
            # Using coordinates 1,2 deletes the coefficient of label 0.
            det = vec[1]*w[2] - vec[2]*w[1]
            torus_slopes.append((ea, eb, fa, fb, det))
    assert sorted(vectors) == [(0, -1, 1), (0, 1, -1)]
    assert sorted(abs(row[-1]) for row in torus_slopes) == [0, 1, 1]
    active = {tri.tetrahedron(n+i).edge(0, 3).index(): i for i in range(3, n)
              if i % 3 != 2}
    supports = {}
    for hh, dd, rim, _ in pages(tri, q, h, d):
        if rim in active:
            supports.setdefault((hh, dd), Counter())[active[rim]] += 1
    assert supports == {
        (13, 18): Counter({i: 2 for i in (3, 4, 9, 10)}),
        (13, 8): Counter({i: 2 for i in (6, 7, 12, 13, 15, 16)}),
    }
    assert {frozenset((a, b)) for a, b, _, _, det in torus_slopes if abs(det) == 1} == {
        frozenset((2, 306)), frozenset((2, 18))
    }
    print("path labels", labels, "cuff vectors", vectors)
    print("QD edges, PQD triangles, signed slope", torus_slopes)
    print("virgin twins (by QH,QD)", {key: sorted(c.items()) for key, c in supports.items()})
    fill_and_restore(tri, n, q, h, d, p, wheel_orders)


if __name__ == "__main__":
    verify()
