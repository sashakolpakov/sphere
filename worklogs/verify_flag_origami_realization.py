"""Check the ordered-colour encoding, inverse, and pure-triple origami transfer.

    PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_flag_origami_realization.py

--native additionally compares the homology of 864N-tetrahedron Johansson tables
and checks the one-tetrahedron S^3 example with Regina's sphere recognizer.
"""

import argparse
from itertools import permutations, product

from verify_alternating_johansson_pairs import compose, cycles, inverse
from verify_johansson_cube_fillings import orbit_count, regina
from verify_origami_johansson_lifts import face_table, quotient_group


def change_rank(order, rank):
    entries = list(order)
    entries[rank], entries[rank + 1] = entries[rank + 1], entries[rank]
    return tuple(entries)


def flag_matchings(tri):
    """Three black-to-black matchings after the rank-zero matching is contracted."""

    def adjacent(flag, rank):
        t, order = flag
        if rank < 3:
            return t, change_rank(order, rank)
        tetra = tri.tetrahedron(t)
        face = order[3]
        glue = tetra.adjacentGluing(face)
        return tetra.adjacentTetrahedron(face).index(), tuple(glue[v] for v in order)

    # Every matching changes shore, even when the old triangulation self-glues.
    black = []
    for t in range(tri.size()):
        for order in permutations(range(4)):
            if regina.Perm4(*order).sign() == tri.tetrahedron(t).orientation():
                black.append((t, order))
    index = {flag: i for i, flag in enumerate(black)}
    return tuple(
        tuple(index[adjacent(adjacent(flag, rank), 0)] for flag in black)
        for rank in (1, 2, 3)
    )


def origami_tables(matchings):
    n = len(matchings[0])
    p = tuple(3 * matchings[j][i] + j for i in range(n) for j in range(3))
    q = tuple(3 * i + (j + 1) % 3 for i in range(n) for j in range(3))
    return p, q


def recover_matchings(p, q):
    """Propagate one layer and use the q-orbits as the recovered black vertices."""
    root = next(c[0] for c in cycles(p) if len(c) == 3)
    layers = {root: 0}
    queue = [root]
    for i in queue:
        for j, layer in ((p[i], layers[i]), (q[i], (layers[i] + 1) % 3)):
            if j not in layers:
                layers[j] = layer
                queue.append(j)
            assert layers[j] == layer
    assert len(queue) == len(p)
    assert {i for i, layer in layers.items() if layer == 0} == {
        i for c in cycles(p) if len(c) == 3 for i in c
    }
    columns = cycles(q)
    names = {i: j for j, col in enumerate(columns) for i in col}
    matchings = [[None] * len(columns) for _ in range(3)]
    for i, layer in layers.items():
        matchings[layer][names[i]] = names[p[i]]
    return tuple(tuple(row) for row in matchings)


def decode_triangulation(matchings):
    """Read each old parameter tetrahedron before crossing its original facets."""
    n = len(matchings[0])
    maps = (tuple(range(n)), *matchings)
    backwards = tuple(inverse(p) for p in maps)

    def adjacent(flag, rank):
        side, vertex = flag
        image = maps[rank] if side == 0 else backwards[rank]
        return 1 - side, image[vertex]

    tri = regina.Triangulation3()
    chart = {}
    for side in (0, 1):
        for i in range(n):
            start = (side, i)
            if start in chart:
                continue
            t = tri.newTetrahedron().index()
            chart[start] = t, tuple(range(4))
            queue = [start]
            for flag in queue:
                _, order = chart[flag]
                for rank in range(3):
                    other = adjacent(flag, rank)
                    expected = t, change_rank(order, rank)
                    if other not in chart:
                        chart[other] = expected
                        queue.append(other)
                    assert chart[other] == expected
            assert len(queue) == 24
    for flag, (t, order) in chart.items():
        u, target = chart[adjacent(flag, 3)]
        glue = [None] * 4
        for x, y in zip(order, target):
            glue[x] = y
        facet = order[3]
        perm = regina.Perm4(*glue)
        tetra = tri.tetrahedron(t)
        if tetra.adjacentTetrahedron(facet) is None:
            tetra.join(facet, tri.tetrahedron(u), perm)
        assert tetra.adjacentTetrahedron(facet).index() == u
        assert tetra.adjacentGluing(facet) == perm
    return tri


def check_prime_flags(tri, matchings):
    from verify_edge_orbit_sphere_registration import triangulation

    n = len(matchings[0])
    rows = (tuple(range(n)), *matchings)
    mesh = triangulation(rows)
    subdivided = regina.Triangulation3(tri)
    subdivided.subdivide()
    assert mesh.isoSig() == subdivided.isoSig()
    folded_facets = 0
    for tetra in tri.tetrahedra():
        for f in range(4):
            g = tetra.adjacentGluing(f)
            if (
                tetra.adjacentTetrahedron(f) == tetra
                and f < g[f]
                and all(g[i] == i for i in range(4) if i not in (f, g[f]))
            ):
                folded_facets += 1
    simple_caps = sum(
        len({t.adjacentTetrahedron(f).index() for f in range(4)}) == 4
        for t in mesh.tetrahedra()
    )
    assert simple_caps == 24 * tri.size() - 4 * folded_facets
    inverses = [inverse(row) for row in rows]
    for a in range(4):
        for b in range(a):
            assert len(cycles(compose(inverses[a], rows[b]))) > 1
    if tri.size() == 1:
        # Each cut of odd black-plus-white cardinality and size four uses one
        # edge of each colour. Check every candidate on the native fixtures.
        adjacency = [[] for _ in range(2 * n)]
        for c, row in enumerate(rows):
            for i, j in enumerate(row):
                edge = 1 << (c * n + i)
                adjacency[i].append((n + j, edge))
                adjacency[n + j].append((i, edge))
        separating = 0
        for selection in product(range(n), repeat=4):
            cut = sum(1 << (c * n + i) for c, i in enumerate(selection))
            seen, queue = {0}, [0]
            for i in queue:
                for j, edge in adjacency[i]:
                    if not edge & cut and j not in seen:
                        seen.add(j)
                        queue.append(j)
            if len(seen) != 2 * n:
                assert len(seen) in (1, 2 * n - 1)
                separating += 1
        assert separating == 2 * n
    print(
        f"Native flag table with {2 * n} chambers and {simple_caps} simple caps verified"
    )


def main(native, prime_flags):
    examples = (
        regina.Example3.threeSphere(),
        regina.Example3.lens(5, 2),
        regina.Example3.sphereBundle(),
        regina.Example3.threeTorus(),
    )
    for tri in examples:
        matchings = flag_matchings(tri)
        if prime_flags:
            check_prime_flags(tri, matchings)
        p, q = origami_tables(matchings)
        n = tri.size()
        assert len(p) == 36 * n and len(cycles(p)) == 16 * n
        assert {len(c) for c in cycles(p)} == {2, 3}
        assert {len(c) for c in cycles(q)} == {3}
        assert orbit_count(p, q) == 1
        if n > 1:
            assert len(cycles(compose(p, q))) <= 7 * n
        assert decode_triangulation(recover_matchings(p, q)).isoSig() == tri.isoSig()
        gp = quotient_group(p, q)
        assert gp.abelianisation() == tri.homology()
        if native:
            lifted = face_table(p, q)
            assert lifted.size() == 864 * n
            lifted.simplifyToLocalMinimum()
            assert lifted.homology() == tri.homology()
            if tri.isSphere():
                assert lifted.isSphere()
        print(
            f"{n} tetrahedra, H1 = {tri.homology()}, degree {len(p)}: inverse verified"
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native", action="store_true")
    parser.add_argument(
        "--prime-flags",
        action="store_true",
        help="check native barycentric tables, caps and small four-edge cuts",
    )
    args = parser.parse_args()
    main(args.native, args.prime_flags)
