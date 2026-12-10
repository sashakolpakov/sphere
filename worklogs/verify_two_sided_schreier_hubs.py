#!/usr/bin/env python3
"""Check the four-edge-arm, two-sided Schreier hub construction.

For pi in S_m, the old incidence graph has the three physical edges
q_i--r_i, q_i--r_(i+1), q_i--r_pi(i).  Parallel edges are retained.
The two registered trees have 16m-4 edges and maximum degree seven.

The anonymous inverse uses only the two trees and their edge bijection;
it receives no arm, hub, vertex, or edge labels from the constructor.
For m >= 2 it recovers pi from an ordered pair.  Swapping the trees
recovers reversal * pi^{-1} * reversal, so an unordered record has at
most two source permutations.  The m=1 table is checked separately.

These are finite checks of the stated formulas, not a proof of the
all-size theorem or a new tetrahedron bound.  The direct checkerboard
and independent chamber tests are imported from the existing verifier.
Only the Python standard library is needed.  No files are written.
"""

from __future__ import annotations

import argparse
from collections import Counter
from itertools import permutations
import random
from time import perf_counter

from verify_two_sphere_chamber_ranks import Tree, check_pair, make_tree


def construct(pi: tuple[int, ...]) -> tuple[Tree, Tree]:
    """Return literal matched edge tables; equal positions are paired."""
    m = len(pi)
    assert m >= 1 and sorted(pi) == list(range(m))
    names: list[dict[tuple, int]] = [{}, {}]

    def vertex(side: int, name: tuple) -> int:
        return names[side].setdefault(name, len(names[side]))

    def hub(side: int, index: int) -> int:
        return vertex(side, ("hub", index))

    def arm(side: int, edge: int, role: str) -> int:
        return vertex(side, ("arm", edge, role))

    targets = [(i, (i + 1) % m, pi[i]) for i in range(m)]
    # Edge occurrence 3*i+c has colour c.  Each hub rotates its three
    # occurrences in colour order, even when endpoints coincide.
    tau = {3 * i + c: 3 * i + (c + 1) % 3
           for i in range(m) for c in range(3)}
    sigma: dict[int, int] = {}
    for j in range(m):
        incident = [3 * i + c for c in range(3) for i in range(m)
                    if targets[i][c] == j]
        assert len(incident) == 3
        sigma.update({incident[c]: incident[(c + 1) % 3]
                      for c in range(3)})

    edges: list[list[tuple[int, int]]] = [[], []]
    for i in range(m):
        for colour in range(3):
            e, j = 3 * i + colour, targets[i][colour]
            edges[0].extend([
                (hub(0, i), arm(0, e, "x")),
                (arm(0, e, "x"), arm(0, e, "y")),
                (arm(0, e, "x"), arm(0, e, "x_leaf")),
                (arm(0, e, "y"), arm(0, e, "y_leaf")),
            ])
            edges[1].extend([
                (hub(1, j), arm(1, e, "x")),
                (arm(1, e, "x"), arm(1, e, "y")),
                (arm(1, sigma[e], "y"), arm(1, sigma[e], "y_leaf")),
                (arm(1, tau[e], "x"), arm(1, tau[e], "x_leaf")),
            ])

    for i in range(m - 1):
        midpoint = vertex(0, ("midpoint", i))
        edges[0].extend([(hub(0, i), midpoint),
                         (midpoint, hub(0, i + 1))])
        edges[1].extend([(hub(1, i + 1), vertex(1, ("leaf", i, end)))
                         for end in (0, 1)])
    for i in range(m - 1):
        midpoint = vertex(1, ("midpoint", i))
        edges[1].extend([(hub(1, i), midpoint),
                         (midpoint, hub(1, i + 1))])
        edges[0].extend([(hub(0, i), vertex(0, ("leaf", i, end)))
                         for end in (0, 1)])

    assert len(edges[0]) == len(edges[1]) == 16 * m - 4
    for side in (0, 1):
        assert len(names[side]) == len(edges[side]) + 1
    return make_tree(tuple(edges[0])), make_tree(tuple(edges[1]))


def hub_path(tree: Tree, start_degree: int) -> list[int]:
    """Find and orient the path intrinsically; applies when m >= 2."""
    degree = [len(row) for row in tree.neighbours]
    hubs = {v for v, d in enumerate(degree) if d >= 4}
    adjacency = {v: [] for v in hubs}
    for neighbours in tree.neighbours:
        if len(neighbours) == 2:
            left, right = (entry[0] for entry in neighbours)
            if left in hubs and right in hubs:
                adjacency[left].append(right)
                adjacency[right].append(left)
    starts = [v for v in hubs if degree[v] == start_degree]
    assert len(starts) == 1
    path, previous = [starts[0]], None
    while True:
        following = [v for v in adjacency[path[-1]] if v != previous]
        assert len(following) <= 1
        if not following:
            break
        previous = path[-1]
        assert following[0] not in path
        path.append(following[0])
    assert set(path) == hubs and len(path) >= 2
    assert [degree[v] for v in path] == (
        [start_degree] + [7] * (len(path) - 2) + [10 - start_degree]
    )
    return path


def decode(first: Tree, second: Tree) -> tuple[int, ...]:
    """Recover pi from the anonymous ordered edge-matched tree pair."""
    left = {v: i for i, v in enumerate(hub_path(first, 6))}
    right = {v: i for i, v in enumerate(hub_path(second, 4))}
    m = len(left)
    assert len(right) == m and len(first.edges) == len(second.edges) == 16 * m - 4

    def spoke(tree: Tree, edge: tuple[int, int], hubs: dict[int, int]):
        for u, v in (edge, edge[::-1]):
            if u in hubs and len(tree.neighbours[v]) == 3:
                return hubs[u]
        return None

    rows = [Counter() for _ in range(m)]
    central_edges = Counter()
    for first_edge, second_edge in zip(first.edges, second.edges):
        first_hub = next((left[v] for v in first_edge if v in left), None)
        second_hub = next((right[v] for v in second_edge if v in right), None)
        if first_hub is not None and second_hub is not None:
            central_edges[first_hub, second_hub] += 1
        i = spoke(first, first_edge, left)
        j = spoke(second, second_edge, right)
        assert (i is None) == (j is None)
        if i is not None:
            rows[i][j] += 1
    result = []
    for i, row in enumerate(rows):
        assert sum(row.values()) == 3
        row[i] -= 1
        row[(i + 1) % m] -= 1
        assert all(count >= 0 for count in row.values())
        remainder = list((+row).elements())
        assert len(remainder) == 1
        result.append(remainder[0])
    assert sorted(result) == list(range(m))
    expected_edges = Counter()
    for i, target in enumerate(result):
        expected_edges[i, i] += 1
        expected_edges[i, (i + 1) % m] += 1
        expected_edges[i, target] += 1
    for i in range(m - 1):
        expected_edges[i, i] += 1
        expected_edges[i + 1, i + 1] += 1
        expected_edges[i, i + 1] += 2
    assert central_edges == expected_edges
    return tuple(result)


def swapped_permutation(pi: tuple[int, ...]) -> tuple[int, ...]:
    inverse = [0] * len(pi)
    for i, j in enumerate(pi):
        inverse[j] = i
    m = len(pi)
    return tuple(m - 1 - inverse[m - 1 - i] for i in range(m))


def relabel_pair(first: Tree, second: Tree, rng: random.Random) -> tuple[Tree, Tree]:
    """Independently rename vertices; reorder matched edges together."""
    edge_order = list(range(len(first.edges)))
    rng.shuffle(edge_order)
    result = []
    for tree in (first, second):
        names = list(range(len(tree.neighbours)))
        rng.shuffle(names)
        edges = []
        for e in edge_order:
            u, v = (names[x] for x in tree.edges[e])
            edges.append((u, v) if rng.randrange(2) else (v, u))
        result.append(make_tree(tuple(edges)))
    return result[0], result[1]


def check_case(pi: tuple[int, ...], rng: random.Random) -> None:
    m = len(pi)
    first, second = construct(pi)
    assert max(map(len, first.neighbours + second.neighbours)) <= 7
    successful, ranks = check_pair(first, second)
    assert successful
    expected = Counter({0: 11 * m - 2, 1: 3 * m, 3: 2, 4: 2 * m - 2})
    expected[5 * m - 3] += 1
    assert Counter(ranks) == +expected
    assert sum(ranks) == 16 * m - 5 and len(ranks) == 16 * m - 1
    if m >= 2:
        assert decode(first, second) == pi
        renamed_first, renamed_second = relabel_pair(first, second, rng)
        assert decode(renamed_first, renamed_second) == pi
        assert decode(renamed_second, renamed_first) == swapped_permutation(pi)
        assert swapped_permutation(swapped_permutation(pi)) == pi


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exhaustive-through", type=int, default=4)
    parser.add_argument("--random-through", type=int, default=6)
    parser.add_argument("--samples", type=int, default=8)
    parser.add_argument("--seed", type=int, default=461)
    args = parser.parse_args()
    assert 1 <= args.exhaustive_through <= args.random_through
    assert args.samples >= 1
    rng = random.Random(args.seed)
    started, total = perf_counter(), 0
    for m in range(1, args.random_through + 1):
        if m <= args.exhaustive_through:
            cases = permutations(range(m))
            description = "exhaustive"
        else:
            # Include both coincidence extremes as well as seeded inputs.
            cases = [tuple(range(m)), tuple((i + 1) % m for i in range(m))]
            cases += [tuple(rng.sample(range(m), m)) for _ in range(args.samples)]
            description = "identity, successor, seeded"
        count = 0
        for pi in cases:
            check_case(tuple(pi), rng)
            count += 1
        total += count
        print(f"m={m}: {count} cases ({description}); edges={16*m-4}", flush=True)
    print(f"PASS: {total} tables; direct realizability, exact ranks, anonymous "
          f"inverse, independent relabellings and sphere swaps; "
          f"{perf_counter()-started:.3f}s")


if __name__ == "__main__":
    main()
