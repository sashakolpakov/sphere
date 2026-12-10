"""Check the rank-three sphere base with origami peripheral words.

    PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_origami_johansson_lifts.py

--native-through controls the degree bound for native checks of involution pairs,
one reconstructed face table per unrooted orbit. The rooted fixed-point-free
polygon count always runs through degree eight.
"""

import argparse
from collections import Counter
from itertools import permutations, product
from math import factorial

from verify_alternating_johansson_pairs import compose, cycles, inverse
from verify_johansson_cube_fillings import cubical_filling, orbit_count, regina
from verify_johansson_partial_matching_lifts import THETA, lift_graph_action
from verify_proper_johansson_cover_bases import (
    components,
    cycle_indices,
    cyclic_class,
    graph_words,
    spanning_tree,
)

BASE_A = (6, 11, 5, 7, 0, 10, 4, 9, 1, 3, 2, 8)
BASE_B = (6, 3, 5, 1, 0, 9, 10, 2, 11, 7, 4, 8)


def check_base():
    record = graph_words(BASE_A, BASE_B, THETA)
    assert record["rank"] == 3
    raw = [row["local"] for row in record["planar_faces"]]
    assert (-2,) in raw
    projected = Counter(cyclic_class(tuple(i for i in w if abs(i) != 2)) for w in raw)
    assert projected == {(): 1, (-1,): 2, (-3,): 2, (-3, -1, 3, 1): 1}


def face_table(p, q):
    identity = tuple(range(len(p)))
    return cubical_filling(*lift_graph_action(BASE_A, BASE_B, THETA, (p, identity, q)))


def action_key(p, q):
    """Unrooted conjugacy of transitive actions with the two generators named."""
    encodings = []
    for s in range(len(p)):
        order, indices, table = [s], {s: 0}, []
        for i in order:
            for j in (p[i], q[i]):
                if j not in indices:
                    indices[j] = len(order)
                    order.append(j)
                table.append(indices[j])
        encodings.append(tuple(table))
    return min(encodings)


def quotient_group(p, q):
    """Fill all p-, q-, and commutator first returns in the rank-two Schreier graph."""
    actions = inverse(p), inverse(q)
    back = p, q
    d = len(p)
    edges = [(s, step[s]) for s in range(d) for step in actions]
    _, tree = spanning_tree(edges)
    chords = [e for e in range(1, 2 * d + 1) if e not in tree]
    generator = {edge: j for j, edge in enumerate(chords)}
    group = regina.GroupPresentation(len(chords))
    for word in ((1,), (2,), (1, 2, -1, -2)):
        seen = set()
        for first in range(d):
            if first in seen:
                continue
            relation = regina.GroupExpression()
            s = first
            while s not in seen:
                seen.add(s)
                for letter in word:
                    j = abs(letter) - 1
                    nxt = (actions if letter > 0 else back)[j][s]
                    source = s if letter > 0 else nxt
                    edge = 2 * source + j + 1
                    if edge in generator:
                        relation.addTermLast(generator[edge], 1 if letter > 0 else -1)
                    s = nxt
            assert s == first
            group.addRelation(relation)
    return group


def polygon_group(p, q):
    """Collapse the local surfaces; return their total genus and the resulting group."""
    h = compose(q, compose(p, inverse(q)))
    vertices = components(p, h)
    at_vertex = cycle_indices(vertices)
    edge_sides = cycles(p)
    edge_of = cycle_indices(edge_sides)
    edges = [(at_vertex[c[0]], at_vertex[q[c[0]]]) for c in edge_sides]
    _, tree = spanning_tree(edges)
    chords = [e for e in range(1, len(edges) + 1) if e not in tree]
    generator = {edge: j for j, edge in enumerate(chords)}
    group = regina.GroupPresentation(len(chords))
    for face in cycles(q):
        relation = regina.GroupExpression()
        for i in face:
            edge = edge_of[i] + 1
            if edge in generator:
                relation.addTermLast(generator[edge], 1)
        group.addRelation(relation)
    euler = 2 * len(edge_sides) + len(cycles(compose(inverse(h), p))) - len(p)
    total_genus, parity = divmod(2 * len(vertices) - euler, 2)
    assert parity == 0 and total_genus >= 0
    return total_genus, group


def polygon_sphere(p, q):
    """The p-paired sides are identified tail to tail; fixed sides stay on the boundary."""
    heads = compose(q, compose(p, inverse(q)))
    vertex_count = orbit_count(p, heads)
    euler = vertex_count - len(cycles(p)) + len(cycles(q))
    has_boundary = any(i == j for i, j in enumerate(p))
    return euler == (1 if has_boundary else 2)


def compare_general_actions():
    for d in range(1, 5):
        tested = set()
        tables = tuple(permutations(range(d)))
        for p, q in product(tables, repeat=2):
            if orbit_count(p, q) != 1:
                continue
            key = action_key(p, q)
            if key in tested:
                continue
            tested.add(key)
            native = face_table(p, q)
            group = quotient_group(p, q)
            assert native.size() == 24 * d and native.isValid() and native.isConnected()
            assert group.abelianisation() == native.homology()
            genus, polygon = polygon_group(p, q)
            if genus == 0:
                assert group.abelianisation() == polygon.abelianisation()
            group.simplify()
            if not group.countGenerators():
                assert native.isSphere()
            elif not group.abelianisation().isTrivial():
                assert not native.isSphere()
        print(
            f"General pairs at degree {d}: {len(tested)} unrooted groups compared natively"
        )


def compare_polygon_actions(native_through):
    for d in range(1, max(native_through, 8) + 1):
        rooted_fixed_free = None
        for t in range(d // 2 + 1):
            if d > native_through and 2 * t != d:
                continue
            p = tuple(i ^ 1 if i < 2 * t else i for i in range(d))
            named_q = 0
            tested = set()
            for q in permutations(range(d)):
                if orbit_count(p, q) != 1:
                    continue
                sphere = polygon_sphere(p, q)
                named_q += sphere
                if d <= native_through:
                    key = action_key(p, q)
                    if key not in tested:
                        native = face_table(p, q)
                        assert native.size() == 24 * d
                        assert native.isSphere() == sphere
                        tested.add(key)
            if 2 * t == d:
                # d! / |Cent(p)| ways to number p; a rooted orbit has (d-1)! numberings.
                rooted, remainder = divmod(d * named_q, 2**t * factorial(t))
                assert remainder == 0
                expected = (
                    3
                    * 2 ** (t - 1)
                    * factorial(2 * t)
                    // (factorial(t) * factorial(t + 2))
                )
                assert rooted == expected
                rooted_fixed_free = rooted
        if rooted_fixed_free is not None:
            print(
                f"Degree {d}: {rooted_fixed_free} sheet-rooted spheres with fixed-point-free p"
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native-through", type=int, default=6)
    args = parser.parse_args()
    check_base()
    compare_general_actions()
    compare_polygon_actions(args.native_through)
