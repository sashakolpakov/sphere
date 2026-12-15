"""Check an outer-ghost torus, its signed cuffs, and its two-edge slopes."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_bulk_meridian_transfer import pages
from verify_coidentifying_cohort_tips import between, panel, weld_transversely
from verify_matching_writes_along_two_face_bridges import cap
from verify_renewable_midpoint_spares import subdivide_ear
from verify_single_rail_path_writes import polygon_stock


def stock():
    n = 18
    rng = Random(5)
    twins = list(range(n // 3))
    singles = twins.copy()
    rng.shuffle(twins)
    rng.shuffle(singles)
    order = [x for a, b in zip(twins, singles) for x in (3*a, 3*a+1, 3*b+2)]
    tri, donor = polygon_stock(n), polygon_stock(n)
    for side in (tri, donor):
        for j in range(n):
            tet = side.tetrahedron(j)
            subdivide_ear(side, tet.edge(1, 3).index(), tet.vertex(3).index(),
                          tet.vertex(1).index(), 4)
    host = [panel(tri, (0, 0), (0, 2), (i, 3)) for i in range(n)]
    target = [panel(donor, (0, 2), (j, 3), (0, 0)) for j in order]
    weld_transversely(tri, donor, host, target)
    return tri, n


def material_edge(tri, flag):
    cell, _, (a, b, _) = flag
    return tri.tetrahedron(cell).edge(a, b).index()


def verify():
    tri, n = stock()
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


if __name__ == "__main__":
    verify()
