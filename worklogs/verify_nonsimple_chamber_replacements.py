"""Check both crossing witnesses and count the sign-split single-double donors.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_nonsimple_chamber_replacements.py
PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_nonsimple_chamber_replacements.py --through 6
"""

import argparse
from itertools import combinations, permutations, product

from verify_nested_chamber_replacement import (
    candidate,
    canonical,
    four_edge_connected,
    graph,
    native,
    replace_slot,
    traversal,
)
from verify_rigid_chamber_replacements import (
    atom,
    count,
    cycles,
    relative,
    triangulation,
)


def doubled_pairs(row):
    return [pair for pair in combinations(range(4), 2) if row[pair[0]] == row[pair[1]]]


def allowed(row, black_heavy):
    pairs = doubled_pairs(row)
    return not pairs or (len(pairs) == 1 and (0 in pairs[0]) == black_heavy)


def pointed(g, cap):
    return g, cap, traversal(g, cap)[1:]


def graft(g, slot, donor):
    appended = replace_slot(g, slot, donor)
    return dict(zip(donor[2], appended, strict=True))


def catalogue(rows):
    patterns = {}
    for ordered in permutations(rows):
        g = graph(ordered)
        for cap, row in g.items():
            if len(doubled_pairs(row)) == 1:
                patterns[canonical(g, cap)] = pointed(g, cap)
    return list(patterns.values())


def exposed(g, root, patterns):
    black = {root: True}
    for v in traversal(g, root):
        for w in g[v]:
            if w not in black:
                black[w] = not black[v]
            assert black[w] != black[v]
    matches = {}
    for pattern in patterns:
        donor, cap, _ = pattern
        for seed in g:
            if seed == root:
                continue
            match = candidate(g, root, pattern, seed)
            if match is not None:
                image, _ = match
                support = frozenset(image.values())
                assert support not in matches
                matches[support] = allowed(donor[cap], black[seed])
    accepted = [s for s, keep in matches.items() if keep]
    assert all(a.isdisjoint(b) for a, b in combinations(accepted, 2))
    return matches


def witnesses():
    ident = tuple(range(4))
    rows = (ident, ident, (1, 0, 3, 2), (2, 3, 0, 1))
    base = graph(rows)
    native(base)
    assert four_edge_connected(base)
    # Removing any set of three chambers tests all nontrivial odd cuts on 8.
    for shore in combinations(base, 3):
        assert sum(w not in shore for v in shore for w in base[v]) != 4
    patterns = catalogue(rows)
    cap = 0
    double_neighbour = base[cap][0]
    shared_interior = set(base) - {cap, double_neighbour}

    # Complementary signatures produce two pieces sharing one chamber.
    same = dict(base)
    other = graph((rows[2], rows[3], rows[0], rows[1]))
    placed = graft(same, double_neighbour, pointed(other, cap))
    shared = placed[other[cap][2]]
    left = frozenset(shared_interior | {shared})
    right = frozenset(placed.values())
    matches = exposed(same, cap, patterns)
    assert left & right == {shared} and {left, right} <= matches.keys()
    assert matches[left] != matches[right]
    assert four_edge_connected(same)
    native(same)

    # Equal signatures at opposite endpoints produce two pieces differing
    # by exactly one chamber in each direction. The root lies in the strip.
    opposite = dict(base)
    strip = graph(((0, 1), (0, 1), (1, 0), (1, 0)))
    placed = graft(opposite, double_neighbour, pointed(strip, 0))
    left = frozenset(shared_interior | {cap})
    right = frozenset(shared_interior | {placed[strip[0][2]]})
    matches = exposed(opposite, placed[1], patterns)
    assert left & right == shared_interior and {left, right} <= matches.keys()
    assert matches[left] != matches[right]
    assert four_edge_connected(opposite)
    native(opposite)
    print(
        "Both crossing witnesses are sphere atoms; the sign filter separates their supports."
    )


def trace_two_grafts():
    """First commuting correction for unrestricted black-heavy donor caps."""
    n = 4
    ident = tuple(range(n))
    perms = list(permutations(range(n)))
    seen = set()
    donors = []
    for triple in product(perms, repeat=3):
        rows = (ident, *triple)
        if any(len(cycles(relative(a, b))) == 1 for a, b in combinations(rows, 2)):
            continue
        if not atom(rows):
            continue
        g = graph(rows)
        # A disconnected graph is not a pointed atom.
        queue = [0]
        reached = {0}
        for u in queue:
            for v in g[u]:
                if v not in reached:
                    reached.add(v)
                    queue.append(v)
        if len(reached) != 2 * n:
            continue
        key = canonical(g, 0)
        if key in seen:
            continue
        seen.add(key)
        if any(
            sum(w not in shore for v in shore for w in g[v]) == 4
            for shore in combinations(g, 3)
        ):
            continue
        mesh = triangulation(rows)
        if mesh.isValid() and mesh.isClosed() and mesh.isSphere():
            donors.append(pointed(g, 0))
    assert len(donors) == 38
    histogram = {}
    for g, cap, _ in donors:
        pairs = doubled_pairs(g[cap])
        assert len(pairs) <= 1
        name = tuple(pairs)
        histogram[name] = histogram.get(name, 0) + 1
    assert histogram[()] == 8
    assert all(histogram[(u,)] == 5 for u in combinations(range(4), 2))

    root = 0
    core = graph(((0, 1), (0, 1), (1, 0), (1, 0)))
    results = set()
    for first in donors:
        partial = dict(core)
        occupants = graft(partial, 1, first)
        # A black-heavy graft reverses the donor convention: the old white
        # donor vertices, including the persistent marker, are now black.
        sites = [occupants[v] for v in range(n, 2 * n)]
        for site in sites:
            for second in donors:
                final = dict(partial)
                graft(final, site, second)
                results.add(canonical(final, root))
    expected = 4 * 38**2 - 3 * 5**2
    assert len(results) == expected == 5701
    print(
        "At one black host slot, 5,776 two-graft histories give 5,701 rooted outputs."
    )

    simple = [donor for donor in donors if not doubled_pairs(donor[0][donor[1]])]
    # The smallest rooted hosts with the indicated free site suffice. First
    # all simple donors at a black site, then all donor types at a white site.
    for white_site, expected in ((False, 1168), (True, 6613)):
        start = graph(((0,),) * 4) if white_site else core
        available = donors if white_site else simple
        results = set()
        for first in available:
            partial = dict(start)
            occupants = graft(partial, 1, first)
            for old_role, site in occupants.items():
                old_white = old_role >= n
                is_white = old_white if white_site else not old_white
                for second in donors if is_white else simple:
                    final = dict(partial)
                    graft(final, site, second)
                    results.add(canonical(final, root))
        assert len(results) == expected
        label = "white" if white_site else "black"
        print(
            f"Two asymmetric grafts at one {label} site give {expected:,} rooted outputs."
        )


def census(through):
    expected = {3: 0, 4: 23, 5: 228, 6: 5151}
    for n in range(3, through + 1):

        def port(rows, i):
            return allowed([p[i] for p in rows], True)

        rooted, _, _, _, _ = count(n, port)
        if n in expected:
            assert rooted == expected[n]
        print(f"{n} pairs: {rooted} rooted donor types for one heavy shore", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--through", type=int, default=0, help="maximum size in the exhaustive census"
    )
    parser.add_argument(
        "--trace", action="store_true", help="enumerate the first trace commutations"
    )
    args = parser.parse_args()
    witnesses()
    if args.trace:
        trace_two_grafts()
    census(args.through)
