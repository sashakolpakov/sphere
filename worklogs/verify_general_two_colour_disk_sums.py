#!/usr/bin/env python3
"""Check actual coloured face tables for two-colour disk connected sums.

This is a finite regression for the all-size local theorem, not a census.
It checks long, remote attachment edges, both incident-end degeneracies,
all six alternating-cycle partitions, the physical four-edge seam, and
exact cap recovery. Run with a Python interpreter supporting Regina.
"""
from collections import Counter
from itertools import combinations
import json
import sys

sys.path.insert(0, "/tmp/tetra-regina-runtime")
import regina.engine as regina


def cycle_sphere(n, identity_colours=(0, 1), step=1):
    return [[i if c in identity_colours else (i + step) % n
             for i in range(n)] for c in range(4)]


def cross_polytope():
    black = [v for v in range(16) if v.bit_count() % 2 == 0]
    names = {v: i for i, v in enumerate(black)}
    return [[names[v ^ 1 ^ (1 << c)] for v in black] for c in range(4)]


def disjoint(a, b):
    n = len(a[0])
    return [a[c] + [n + v for v in b[c]] for c in range(4)]


def edges(rows, colours=range(4)):
    return [(c, (0, u), (1, v))
            for c in colours for u, v in enumerate(rows[c])]


def components(rows, colours=range(4), omitted=(), vertices=None):
    omitted = set(omitted)  # Physical edge names (colour, black chamber).
    if vertices is None:
        vertices = {(shore, i) for shore in (0, 1)
                    for i in range(len(rows[0]))}
    adj = {v: [] for v in vertices}
    for c, u, v in edges(rows, colours):
        if (c, u[1]) not in omitted and u in adj and v in adj:
            adj[u].append(v)
            adj[v].append(u)
    unseen, out = set(vertices), []
    while unseen:
        todo = [min(unseen)]
        found = {todo[0]}
        unseen.remove(todo[0])
        while todo:
            for v in adj[todo.pop()]:
                if v in unseen:
                    unseen.remove(v)
                    found.add(v)
                    todo.append(v)
        out.append(frozenset(found))
    return set(out)


def cut_cycle_paths(rows, c, d, uc, ud):
    palette = components(rows, (c, d))
    circle = next(x for x in palette if (0, uc) in x)
    assert (0, ud) in circle, "Attachment edges are not on one cycle"
    pieces = components(rows, (c, d), ((c, uc), (d, ud)), circle)
    assert len(pieces) == 2
    black = next(x for x in pieces if (0, uc) in x)
    white = next(x for x in pieces if (1, rows[c][uc]) in x)
    assert black != white
    assert (0, ud) in black
    assert (1, rows[d][ud]) in white
    return circle, black, white


def lift(vertices, offset):
    return frozenset((shore, i + offset) for shore, i in vertices)


def native(rows, opened=()):
    n = len(rows[0])
    assert all(sorted(row) == list(range(n)) for row in rows)
    t = regina.Triangulation3()
    for _ in range(2 * n):
        t.newTetrahedron()
    opened = set(opened)
    for c, row in enumerate(rows):
        for u, v in enumerate(row):
            if (c, u) not in opened:
                t.tetrahedron(2 * u).join(
                    c, t.tetrahedron(2 * v + 1), regina.Perm4())
    assert t.isValid() and t.isOrientable() and t.isConnected()
    if opened:
        assert t.countBoundaryTriangles() == 4
        assert t.countBoundaryComponents() == 1 and t.isBall()
    else:
        assert t.isClosed() and t.isSphere()
    return t


def four_edge_connected(rows):
    # An even cut has no bridge; any two-edge cut in this bipartite
    # matching model is monochromatic by the shore-balance equations.
    return all(len(components(rows, omitted=((c, u), (c, v)))) == 1
               for c in range(4)
               for u, v in combinations(range(len(rows[0])), 2))


def check(name, a, b, colours, cuts_a, cuts_b):
    c, d = colours
    na, nb = len(a[0]), len(b[0])
    ta, tb = native(a), native(b)
    ac, ab, aw = cut_cycle_paths(a, c, d, *cuts_a)
    bc, bb, bw = cut_cycle_paths(b, c, d, *cuts_b)
    # Native slit geometry: each input opened at its two selected faces
    # is a ball with precisely the four exposed triangle occurrences.
    native(a, zip(colours, cuts_a))
    native(b, zip(colours, cuts_b))
    before = disjoint(a, b)
    after = [row[:] for row in before]
    for colour, ua, ub in zip(colours, cuts_a, cuts_b):
        ub += na
        after[colour][ua], after[colour][ub] = (
            after[colour][ub], after[colour][ua])

    counts = {}
    for palette in combinations(range(4), 2):
        old = components(before, palette)
        expected = set(old)
        selected = set(palette) & {c, d}
        if len(selected) == 2:
            expected.remove(ac)
            expected.remove(lift(bc, na))
            expected.add(ab | lift(bw, na))
            expected.add(aw | lift(bb, na))
        elif len(selected) == 1:
            colour = next(iter(selected))
            j = colours.index(colour)
            ca = next(x for x in old if (0, cuts_a[j]) in x)
            cb = next(x for x in old if (0, na + cuts_b[j]) in x)
            assert ca != cb
            expected.remove(ca)
            expected.remove(cb)
            expected.add(ca | cb)
        actual = components(after, palette)
        assert actual == expected, (name, palette, actual, expected)
        counts["".join(map(str, palette))] = [len(old), len(actual)]

    # Find the seam from the old shore partition, not from saved cut names.
    side_a = frozenset((s, i) for s in (0, 1) for i in range(na))
    side_b = frozenset((s, na + i) for s in (0, 1) for i in range(nb))
    crossing = [(colour, u[1], v[1])
                for colour, u, v in edges(after)
                if (u in side_a) != (v in side_a)]
    assert len(crossing) == 4
    assert Counter(x[0] for x in crossing) == Counter({c: 2, d: 2})
    assert components(after, omitted=((x[0], x[1]) for x in crossing)) == {
        side_a, side_b}

    # Directly pair the exposed same-colour endpoints inside each shore.
    restored = [row[:] for row in after]
    for colour in colours:
        pair = [x for x in crossing if x[0] == colour]
        ua = next(u for _, u, _ in pair if u < na)
        ub = next(u for _, u, _ in pair if u >= na)
        wa = next(v for _, _, v in pair if v < na)
        wb = next(v for _, _, v in pair if v >= na)
        restored[colour][ua] = wa
        restored[colour][ub] = wb
    assert restored == before
    assert components(restored) == {side_a, side_b}
    out = native(after)
    assert out.size() == ta.size() + tb.size()
    assert four_edge_connected(a) and four_edge_connected(b)
    # This property is checked for the fixtures, not used as an extra
    # premise of the general disk-sum theorem.
    out_four = four_edge_connected(after)
    return dict(name=name, colours=colours,
                input_tetrahedra=[ta.size(), tb.size()],
                selected_cycle_lengths=[len(ac), len(bc)],
                inherited_path_lengths=[[len(ab), len(aw)],
                                        [len(bb), len(bw)]],
                cycle_counts=counts, output_tetrahedra=out.size(),
                sphere=True, seam_edges=4, exact_cap_recovery=True,
                both_slit_inputs_are_four_facet_balls=True,
                output_four_edge_connected=out_four)


def main():
    fixtures = [
        ("remote-long-cycles", cycle_sphere(11),
         cycle_sphere(13, (0, 3), -1), (0, 2), (0, 5), (3, 10)),
        ("different-colours-remote", cycle_sphere(17, (0, 2)),
         cycle_sphere(19, (0, 3), -1), (0, 1), (2, 11), (5, 15)),
        ("shared-black-endpoints", cycle_sphere(5), cycle_sphere(7),
         (0, 2), (1, 1), (2, 2)),
        ("shared-white-endpoints", cycle_sphere(5), cycle_sphere(7),
         (0, 2), (1, 0), (2, 1)),
        ("long-cycle-and-cross-polytope", cycle_sphere(9),
         cross_polytope(), (0, 2), (0, 4), (0, 2)),
    ]
    results = [check(*fixture) for fixture in fixtures]
    print(json.dumps(dict(all_checks_passed=True, fixtures=results), indent=2))


if __name__ == "__main__":
    main()
