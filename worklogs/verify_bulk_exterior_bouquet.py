"""Contract one reference edge in the bulk weld and unite its two polar directions."""

from argparse import ArgumentParser
from collections import defaultdict
from itertools import combinations

import regina as R
from verify_bulk_permutation_edge_registers import (
    at,
    between,
    bulk,
    cyclic,
    read,
    register,
)
from verify_folding_an_embedded_bigon import fold_bigon


def subdivide_reference_star(tri, edge):
    """Cone each affected tetrahedron and star its two faces on the reference edge."""
    affected = {em.simplex().index() for em in edge.embeddings()}
    faces = {em.simplex().triangle(em.vertices()[3]).index() for em in edge.embeddings()}
    assert len(affected) == len(faces) == edge.degree() == 8
    result = R.Triangulation3()
    external, internal, old_edges = {}, defaultdict(list), defaultdict(list)
    for tet in tri.tetrahedra():
        i = tet.index()
        words = []
        if i in affected:
            for f in range(4):
                remaining = tuple(k for k in range(4) if k != f)
                if tet.triangle(f).index() in faces:
                    words.extend((*pair, 5 + f, 4) for pair in combinations(remaining, 2))
                else:
                    words.append((*remaining, 4))
        else:
            words.append((0, 1, 2, 3))
        for word in words:
            cell = result.newTetrahedron()
            cell.setDescription(str(cell.index()))
            for a, b in combinations(range(4), 2):
                if word[a] < 4 and word[b] < 4:
                    old_edges[tet.edge(word[a], word[b]).index()].append((cell.index(), a, b))
            for side in range(4):
                symbols = frozenset(word[j] for j in range(4) if j != side)
                port = (cell.index(), side, word)
                if 4 in symbols:
                    internal[i, symbols].append(port)
                else:
                    old_face = next((s - 5 for s in symbols if s >= 5), None)
                    if old_face is None:
                        old_face, = set(range(4)) - symbols
                    external[i, old_face, symbols] = port

    def join(first, second, transport):
        i, f, source = first
        j, h, target = second
        tet = result.tetrahedron(i)
        if tet.adjacentTetrahedron(f) is None:
            gluing = R.Perm4(*(h if k == f else target.index(transport(source[k])) for k in range(4)))
            tet.join(f, result.tetrahedron(j), gluing)

    for left, right in internal.values():
        join(left, right, lambda s: s)
    for (i, f, symbols), port in external.items():
        tet = tri.tetrahedron(i)
        perm = tet.adjacentGluing(f)

        def through(s, g=perm):
            return g[s] if s < 4 else 5 + g[s - 5]

        other = tet.adjacentTetrahedron(f).index()
        peer = external[other, perm[f], frozenset(through(s) for s in symbols)]
        join(port, peer, through)
    assert result.isValid() and result.size() == tri.size() + 56
    return result, old_edges


def contract_reference(tri, index):
    result, old_edges = subdivide_reference_star(tri, tri.edge(index))
    i, a, b = old_edges[index][0]
    axis = result.tetrahedron(i).edge(a, b)
    removed = {em.simplex().index() for em in axis.embeddings()}
    assert len(removed) == axis.degree() == 16
    assert result.collapseEdge(axis)
    cells = {int(t.description()): t.index() for t in result.tetrahedra()}
    kept = {}
    for label, flags in old_edges.items():
        for tet, a, b in flags:
            if tet not in removed:
                kept[label] = (cells[tet], a, b)
                break
    assert set(kept) == set(old_edges) - {index}
    assert result.isValid() and result.size() == tri.size() + 40
    return result, kept


def edge_at(tri, flag):
    i, a, b = flag
    return tri.tetrahedron(i).edge(a, b)


def numerical_order(tri, flag, hub):
    axis = edge_at(tri, flag)
    order = []
    for em in axis.embeddings():
        tet, p = em.simplex(), em.vertices()
        end, = [p[k] for k in (0, 1) if tet.vertex(p[k]).index() == hub]
        edge = tet.edge(end, p[2])
        if edge.isLoop():
            order.append(edge.index())
    return order


def build(order):
    n = len(order)
    tri = bulk(order)
    labels = read(tri, order)
    h, r, d, u = (at(tri, f) for f in ((0, 2), (n, 2), (0, 3), (7*n, 0)))
    axes = [between(tri, h, r)[0].index(), between(tri, d, u)[0].index()]
    original = [register(tri, h, r, d), register(tri, d, u, h)]
    result, flags = contract_reference(tri, labels[0])
    loop_flags = [flags[j] for j in labels[1:]]
    i, j, _ = loop_flags[0]
    hub = result.tetrahedron(i).vertex(j).index()
    pole, = [v.index() for v in result.vertices() if v.isIdeal()]
    polar_ref = next((t.index(), k) for t in result.tetrahedra() for k in range(4)
                     if t.vertex(k).index() == pole)
    directions = {e.index() for e in between(result, pole, hub)}
    assert len(directions) == 2
    candidates = defaultdict(list)
    for face in result.triangles():
        mats = {face.vertex(k).index() for k in range(3)}
        if len(mats) != 3 or pole not in mats or hub not in mats:
            continue
        sides = {face.edge(k).index() for k in range(3)}
        polar, = sides & directions
        candidates[frozenset(sides - {polar})].append((face.index(), polar))
    seam = next(options for options in candidates.values()
                if len(options) == 2 and options[0][1] != options[1][1])
    fold_bigon(result, [f for f, _ in seam], pole, hub)

    pole = at(result, polar_ref)
    hub = result.tetrahedron(i).vertex(j).index()
    direction, = between(result, pole, hub)
    assert result.size() == 8*n + 48 and result.isValid() and result.isOrientable()
    assert result.vertex(pole).buildLink().eulerChar() == 4 - 2*n
    assert result.homology().isFree(n - 1)
    material = {k: edge_at(result, flags[k]).index() for k in labels[1:]}
    assert all(result.edge(j).isLoop() for j in material.values())
    assert len(set(material.values())) == n - 1
    for axis, expected in zip(axes, original, strict=True):
        observed = numerical_order(result, flags[axis], hub)
        assert cyclic(observed) == cyclic([material[k] for k in expected if k != labels[0]])

    petals = defaultdict(list)
    for face in result.triangles():
        corners = [face.vertex(k).index() for k in range(3)]
        if sorted(corners) != sorted([pole, hub, hub]):
            continue
        edge = face.edge(corners.index(pole))
        if edge.index() in material.values():
            assert all(face.edge(k) == direction for k in range(3) if corners[k] == hub)
            petals[edge.index()].append(face.index())
    assert all(len(petals[j]) == 2 for j in material.values())
    orbit = [em.simplex().triangle(em.vertices()[3]).index() for em in direction.embeddings()]
    for a, b in petals.values():
        darts = [x for x in orbit if x in (a, b)]
        assert len(darts) == 4 and darts[0] == darts[2] != darts[1] == darts[3]
    return result, polar_ref, (i, j), loop_flags, [flags[k] for k in axes], petals


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("order", type=int, nargs="*")
    args = parser.parse_args()
    for perm in ([args.order] if args.order else [(0, 1, 2), (2, 0, 1), (3, 1, 4, 0, 2)]):
        table, *_ = build(perm)
        print(f"{tuple(perm)}: {table.size()} tetrahedra, {len(perm)-1} externally read loops")
