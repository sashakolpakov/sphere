"""Construct private-loop matching records and certify the one-job local model."""

import argparse
from itertools import permutations

import regina as R

from verify_marked_ball_packet_transport import compress_link
from verify_two_active_rails_with_named_stations import angular_faces, edges, vertex


def edge_at(tri, ref):
    tet, a, b = ref
    return tri.tetrahedron(tet).edge(a, b)


def seed_with_sources(count, starts):
    """Insert a private loop at each selected edge of a spatial circle."""
    starts = tuple(starts)
    selected = set(starts)
    assert count >= 3 and len(selected) == len(starts)
    assert all(0 <= i < count and (i + 1) % count not in selected for i in starts)
    tri = R.Triangulation3()
    tri.newTetrahedra(2 * count)
    for side in range(2):
        for i in range(count):
            tet = tri.tetrahedron(side * count + i)
            tet.setDescription(f"rim {i}")
            tet.join(2, tri.tetrahedron(side * count + (i + 1) % count), R.Perm4(2, 3))
            if side == 0:
                for face in (0, 1):
                    tet.join(face, tri.tetrahedron(count + i), R.Perm4())
    for i in starts:
        donor = next(tet for tet in tri.tetrahedra() if tet.description() == f"rim {i}")
        assert tri.pachner(donor.triangle(1))
    sites = {}
    for tet in tri.tetrahedra():
        if tet.description().startswith("rim "):
            index = int(tet.description().split()[1])
            sites[index] = (tet.index(), 2)
            sites[(index + 1) % count] = (tet.index(), 3)
            active = (tet.index(), 0)
    names = {vertex(tri, ref): i for i, ref in sites.items()}
    loops = {}
    for edge in tri.edges():
        if edge.vertex(0) != edge.vertex(1):
            continue
        tips = [occ.simplex().vertex(occ.vertices()[2]).index() for occ in edge.embeddings()]
        written = {names[tip] for tip in tips if tip in names}
        (start,) = written & selected
        assert written == {start, (start + 1) % count}
        emb = edge.embedding(0)
        loops[start] = (emb.simplex().index(), emb.vertices()[0], emb.vertices()[1])
    assert loops.keys() == selected and tri.isSphere()
    return tri, active, loops, sites


def seed(width):
    tri, active, loops, sites = seed_with_sources(3 * width + 2, range(0, 2 * width, 2))
    return tri, active, {i // 2: ref for i, ref in loops.items()}, sites


def rim_marks(tri, sites):
    marks = []
    for i in range(len(sites)):
        left = vertex(tri, sites[i])
        right = vertex(tri, sites[(i + 1) % len(sites)])
        (edge,) = edges(tri, (left, right))
        emb = edge.embedding(0)
        refs = [(emb.simplex().index(), emb.vertices()[k]) for k in (0, 1)]
        if vertex(tri, refs[0]) != left:
            refs.reverse()
        marks.append(tuple(refs))
    return marks


def disk_faces(tri, loop, active, target):
    u, c = vertex(tri, active), vertex(tri, target)
    axis = edge_at(tri, loop)
    (closing,) = [emb for emb in axis.embeddings() if emb.simplex().vertex(emb.vertices()[2]).index() == u]
    tet, p = closing.simplex(), closing.vertices()
    sides = [tet.edge(p[k], p[2]) for k in (0, 1)]
    assert sides[0] != sides[1]
    flags = []
    for side in sides:
        (occ,) = [emb for emb in side.embeddings() if emb.simplex().vertex(emb.vertices()[2]).index() == c]
        cell, q = occ.simplex(), occ.vertices()
        a, b = q[0], q[1]
        if cell.vertex(a).index() == u:
            a, b = b, a
        flags.append((cell.index(), q[3], (a, q[2], b)))
    (i, _, (v, c0, u0)), (j, _, (w, c1, u1)) = flags
    assert tri.tetrahedron(i).edge(v, c0) == tri.tetrahedron(j).edge(w, c1)
    assert tri.tetrahedron(i).edge(u0, c0) == tri.tetrahedron(j).edge(u1, c1)
    return [*flags, (tet.index(), p[3], (p[0], p[1], p[2]))]


def stamp(tri, faces):
    """Slit and cone the doubled disk, then cross the two closure faces."""
    banks = []
    for index, face, corners in faces:
        tet = tri.tetrahedron(index)
        gluing = tet.adjacentGluing(face)
        other = tet.adjacentTetrahedron(face).index()
        banks.extend([(index, face, corners), (other, gluing[face], tuple(gluing[i] for i in corners))])
    for index, face, _ in faces:
        tri.tetrahedron(index).unjoin(face)

    base = tri.size()
    pairs = {}
    for offset, (index, _, corners) in enumerate(banks):
        tet = tri.tetrahedron(index)
        for opposite in range(3):
            a, b = [j for j in range(3) if j != opposite]
            local = R.Edge3.edgeNumber[corners[a]][corners[b]]
            if tet.edgeMapping(local)[0] != corners[a]:
                a, b = b, a
            pairs.setdefault(tet.edge(local).index(), []).append((base + offset, opposite, a, b))
    tri.newTetrahedra(len(banks))
    for offset, (index, face, corners) in enumerate(banks):
        tri.tetrahedron(base + offset).join(3, tri.tetrahedron(index), R.Perm4(*corners, face))
    for left, right in pairs.values():
        i, f, a, b = left
        j, h, c, d = right
        mapping = {3: 3, f: h, a: c, b: d}
        tri.tetrahedron(i).join(f, tri.tetrahedron(j), R.Perm4(*(mapping[k] for k in range(4))))

    close = [tri.tetrahedron(base + j) for j in (4, 5)]
    outside = [(tet.adjacentTetrahedron(3), tet.adjacentGluing(3)) for tet in close]
    for tet in close:
        tet.unjoin(3)
    for tet, (other, gluing) in zip(close, reversed(outside), strict=True):
        tet.join(3, other, gluing * R.Perm4(0, 1))
    return base, 3


def check_register(tri, marks, sources, targets, receipts, order):
    seen = set()
    receipt_vertices = {vertex(tri, ref) for ref in receipts}
    assert len(receipt_vertices) == len(receipts)
    for i, (left, right) in enumerate(marks):
        assert vertex(tri, left) != vertex(tri, right)
        ends = {vertex(tri, marks[i - 1][1]), vertex(tri, left)}
        assert not (seen | receipt_vertices).intersection(ends)
        seen.update(ends)
        if i in targets:
            assert len(ends) == 2
            receipt = vertex(tri, receipts[order.index(targets.index(i))])
            assert all(edges(tri, (receipt, end)) for end in ends)
        else:
            assert len(ends) == 1
    for i, ref in enumerate(receipts):
        assert edges(tri, (vertex(tri, ref), vertex(tri, marks[sources[i]][0])))


def filled_one(tri, pole, active, receipt, marks, sources, targets):
    root = tri.tetrahedron(pole[0]).vertex(pole[1])
    link, inclusion = root.buildLink(), root.buildLinkInclusion()
    names = {}
    for face in link.triangles():
        tet = tri.tetrahedron(inclusion.tetImage(face.index()))
        p = inclusion.facePerm(face.index())
        for k in range(3):
            names[face.vertex(k).index()] = tet.vertex(p[k]).index()
    wanted = {vertex(tri, active), vertex(tri, receipt)}
    arc = {}
    for edge in link.edges():
        pair = tuple(sorted(edge.vertex(k).index() for k in (0, 1)))
        if {names[v] for v in pair} == wanted:
            arc.setdefault(pair, []).append(edge.index())
    for pair, side in arc.items():
        if len(side) != 2:
            continue
        filled = compress_link(tri, link, inclusion, pair, side)
        if filled.isValid() and filled.isClosed() and filled.isSphere():
            check_register(filled, marks, sources, targets, [receipt], (0,))
            assert filled.size() == 25
            return filled.size()
    raise AssertionError("No sphere filling retaining the material record")


def verify(order):
    width = len(order)
    assert width >= 1 and sorted(order) == list(range(width))
    tri, active, loops, sites = seed(width)
    sources = list(range(0, 2 * width, 2))
    targets = list(range(2 * width, 3 * width))
    marks = rim_marks(tri, sites)
    receipts = []
    for i, target in enumerate(order):
        faces = disk_faces(tri, loops[i], active, sites[targets[target]])
        receipts.append(stamp(tri, faces))
        assert tri.isValid() and tri.isOrientable() and tri.countBoundaryComponents() == 1
        assert tri.boundaryComponent(0).eulerChar() == -2 * i
    assert tri.size() == 13 * width + 4
    if width == 1:
        assert tri.isSolidTorus()
    for i, receipt in enumerate(receipts):
        axis = edge_at(tri, loops[i])
        ends = [vertex(tri, sites[sources[i]]), vertex(tri, receipt)]
        (a,), (b,) = [angular_faces(axis, name) for name in ends]
        assert tri.zeroTwoMove(*a, *b)
    assert tri.size() == 15 * width + 4 and tri.isValid() and tri.isOrientable()
    assert tri.countBoundaryComponents() == 1 and tri.boundaryComponent(0).eulerChar() == 2 - 2 * width
    assert tri.homology().isFree(width)
    check_register(tri, marks, sources, targets, receipts, order)
    sphere = filled_one(tri, loops[0], active, receipts[0], marks, sources, targets) if width == 1 else None
    return tri.size(), sphere


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order", nargs="*", type=int)
    args = parser.parse_args()
    orders = [tuple(args.order)] if args.order else [(0,), *permutations(range(3)), (1, 3, 0, 2)]
    for order in orders:
        count, sphere = verify(order)
        print(f"{order}: {count} tetrahedra, genus {len(order)}" + (f", sphere filling {sphere}" if sphere else ""))
