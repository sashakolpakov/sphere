"""Fill all guarded data longitudes and compare the resulting unmarked spheres."""

from argparse import ArgumentParser
from itertools import combinations, permutations

from verify_bulk_permutation_edge_registers import compress
from verify_private_polar_loop_matchings import (
    angular_faces, disk_faces, edge_at, edges, rim_marks, seed_with_sources, stamp, vertex,
)
from verify_private_polar_meridian_spheres import cap_pair


def interlaced_pairs(word):
    ends = {}
    for k, symbol in enumerate(word):
        ends.setdefault(symbol, []).append(k)
    assert all(len(pair) == 2 for pair in ends.values())
    pairs = set()
    for i, j in combinations(ends, 2):
        a, b = ends[i]
        c, d = ends[j]
        if (a < c < b) != (a < d < b):
            pairs.add(frozenset((i, j)))
    return pairs


def print_edge(tri, loop, source, receipt):
    tips = (vertex(tri, source), vertex(tri, receipt))
    (a,), (b,) = [angular_faces(edge_at(tri, loop), v) for v in tips]
    first = tri.size()
    assert tri.zeroTwoMove(*a, *b)
    tet = tri.tetrahedron(first)
    p, q = [i for i in range(4) if tet.vertex(i).index() not in tips]
    return first, p, q


def meridian_panels(tri, loop, tips):
    axis = edge_at(tri, loop)
    panels = []
    for ref in tips:
        name = vertex(tri, ref)
        (panel,) = [
            face for face in tri.triangles()
            if any(face.edge(i) == axis for i in range(3))
            and any(face.vertex(i).index() == name for i in range(3))
        ]
        assert len({panel.edge(i).index() for i in range(3)}) == 2
        panels.append(panel.index())
    return panels


def verify(order):
    n = len(order)
    assert n and sorted(order) == list(range(n))
    data_sites = [6 * i + 2 for i in range(n)]
    guards = [6 * i for i in range(n)]
    target_start = 6 * n
    tri, u, loops, sites = seed_with_sources(7 * n + 2, data_sites + guards)
    rim = rim_marks(tri, sites)
    first_loop = edge_at(tri, loops[guards[0]]).embedding(0)
    v = (first_loop.simplex().index(), first_loop.vertices()[0])
    receipts = []
    guard_receipts = []
    for i in range(n):
        faces = disk_faces(tri, loops[data_sites[i]], u, sites[target_start + order[i]])
        receipts.append(stamp(tri, faces))
        faces = disk_faces(tri, loops[guards[i]], u, sites[6 * i + 4])
        guard_receipts.append(stamp(tri, faces))

    a, b = edges(tri, (vertex(tri, v), vertex(tri, u)))
    names = {vertex(tri, ref): k for k, ref in enumerate(receipts + guard_receipts)}
    expected = {frozenset((i, n + i)) for i in range(n)}
    expected.update(frozenset((n + i, n + j)) for i, j in combinations(range(n), 2)
                    if order[i] < order[j])
    for axis in (a, b):
        word = []
        for emb in axis.embeddings():
            tip = emb.simplex().vertex(emb.vertices()[2]).index()
            if tip in names:
                word.append(names[tip])
        assert len(word) == 4 * n and interlaced_pairs(word) == expected

    # References to old tetrahedron facets persist through every cut and cap.
    longitudes = []
    for ref in receipts:
        flags = []
        for face, _ in angular_faces(a, vertex(tri, ref)):
            flag = face.embedding(0)
            flags.append((flag.simplex().index(), flag.vertices()[3]))
        assert len(flags) == 2
        longitudes.append(flags)

    cut_loops = []
    for i in range(n):
        print_edge(tri, loops[data_sites[i]], sites[data_sites[i]], receipts[i])
        cut_loops.append(print_edge(tri, loops[guards[i]], sites[guards[i]], guard_receipts[i]))
    for i, loop in enumerate(cut_loops):
        cap_pair(tri, meridian_panels(tri, loop, (sites[guards[i]], guard_receipts[i])))
    for ref, flags in zip(receipts, longitudes, strict=True):
        faces = [tri.tetrahedron(t).triangle(f).index() for t, f in flags]
        compress(tri, vertex(tri, v), vertex(tri, u), vertex(tri, ref), *faces)

    for i, ref in enumerate(receipts):
        k = target_start + order[i]
        x = vertex(tri, ref)
        left, right = vertex(tri, rim[k - 1][1]), vertex(tri, rim[k][0])
        assert left != right
        assert all(edges(tri, (x, y)) for y in (left, right, vertex(tri, sites[data_sites[i]])))
    assert tri.size() == 40 * n + 4 and tri.isValid() and tri.isSphere()
    return tri


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("order", nargs="*", type=int, help="zero-based permutation")
    parser.add_argument("--census", type=int, help="compare isomorphism signatures at this width")
    args = parser.parse_args()
    if args.census is None:
        p = args.order or [2, 0, 3, 1]
        result = verify(p)
        print(f"{p}: sphere, {result.size()} tetrahedra, all data contacts retained")
    else:
        signatures = {verify(p).isoSig() for p in permutations(range(args.census))}
        print(f"Width {args.census}: {len(signatures)} different unmarked spheres")
