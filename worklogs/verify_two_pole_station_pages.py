"""Check slit balls and complete sphere welds on polygon-fan seed charts."""

from collections import defaultdict

from verify_capped_fan_address_weld import edge_contour, station_blocks
from verify_doubled_fan_pair_merger import R, from_cells

A, B, V = -3, -2, -1


def seed(degree):
    rim = [(i, (i + 1) % degree) for i in range(degree)]
    cells = [(pole, V, x, y) for pole in (A, B) for x, y in rim]
    cells += [(pole, 0, i, i + 1) for pole in (A, B) for i in range(1, degree - 1)]
    return from_cells(cells), cells


def face(rows, names):
    for i, row in enumerate(rows):
        if names.issubset(row):
            return i, next(f for f in range(4) if row[f] not in names)
    raise ValueError(names)


def true_vertices(tri, rows, offset, name):
    return {
        tri.tetrahedron(offset + i).vertex(row.index(name)).index()
        for i, row in enumerate(rows)
        if name in row
    }


def open_book(choices):
    tri = R.Triangulation3()
    bases = []
    parts = []
    size = 0
    for degree, *tips in choices:
        assert len(tips) in (2, 4) and len(set(tips)) == len(tips)
        assert all(2 <= p < degree - 1 for p in tips)
        part, rows = seed(degree)
        assert part.size() == 4 * degree - 4 and part.isSphere()
        i, f = face(rows, {V, 0, 1})
        tet = part.tetrahedron(i)
        adjacent = tet.adjacentTetrahedron(f).index()
        permutation = tet.adjacentGluing(f)
        tet.unjoin(f)
        bases.append((size + i, f, size + adjacent, permutation))
        parts.append((size, rows))
        tri.insertTriangulation(part)
        size += part.size()
    for j, (i, f, _, _) in enumerate(bases):
        _, _, other, perm = bases[(j + 1) % len(bases)]
        tri.tetrahedron(i).join(f, tri.tetrahedron(other), perm)
    assert tri.isSphere()
    for (offset, rows), (_, *tips) in zip(parts, choices, strict=True):
        first, second = (tips[:2], tips[-2:])
        for pole, p, r in zip((A, B), first, second, strict=True):
            for sides in ((V, 0), (V, p), (0, r)):
                i, f = face(rows, {pole, *sides})
                tri.tetrahedron(offset + i).unjoin(f)
    assert tri.isBall() and tri.countBoundaryComponents() == 1
    assert tri.countBoundaryTriangles() == 12 * len(parts)
    for (offset, rows), choices_at_seed in zip(parts, choices, strict=True):
        for pole in (A, B):
            expected_copies = 2 if len(choices_at_seed) == 3 else 1
            assert len(true_vertices(tri, rows, offset, pole)) == expected_copies
        for pole in (V, 0):
            assert len(true_vertices(tri, rows, offset, pole)) == 1
    return tri, parts


def boundary_charts(tri):
    bdry = tri.boundaryComponent(0)
    result = []
    for i in range(bdry.size()):
        occurrence = bdry.triangle(i).embedding(0)
        order = occurrence.vertices()
        result.append((occurrence.simplex().index(), tuple(order[a] for a in range(4))))
    return result


def slot_labels(parts, choices, charts):
    labels = {}
    for owner, ((offset, rows), (_, *tips)) in enumerate(
        zip(parts, choices, strict=True)
    ):
        names = {V: "V", 0: "base", A: (owner, "a"), B: (owner, "b")}
        names.update({p: (owner, j) for j, p in enumerate(tips)})
        for i, row in enumerate(rows):
            labels[offset + i] = [names.get(x) for x in row]
    return [[labels[i][v] for v in order[:3]] for i, order in charts]


def corner_ids(tet):
    return [tet.vertex(i).index() for i in range(4)]


def edge_number(tet, corners, x, y):
    return tet.edge(R.Edge3.edgeNumber[corners.index(x)][corners.index(y)]).index()


def decode_asymmetric(tri, roots):
    """Recover all seed lengths and four offsets per seed from two flags."""
    between = defaultdict(list)
    for edge in tri.edges():
        key = tuple(sorted(edge.vertex(j).index() for j in range(2)))
        between[key].append(edge.index())

    def edges(x, y):
        return between[tuple(sorted((x, y)))]

    answer = []
    for root in roots:
        tet_index, order = root
        corners = corner_ids(tri.tetrahedron(tet_index))
        v, start, h, _ = (corners[i] for i in order)
        group = []
        for base, a, x, b in station_blocks(edge_contour(tri, root)):
            assert base == h
            (rim,) = edges(start, x)
            offset = 2
            found = {}
            while x != h:
                incident = [len(edges(u, x)) for u in (a, b)]
                if max(incident) == 2:
                    side = incident.index(1)
                    pole = (b, a)[side]
                    kind = (side, len(edges(v, x)) == 2)
                    assert kind not in found
                    found[kind] = offset
                else:
                    assert incident == [1, 1]
                    pole = a
                # The intact triangle V,pole,x connects the old rim neighbours.
                candidates = []
                for emb in tri.edge(rim).embeddings():
                    tet = emb.simplex()
                    row = corner_ids(tet)
                    if {v, pole, x}.issubset(row):
                        prev = next(
                            i for i, name in enumerate(row) if name not in (v, pole, x)
                        )
                        if (
                            tet.edge(R.Edge3.edgeNumber[prev][row.index(x)]).index()
                            == rim
                        ):
                            candidates.append((tet, prev))
                assert len(candidates) == 1
                tet, prev = candidates[0]
                other = tet.adjacentTetrahedron(prev)
                row = corner_ids(other)
                y = row[tet.adjacentGluing(prev)[prev]]
                rim = edge_number(other, row, x, y)
                x = y
                offset += 1
                assert offset <= tri.size()
            group.append(
                (
                    offset,
                    found[0, False],
                    found[1, False],
                    found[0, True],
                    found[1, True],
                )
            )
        # The base faces join the a bank of one seed to the b bank of its successor.
        answer.append(group[:1] + group[:0:-1])
    return answer


def weld(first, second):
    tri, parts = open_book(first)
    other, next_parts = open_book(second)
    left = boundary_charts(tri)
    right = boundary_charts(other)
    a = slot_labels(parts, first, left)
    b = slot_labels(next_parts, second, right)
    maps = (
        tri.boundaryComponent(0)
        .build()
        .findAllIsomorphisms(other.boundaryComponent(0).build())
    )
    iso = next(
        iso
        for iso in maps
        if all(
            a[i][v] == b[iso.simpImage(i)][iso.facetPerm(i)[v]]
            for i in range(len(left))
            for v in range(3)
        )
    )
    shift = tri.size()
    tri.insertTriangulation(other)
    for i, (tet, source) in enumerate(left):
        to, target = right[iso.simpImage(i)]
        perm = [0] * 4
        for j in range(3):
            perm[source[j]] = target[iso.facetPerm(i)[j]]
        perm[source[3]] = target[3]
        tri.tetrahedron(tet).join(source[3], tri.tetrahedron(shift + to), R.Perm4(*perm))
    assert tri.isSphere() and tri.size() == shift + other.size()
    for k, ((lo, lr), (ro, rr)) in enumerate(zip(parts, next_parts, strict=True)):
        for p, q in zip(first[k][1:], second[k][1:], strict=True):
            l = true_vertices(tri, lr, lo, p)
            r = true_vertices(tri, rr, shift + ro, q)
            assert len(l) == 1 and l == r
        for pole in (A, B):
            expected_copies = 2 if len(first[k]) == 3 else 1
            assert len(true_vertices(tri, lr, lo, pole)) == expected_copies
    if len(first[0]) == 5:
        roots = []
        for start, group in ((0, parts), (shift, next_parts)):
            offset, rows = group[0]
            i = next(i for i, row in enumerate(rows) if set(row) == {A, V, 0, 1})
            roots.append(
                (
                    start + offset + i,
                    tuple(rows[i].index(name) for name in (V, 1, 0, A)),
                )
            )
        relabel = tri.randomiseLabelling(False)
        roots = [
            (relabel.simpImage(i), tuple(relabel.facetPerm(i)[c] for c in order))
            for i, order in roots
        ]
        assert decode_asymmetric(tri, roots) == [first, second]
    return tri.size()


if __name__ == "__main__":
    first = [(9, 2, 3), (8, 4, 5), (11, 7, 8), (7, 3, 2)]
    second = [(8, 4, 3), (10, 3, 4), (7, 2, 3), (12, 8, 7)]
    for k in (1, 2, 3, 4):
        n = weld(first[:k], second[:k])
        print(
            f"{2 * k} station disks on each side, {n} tetrahedra; all selected pairs recovered."
        )

    left = [(12, 2, 4, 7, 8), (10, 7, 3, 4, 2), (11, 6, 2, 8, 5)]
    right = [(11, 5, 7, 4, 8), (12, 3, 8, 7, 4), (9, 6, 4, 3, 5)]
    for k in (1, 2, 3):
        n = weld(left[:k], right[:k])
        print(
            f"{4 * k} independent asymmetric address pairs recovered at {n} tetrahedra."
        )
