"""Transfer each bank pair through a torus, keeping the common lookup edge and core petals."""

from argparse import ArgumentParser
from itertools import permutations
from random import Random

from verify_bulk_permutation_edge_registers import R, at, between, cyclic, reference_bulk, reference_read
from verify_matching_writes_along_two_face_bridges import cap, ed, triangle_flag


def graph_cap(tri, flags):
    return cap(tri, flags, require_sphere=False)


def pages(tri, pole, left, right):
    """Read actual polar directions and the true compact rim, including parallel triangles."""
    wanted = {pole, left, right}
    for face in tri.triangles():
        if {face.vertex(i).index() for i in range(3)} != wanted:
            continue
        flag = triangle_flag(face, (left, right, pole))
        cell, _, (a, b, q) = flag
        yield (ed(tri, cell, a, q).index(), ed(tri, cell, b, q).index(),
               ed(tri, cell, a, b).index(), flag)


def reading(tri, permutation):
    n = len(permutation)
    q, h, d, ref, source, target = reference_read(tri, n)
    host = [tri.tetrahedron(12 * i + 1).edge(2, 3).index() for i in range(n)]
    donor = [tri.tetrahedron(12 * (n + i) + 1).edge(2, 3).index() for i in range(n)]
    assert cyclic(source) == cyclic(host) and cyclic(target) == cyclic(donor)
    assert all(host[i] == donor[j] for i, j in enumerate(permutation))
    return q, h, d, ref, host


def transfer(tri, permutation, hub_flag, first_reference_cell, i):
    q, h, d, _, data = reading(tri, permutation)
    x = at(tri, hub_flag)
    port, = between(tri, q, x)
    banks = [(a, b, f) for a, b, rim, f in pages(tri, q, h, d) if rim == data[i]]
    (a, b, first), (a2, b2, second) = banks
    assert (a, b) == (a2, b2)
    arms = []
    original = tri.tetrahedron(first_reference_cell)
    for corner, endpoint, direction in ((0, h, a), (1, d, b)):
        compact = original.edge(corner, 3).index()
        arms.append(next(f for u, v, rim, f in pages(tri, q, x, endpoint)
                         if (u, v, rim) == (port.index(), direction, compact)))
    sectors = graph_cap(tri, [first, second, *arms])
    y = at(tri, (sectors[0][0], 3))
    assert tri.vertex(y).buildLink().eulerChar() == 0
    assert len(between(tri, q, y)) == 1 and len(between(tri, q, x)) == 2

    data_rim = tri.tetrahedron(12 * i + 1).edge(2, 3).index()
    meridian = [f for _, _, rim, f in pages(tri, y, h, d) if rim == data_rim]
    assert len(meridian) == 2
    pillow = graph_cap(tri, meridian)
    assert tri.vertex(y).buildLink().eulerChar() == 2
    joining, = between(tri, x, y)
    removed = sorted(emb.simplex().index() for emb in joining.embeddings())
    assert removed == sorted(cell for pair in sectors[2:] for cell in pair)
    assert joining.degree() == 4 and tri.hasCollapseEdge(joining)
    first_private = pillow[0][0] - len(removed)
    assert tri.collapseEdge(joining)
    assert tri.isConnected() and tri.isOrientable() and tri.isValid()
    return (first_private, 2), first_private


def check_archive(tri, hub, private_cells):
    for first in private_cells:
        tet = tri.tetrahedron(first)
        tip = tet.vertex(3)
        assert {e.simplex().index() for e in tip.embeddings()} == set(range(first, first + 4))
        assert all(tri.tetrahedron(j).vertex(2).index() == hub for j in range(first, first + 4))
        petal = {tri.tetrahedron(j).edge(2, 3).index() for j in range(first, first + 4)}
        assert len(petal) == 2
        assert petal == {e.index() for e in between(tri, hub, tip.index())}


def check_common_wheels(tri, initial, n):
    _, h, d, _, host, donor = reference_read(tri, n)
    cell = tri.tetrahedron(initial)
    for corner, other, order in ((0, d, host), (1, h, donor)):
        axis = cell.edge(corner, 3)
        base = cell.vertex(corner).index()
        word = []
        for emb in axis.embeddings():
            tet, flags = emb.simplex(), emb.vertices()
            if tet.vertex(flags[2]).index() != other:
                continue
            endpoint = next(v for v in (flags[0], flags[1]) if tet.vertex(v).index() == base)
            rim = tet.edge(endpoint, flags[2]).index()
            if rim in order:
                word.append(rim)
        assert cyclic(word) == cyclic([letter for letter in order for _ in range(2)])


def verify(permutation, close_recognition=False, order_seed=None):
    n = len(permutation)
    tri = reference_bulk(permutation)
    q, h, d, ref, _ = reading(tri, permutation)
    first_ref = next(f for _, _, rim, f in pages(tri, q, h, d) if rim == ref)
    initial = graph_cap(tri, [first_ref])
    hub_flag = initial[0][0], 3
    private_cells = []
    order = list(range(n))
    if order_seed is not None:
        Random(order_seed).shuffle(order)
    for job, i in enumerate(order, 1):
        hub_flag, first = transfer(tri, permutation, hub_flag, initial[0][0], i)
        private_cells.append(first)
        q, _, _, _, _ = reading(tri, permutation)
        hub = at(tri, hub_flag)
        assert len(between(tri, q, hub)) == 1
        assert tri.vertex(q).buildLink().eulerChar() == 2 - 2 * (n - job)
        assert tri.size() == 24 * n + 2 + 8 * job
    check_archive(tri, hub, private_cells)
    check_common_wheels(tri, initial[0][0], n)
    assert tri.isClosed() and not tri.isIdeal()
    assert tri.homology().rank() == n and tri.homology().countInvariantFactors() == 0
    if close_recognition:
        simple = R.Triangulation3(tri)
        simple.simplify()
        pieces = simple.summands()
        assert len(pieces) == n and all(part.isOrientable() and part.homology().rank() == 1
                                        and not part.isIrreducible() for part in pieces)
    return tri.size(), private_cells


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=6)
    parser.add_argument("--seed", type=int, default=23)
    parser.add_argument("--order-seed", type=int)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--recognise", action="store_true")
    args = parser.parse_args()
    if args.width < 3:
        parser.error("width must be at least three")
    order = list(range(args.width))
    Random(args.seed).shuffle(order)
    stock = permutations(range(args.width)) if args.all else [order]
    count = 0
    for permutation in stock:
        size, cells = verify(permutation, args.recognise, args.order_seed)
        count += 1
    print(f"{count} input(s), {size} tetrahedra, {len(cells)} distinct archived core petals")
