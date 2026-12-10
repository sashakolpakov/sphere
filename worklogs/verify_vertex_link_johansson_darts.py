"""Check the four-corner-cube Johansson construction from tetrahedron maps.

Default: standard-library checks on recorded one-vertex sphere, lens-space,
and S2 x S1 tables.  --regina reconstructs those tables, independently checks
their topology/homology, and adds Regina's Poincare-sphere example.

  python3 -B worklogs/verify_vertex_link_johansson_darts.py --sisters
  PYTHONPATH=/tmp/tetra-regina-runtime /opt/homebrew/bin/python3.14 -B \
    worklogs/verify_vertex_link_johansson_darts.py --regina --sisters

The optional sister census tests cyclic matching and triple coherence ONLY;
it does not claim that every counted matching is realizable or filling.
"""

import argparse
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import gcd, prod


class DSU:
    def __init__(self, items):
        self.parent = {x: x for x in items}

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def join(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.parent[max(a, b)] = min(a, b)

    def groups(self):
        groups = defaultdict(list)
        for x in self.parent:
            groups[self.find(x)].append(x)
        return list(groups.values())


def determinant(matrix):
    a = [list(row) for row in matrix]
    sign, previous = 1, 1
    for k in range(len(a) - 1):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                numerator = a[i][j] * a[k][k] - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = a[k][k]
    return sign * a[-1][-1] if a else 1


def homology_summary(rows, generators):
    """Free rank and torsion order from exact determinantal divisors."""
    for rank in range(min(len(rows), generators), 0, -1):
        divisor = 0
        for rs in combinations(range(len(rows)), rank):
            for cs in combinations(range(generators), rank):
                divisor = gcd(
                    divisor, determinant([[rows[i][j] for j in cs] for i in rs])
                )
        if divisor:
            return generators - rank, divisor
    return generators, 1


def cyclic_word(word):
    inverse = tuple(-x for x in reversed(word))
    return min(w[i:] + w[:i] for w in (tuple(word), inverse) for i in range(len(w)))


def orientation_sign(p):
    inversions = sum(x > y for x, y in combinations(p, 2))
    return (-1) ** inversions


def a4_reconstruction(table):
    """Recover the actual 4-vertex gluing permutation on every face from A,B,theta."""
    signs, queue = {0: 1}, [0]
    for t in queue:
        for u, p in table[t]:
            other = -signs[t] * orientation_sign(p)
            if u not in signs:
                signs[u] = other
                queue.append(u)
            assert signs[u] == other
    assert len(signs) == len(table)

    a, b, theta = {}, {}, {}
    for t, sign in signs.items():
        for w, i, j, k in permutations(range(4)):
            if orientation_sign((w, i, j, k)) != sign:
                continue
            x = t, w, i, j, k
            b[x] = t, w, j, k, i  # rotate triangle at sheet w
            theta[x] = t, i, j, w, k  # jump to sheet i in corner cube k
            u, p = table[t][j]  # cross the link side ik
            a[x] = u, p[w], p[j], p[i], p[k]

    chambers = DSU(b)
    for x, next_vertex in b.items():
        chambers.join(x, next_vertex)
        chambers.join(x, theta[x])
        assert b[b[next_vertex]] == theta[theta[theta[x]]] == x
        paired = b[theta[x]]
        assert next_vertex != x and theta[x] != x and paired != x
        assert b[theta[paired]] == x
    groups = chambers.groups()
    assert len(groups) == len(table)
    assert all(len(group) == 12 and len({x[0] for x in group}) == 1 for group in groups)

    binv = {v: u for u, v in b.items()}
    e = {x: binv[a[x]] for x in a}
    f = {x: binv[e[b[x]]] for x in a}
    for x, target in f.items():
        assert e[e[x]] == f[target] == x and e[x] != x and target != x
        assert f[theta[x]] == theta[theta[target]]
        t, w, i, j, k = x
        u, p = table[t][k]
        assert target == (u, p[w], p[j], p[i], p[k])

    # The B-orbits are chamber vertices, theta-orbits are faces, and F
    # pairs face corners. Use the input labels only to compare the result.
    vertex = {x: min(x, b[x], b[b[x]]) for x in b}
    face = {x: min(x, theta[x], theta[theta[x]]) for x in theta}
    chamber_vertices = {
        chambers.find(group[0]): {vertex[x] for x in group} for group in groups
    }
    assert all(len(vs) == 4 for vs in chamber_vertices.values())
    decoded = {}
    for x in set(face.values()):
        corners = (x, theta[x], theta[theta[x]])
        target = f[x]
        assert face[x] != face[target]
        assert all(face[f[z]] == face[target] for z in corners)
        src, dst = chambers.find(x), chambers.find(target)
        gluing = {vertex[z]: vertex[f[z]] for z in corners}
        assert len(gluing) == len(set(gluing.values())) == 3
        (missing,) = chamber_vertices[src] - gluing.keys()
        (opposite,) = chamber_vertices[dst] - set(gluing.values())
        gluing[missing] = opposite
        key = (src[0], missing[1])
        assert key not in decoded
        decoded[key] = (dst[0], tuple(v[1] for _, v in sorted(gluing.items())))
    assert decoded == {
        (t, k): pair for t, row in enumerate(table) for k, pair in enumerate(row)
    }


def canonical_check(table):
    n = len(table)
    vertices = DSU((t, i) for t in range(n) for i in range(4))
    edges = DSU(
        (t, i, j) for t in range(n) for i in range(4) for j in range(4) if i != j
    )
    faces = DSU((t, f) for t in range(n) for f in range(4))
    for t, row in enumerate(table):
        for f, (u, p) in enumerate(row):
            assert sorted(p) == list(range(4))
            v, inverse = table[u][p[f]]
            assert v == t and all(inverse[p[i]] == i for i in range(4))
            faces.join((t, f), (u, p[f]))
            for i in range(4):
                if i != f:
                    vertices.join((t, i), (u, p[i]))
                    for j in range(4):
                        if j not in (i, f):
                            edges.join((t, i, j), (u, p[i], p[j]))
    assert len(vertices.groups()) == 1
    assert all(
        edges.find((t, i, j)) != edges.find((t, j, i)) for t, i, j in edges.parent
    )

    # Branch (t,i,k,l): in corner cube i, sheet k meets sheet l.
    # The free coordinate j is the fourth tetrahedron vertex.  Its 0-side
    # crosses an old face, while its 1-side crosses to corner cube j.
    branches = list(edges.parent)
    branches = [
        (t, i, k, l) for t, k, l in branches for i in range(4) if i not in (k, l)
    ]

    def across(branch, bit):
        t, i, k, l = branch
        j = next(x for x in range(4) if x not in (i, k, l))
        if bit:
            return t, j, k, l
        u, p = table[t][j]
        return u, p[i], p[k], p[l]

    def sister(branch):
        t, i, k, l = branch
        return t, i, l, k

    curves = []
    unseen = set(branches)
    while unseen:
        start = min(unseen)
        current, bit, curve = start, 0, []
        while current not in curve:
            curve.append(current)
            unseen.remove(current)
            current, bit = across(current, bit), 1 - bit
        assert current == start and bit == 0
        curves.append(curve)
    curve_of = {branch: i for i, curve in enumerate(curves) for branch in curve}
    pair = {i: curve_of[sister(curve[0])] for i, curve in enumerate(curves)}
    assert all(pair[i] != i and pair[pair[i]] == i for i in pair)
    for branch in branches:
        assert sister(sister(branch)) == branch
        assert curve_of[sister(branch)] == pair[curve_of[branch]]
        assert all(
            sister(across(branch, b)) == across(sister(branch), b) for b in (0, 1)
        )

    # Independently identify each normalized curve with an endpoint germ.
    curve_germ = {}
    for i, curve in enumerate(curves):
        germs = {edges.find((t, k, l)) for t, _, k, l in curve}
        assert len(germs) == 1
        curve_germ[i] = germs.pop()
        assert len(curve) == 2 * sum(
            edges.find(x) == curve_germ[i] for x in edges.parent
        )
    assert len(set(curve_germ.values())) == len(curves) == 2 * (n + 1)

    # Literal square normalization, including repeated vertices/edges.
    squares = [
        (t, i, k) for t in range(n) for i in range(4) for k in range(4) if i != k
    ]
    corners = [(q, bits) for q in squares for bits in product((0, 1), repeat=2)]
    qvertices = DSU(corners)
    qedges = DSU(
        (q, j, bit)
        for q in squares
        for j in range(4)
        if j not in q[1:]
        for bit in (0, 1)
    )
    sheets = DSU(squares)
    for q, bits in corners:
        t, i, k = q
        axes = [j for j in range(4) if j not in (i, k)]
        values = dict(zip(axes, bits))
        for j in axes:
            if values[j]:
                target = (t, j, k)
                target_values = {
                    i: 1,
                    axes[1 - axes.index(j)]: values[axes[1 - axes.index(j)]],
                }
                target_axis = i
            else:
                u, p = table[t][j]
                target = (u, p[i], p[k])
                target_values = {p[x]: value for x, value in values.items()}
                target_axis = p[j]
            target_bits = tuple(target_values[x] for x in sorted(target_values))
            qvertices.join((q, bits), (target, target_bits))
            qedges.join((q, j, values[j]), (target, target_axis, values[j]))
            sheets.join(q, target)
    assert len(sheets.groups()) == 1
    assert (len(qvertices.groups()), len(qedges.groups()), len(squares)) == (
        12 * n + 2,
        24 * n,
        12 * n,
    )

    # Recover the literal link's vertices, edge midpoints and face centres
    # from the corner-square mesh, not just its Euler characteristic.
    link_edges = DSU(
        (t, k, f) for t in range(n) for k in range(4) for f in range(4) if f != k
    )
    for t, k, f in link_edges.parent:
        u, p = table[t][f]
        link_edges.join((t, k, f), (u, p[k], p[f]))
    vertex_keys = defaultdict(set)
    for q, bits in corners:
        t, i, k = q
        if bits == (0, 0):
            key = (0, edges.find((t, k, i)))
        elif bits == (1, 1):
            key = (2, (t, k))
        else:
            axes = [j for j in range(4) if j not in (i, k)]
            key = (1, link_edges.find((t, k, axes[bits.index(0)])))
        vertex_keys[qvertices.find((q, bits))].add(key)
    assert all(len(keys) == 1 for keys in vertex_keys.values())
    assert len({next(iter(keys)) for keys in vertex_keys.values()}) == 12 * n + 2

    # Sister branch identifications form exactly the three crossings in a cube.
    triples = DSU(squares)
    for branch in branches:
        triples.join(branch[:3], sister(branch)[:3])
    assert len(triples.groups()) == 4 * n
    assert all(
        len(group) == 3 and len({q[:2] for q in group}) == 1
        for group in triples.groups()
    )

    # Choose generator signs from sister curves, then read each actual
    # triple's three branches as a cyclic edge-boundary word.
    signed_curve = {}
    for i in range(len(curves)):
        if i not in signed_curve:
            label = len(signed_curve) // 2 + 1
            signed_curve[i], signed_curve[pair[i]] = label, -label
    edge_sign = {curve_germ[i]: signed_curve[i] for i in range(len(curves))}
    triple_words = {}
    for group in triples.groups():
        t, i = group[0][:2]
        k, l, m = sorted(q[2] for q in group)
        triple_words[t, i] = cyclic_word(
            [signed_curve[curve_of[(t, i, x, y)]] for x, y in ((k, l), (l, m), (m, k))]
        )
        face_word = [
            edge_sign[edges.find((t, x, y))] for x, y in ((k, l), (l, m), (m, k))
        ]
        assert triple_words[t, i] == cyclic_word(face_word)
    rows = []
    for face_pair in faces.groups():
        assert len(face_pair) == 2
        assert len({triple_words[f] for f in face_pair}) == 1
        row = [0] * (n + 1)
        for letter in triple_words[face_pair[0]]:
            row[abs(letter) - 1] += 1 if letter > 0 else -1
        rows.append(row)
    self_crossings = sum(
        len({curve_of[(t, i, k, l)] for l in range(4) if l not in (i, k)}) == 1
        for t, i, k in squares
    )
    return curves, homology_summary(rows, n + 1), self_crossings


def sister_census(curves):
    """No realization assertion: only cyclic sister maps with triangle orbits."""

    def pairings(remaining):
        if not remaining:
            yield []
            return
        a, *rest = remaining
        for b in rest:
            if len(curves[a]) == len(curves[b]):
                for tail in pairings([x for x in rest if x != b]):
                    yield [(a, b), *tail]

    candidates = coherent = canonical = 0
    points = {branch[:3] for curve in curves for branch in curve}
    for pairs in pairings(list(range(len(curves)))):
        choices = [
            sorted(
                {
                    tuple(
                        (sign * j + offset) % len(curves[a])
                        for j in range(len(curves[a]))
                    )
                    for sign in (-1, 1)
                    for offset in range(len(curves[a]))
                }
            )
            for a, _ in pairs
        ]
        for params in product(*choices):
            candidates += 1
            mate = {}
            for (a, b), permutation in zip(pairs, params):
                for j, branch in enumerate(curves[a]):
                    other = curves[b][permutation[j]]
                    mate[branch], mate[other] = other, branch
            components = DSU(points)
            neighbours = defaultdict(set)
            for branch, other in mate.items():
                x, y = branch[:3], other[:3]
                components.join(x, y)
                neighbours[x].add(y)
            good = all(len(g) == 3 for g in components.groups()) and all(
                len(neighbours[x]) == 2 and x not in neighbours[x] for x in points
            )
            coherent += good
            is_canonical = all(
                other == (t, i, l, k) for (t, i, k, l), other in mate.items()
            )
            canonical += is_canonical
            assert not is_canonical or good
    assert canonical == 1
    return candidates, coherent


def recorded_fixtures():
    a, ai, b = (1, 2, 3, 0), (3, 0, 1, 2), (0, 1, 3, 2)
    c, ci = (2, 0, 3, 1), (1, 3, 0, 2)
    identity = (0, 1, 2, 3)
    return [
        ("one-tet sphere", [[(0, a), (0, ai), (0, b), (0, b)]], (0, 1), True),
        ("L(5,2)", [[(0, a), (0, ai), (0, c), (0, ci)]], (0, 5), False),
        (
            "S2 x S1",
            [
                [(0, ai), (1, identity), (1, identity), (0, a)],
                [(1, ai), (0, identity), (0, identity), (1, a)],
            ],
            (1, 1),
            False,
        ),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regina", action="store_true")
    parser.add_argument("--sisters", action="store_true")
    args = parser.parse_args()
    fixtures = recorded_fixtures()
    if args.regina:
        try:
            from regina import engine as regina
        except ImportError:
            import regina
        for name, tri, sphere in (
            ("Bing sphere", regina.Example3.bingsHouse(), True),
            ("L(3,1)", regina.Example3.lens(3, 1), False),
            ("Poincare sphere", regina.Example3.poincare(), False),
        ):
            table = [
                [
                    (
                        tri.tetrahedron(t).adjacentTetrahedron(f).index(),
                        tuple(
                            tri.tetrahedron(t).adjacentGluing(f)[j] for j in range(4)
                        ),
                    )
                    for f in range(4)
                ]
                for t in range(tri.size())
            ]
            hom = tri.homology()
            expected = (
                hom.rank(),
                prod(
                    int(str(hom.invariantFactor(i)))
                    for i in range(hom.countInvariantFactors())
                ),
            )
            fixtures.append((name, table, expected, sphere))
    for name, table, expected, sphere in fixtures:
        curves, homology, self_crossings = canonical_check(table)
        a4_reconstruction(table)
        assert homology == expected
        if args.regina:
            tri = regina.Triangulation3()
            for _ in table:
                tri.newTetrahedron()
            for t, row in enumerate(table):
                for f, (u, p) in enumerate(row):
                    if tri.tetrahedron(t).adjacentTetrahedron(f) is None:
                        tri.tetrahedron(t).join(f, tri.tetrahedron(u), regina.Perm4(*p))
            assert tri.isValid() and tri.isClosed() and tri.isOrientable()
            assert tri.countVertices() == 1 and tri.isSphere() == sphere
            hom = tri.homology()
            assert homology == (
                hom.rank(),
                prod(
                    int(str(hom.invariantFactor(i)))
                    for i in range(hom.countInvariantFactors())
                ),
            )
        print(
            f"{name}: {len(table)} tets, {4 * len(table)} triples, "
            f"curve lengths {dict(sorted(Counter(map(len, curves)).items()))}, "
            f"{self_crossings} self-crossings, H1 rank/order {homology}"
        )
        if args.sisters and len(table) == 1:
            total, coherent = sister_census(curves)
            print(
                f"  Sister maps: {coherent}/{total} triple-coherent (not a realizability test)."
            )
    print(
        f"PASS: {len(fixtures)} canonical tables; normalized spheres, sister darts, "
        "triple words, H1, and exact face-table reconstruction from A4 chambers."
    )


if __name__ == "__main__":
    main()
