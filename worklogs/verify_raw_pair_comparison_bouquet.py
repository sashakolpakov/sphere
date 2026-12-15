"""Check the six-face boundary petals and their sector intervals in both stock registers."""

from argparse import ArgumentParser
from collections import defaultdict
from itertools import permutations
from random import Random

from verify_bulk_permutation_edge_registers import cyclic
from verify_four_transit_torus import stock_for_order


def petal(n, a, x, y):
    """Each entry specifies a tetrahedron, its facet, and two material corners then Q."""
    return (
        (a, 3, (1, 2, 0)),
        (9*n+x, 1, (2, 3, 0)),
        (9*n+y, 3, (1, 2, 0)),
        (8*n+y, 3, (0, 1, 2)),
        (3*n+a+1, 1, (0, 3, 2)),
        (3*n+a, 3, (0, 1, 2)),
    )


def edge_wheel(edge):
    """Return alternating incident facet and following tetrahedron in native rotation."""
    return [(em.simplex().triangle(em.vertices()[3]).index(), em.simplex().index())
            for em in edge.embeddings()]


def shorter_sector(wheel, ends):
    first, second = sorted(next(i for i, entry in enumerate(wheel) if entry[0] == tip)
                           for tip in ends)
    options = wheel[first:second], wheel[second:] + wheel[:first]
    short = min(options, key=len)
    assert 2 * len(short) < len(wheel)
    return {tet for _, tet in short}


def verify(order):
    tri, n = stock_for_order(order)
    assert n % 2 == 0 and tri.size() == 16*n
    q = tri.tetrahedron(0).vertex(0)
    assert tri.isValid() and tri.isOrientable() and q.linkEulerChar() == 4 - 2*n
    source = [tri.tetrahedron(n+i).edge(0, 3) for i in range(n)]
    target = [tri.tetrahedron(11*n+j).edge(2, 3) for j in range(n)]
    assert len(set(e.index() for e in source)) == n
    assert all(source[i] == target[j] for i, j in enumerate(order))

    for start in (n, 11*n):
        axis = tri.tetrahedron(start).edge(0, 2)
        numerical = {start+i: i for i in range(n)}
        assert all(tri.tetrahedron(cell).edge(0, 2) == axis for cell in numerical)
        slots = [numerical[cell] for _, cell in edge_wheel(axis) if cell in numerical]
        assert cyclic(slots) == cyclic(list(range(n)))

    qh = tri.tetrahedron(0).edge(0, 2)
    qd = tri.tetrahedron(0).edge(0, 3)
    qw = tri.tetrahedron(3*n).edge(0, 2)
    qv = tri.tetrahedron(9*n).edge(0, 2)
    rounded = {edge.index(): edge_wheel(edge) for edge in (qh, qd, qw)}
    seen_intervals = {axis: set() for axis in rounded}
    v_wheel = edge_wheel(qv)
    assert len(v_wheel) == 2*n
    used_faces, private, terminal = set(), set(), {}
    for a in range(0, n, 2):
        x, y = order[a:a+2]
        darts = defaultdict(list)
        for cell, facet, (i, j, c) in petal(n, a, x, y):
            tet = tri.tetrahedron(cell)
            assert tet.vertex(c) == q and len({facet, i, j, c}) == 4
            face = tet.triangle(facet).index()
            assert face not in used_faces
            used_faces.add(face)
            for k in (i, j):
                darts[tet.edge(k, c).index()].append(face)
        assert len(darts) == 6 and all(len(d) == 2 for d in darts.values())
        old_ear = 12*n + 4*((x-1) % n)
        expected = {qh.index(): {a, old_ear, old_ear+3},
                    qd.index(): {8*n+y, 4*n+4*a, 4*n+4*a+1},
                    qw.index(): {4*n+4*a+1}}
        for axis, cells in expected.items():
            interval = shorter_sector(rounded[axis], darts.pop(axis))
            assert interval == cells and interval.isdisjoint(seen_intervals[axis])
            seen_intervals[axis].update(interval)
        start, end = darts.pop(qv.index())
        for angle, incident in ((start, {9*n+x, 12*n+4*((x-1) % n)+3}),
                                (end, {9*n+y, 12*n+4*y+3})):
            assert {em.simplex().index() for em in tri.triangle(angle).embeddings()} == incident
        terminal[start], terminal[end] = x, y
        assert not private.intersection(darts)
        private.update(darts)
    assert len(terminal) == n and len(private) == n
    assert cyclic([terminal[f] for f, _ in v_wheel if f in terminal]) == cyclic(list(range(n)))
    return tri.size()


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--max-width", type=int, default=12)
    parser.add_argument("--samples", type=int, default=2)
    args = parser.parse_args()
    rng = Random(76091)
    orders = list(permutations(range(4)))
    for width in range(6, args.max_width + 1, 2):
        orders.append(tuple(range(width)))
        for _ in range(args.samples):
            order = list(range(width))
            rng.shuffle(order)
            orders.append(tuple(order))
    for order in orders:
        verify(order)
    print(f"{len(orders)} native register, petal and rotation checks passed")
