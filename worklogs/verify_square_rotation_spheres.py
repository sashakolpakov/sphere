"""Check the eight-tetrahedron transfer and decode its rotations from one coloured flag."""

from collections import defaultdict
from itertools import product
from random import Random

from verify_edge_orbit_sphere_registration import (
    components,
    cycles,
    inverse,
    triangulation,
)


def table(faces, orders):
    """Faces alternate vertex shores; even positions are on the first shore."""
    n = 4 * len(faces)
    a, b, q = [list(range(n)) for _ in range(3)]
    by_edge = defaultdict(list)
    for i, square in enumerate(faces):
        assert len(set(square)) == len(square) == 4
        for j in range(4):
            site = 4 * i + j
            edge = tuple(sorted((square[j], square[(j + 1) % 4])))
            by_edge[edge].append(site)
            prev = 4 * i + (j - 1) % 4
            row = (a, b)[j % 2]
            row[site], row[prev] = prev, site
    for edge, sites in by_edge.items():
        order = orders.get(edge, sites)
        assert set(sites) == set(order) and len(sites) == len(order)
        for u, v in zip(order, order[1:] + order[:1], strict=True):
            q[u] = v
    return (inverse(q), tuple(a), tuple(b), tuple(range(n)))


def canonical(rows, root):
    order = [root]
    ranks = {root: 0}
    result = []
    for x in order:
        out = []
        for row in rows:
            y = row[x]
            if y not in ranks:
                ranks[y] = len(order)
                order.append(y)
            out.append(ranks[y])
        result.append(tuple(out))
    assert len(order) == len(rows[0])
    return result


def read_flag(tri, first, corners):
    """Propagate the root's order and shore, then use the colour-3 gauge."""
    pending = [first]
    info = {first: (tuple(corners), True)}
    for i in pending:
        frame, black = info[i]
        tet = tri.tetrahedron(i)
        for f in frame:
            target = tet.adjacentTetrahedron(f).index()
            perm = tet.adjacentGluing(f)
            val = tuple(perm[a] for a in frame), not black
            if target in info:
                assert val == info[target]
            else:
                pending.append(target)
                info[target] = val
    blacks = [x for x in pending if info[x][1]]
    white = {
        tri.tetrahedron(x).adjacentTetrahedron(info[x][0][3]).index(): i
        for i, x in enumerate(blacks)
    }
    rows = [
        tuple(
            white[tri.tetrahedron(x).adjacentTetrahedron(info[x][0][c]).index()]
            for x in blacks
        )
        for c in range(4)
    ]
    assert rows[3] == tuple(range(len(blacks)))
    return tuple(rows)


def check(faces, orders, sphere, rng):
    rows = table(faces, orders)
    tri = triangulation(rows)
    assert tri.size() == 8 * len(faces) and tri.isConnected()
    assert tri.isSphere() == sphere
    root = rng.randrange(len(rows[0]))
    relabel = tri.randomiseLabelling(False)
    actual = read_flag(
        tri,
        relabel.simpImage(root),
        tuple(relabel.facetPerm(root)[i] for i in range(4)),
    )
    assert canonical(rows, root) == canonical(actual, 0)
    q0, a, b, _ = actual
    assert len(components((a, b))) == len(faces)
    assert len(cycles(q0)) == len(
        {
            tuple(sorted((face[i], face[(i + 1) % 4])))
            for face in faces
            for i in range(4)
        }
    )
    return sum(v.linkEulerChar() != 2 for v in tri.vertices())


def grid(width, height, periodic):
    def point(i, j):
        return (i % width, j % height) if periodic else (i, j)

    faces = []
    for i in range(width):
        for j in range(height):
            square = [
                point(i, j),
                point(i + 1, j),
                point(i + 1, j + 1),
                point(i, j + 1),
            ]
            if (i + j) % 2:
                square = square[1:] + square[:1]
            faces.append(square)
    return faces


def check_insertions(d, rng):
    # Shores: u and a_i are even; v and b_i are odd.
    u, v = 0, 1
    a = [2 + 2 * i for i in range(d)]
    b = [3 + 2 * i for i in range(d)]
    faces = []
    for i in range(d - 1):
        faces.extend([[a[i], v, a[i + 1], b[i]], [u, b[i], a[i + 1], b[i + 1]]])
    rows = table(faces, {})
    q = inverse(rows[0])
    face_ids = []
    for pairing in rows[1:3]:
        boundary = cycles(tuple(q[pairing[x]] for x in range(len(q))))
        face_ids.append({x: i for i, orbit in enumerate(boundary) for x in orbit})
    old_orders = {}
    for orbit in cycles(q):
        i, j = divmod(orbit[0], 4)
        edge = tuple(sorted((faces[i][j], faces[i][(j + 1) % 4])))
        old_orders[edge] = list(orbit)
    total = 0
    accepted = 0
    for k in range(d):
        square = [u, b[k], a[k], v]
        keys = [tuple(sorted(square[j : j + 2])) for j in range(3)]
        successes = 0
        for gaps in product(*(old_orders[e] for e in keys)):
            admissible = face_ids[1][gaps[0]] == face_ids[1][gaps[1]] and (
                face_ids[0][gaps[1]] == face_ids[0][gaps[2]]
            )
            new_orders = {e: row.copy() for e, row in old_orders.items()}
            for j, (e, gap) in enumerate(zip(keys, gaps, strict=True)):
                new_orders[e].insert(new_orders[e].index(gap), 4 * len(faces) + j)
            check(faces + [square], new_orders, admissible, rng)
            successes += int(admissible)
            total += 1
        assert successes > 0
        accepted += successes
    return accepted, total


def main():
    rng = Random(8452)
    assert check(grid(3, 4, False), {}, True, rng) == 0
    assert check(grid(4, 6, True), {}, False, rng) == 2
    accepted, total = check_insertions(8, rng)
    print(
        f"Checked all {total} charts for the eight expansion paths; {accepted} preserve the sphere."
    )
    for pages in (3, 5, 11):
        book = [[0, 1, 2 + 2 * i, 3 + 2 * i] for i in range(pages)]
        sites = [4 * i for i in range(pages)]
        rng.shuffle(sites)
        assert check(book, {(0, 1): sites}, True, rng) == 0
        shells = [[0, 1, 2, 3] for _ in range(pages)]
        compatible = {}
        for j in (1, 3):
            edge = tuple(sorted((j, (j + 1) % 4)))
            compatible[edge] = list(reversed([4 * i + j for i in range(pages)]))
        assert check(shells, compatible, True, rng) == 0
        assert check(shells, {}, False, rng) > 0
    print(
        "Disk and torus grids, permuted books, and compatible/incompatible parallel squares checked."
    )
    print(
        "Recovered each rooted cyclic rotation table after randomising all chambers and corners."
    )


if __name__ == "__main__":
    main()
