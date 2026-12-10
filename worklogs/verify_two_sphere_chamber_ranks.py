#!/usr/bin/env python3
"""Independently compare two tests for a prescribed sphere-circle matching.

Dependencies: Python standard library only.  No files are written.

The direct test is Avvakumov's unlinked-boundary criterion: boundaries of
distinct same-coloured regions of the first sphere must be unlinked on
the second sphere.  It is implemented using parity along the second tree,
without building any chamber graph.
Source: https://arxiv.org/abs/1210.7361, Theorem 2.

The independent test builds the four bipartite chamber graphs.  It asks
whether their total number of connected components is n + 3.  Binary
matrix ranks provide a third check of each chamber's total cycle rank.
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import combinations, permutations
from math import factorial
from time import perf_counter


@dataclass(frozen=True)
class Tree:
    edges: tuple[tuple[int, int], ...]
    neighbours: tuple[tuple[tuple[int, int], ...], ...]
    colours: tuple[int, ...]
    incidence: tuple[int, ...]


def make_tree(edges: tuple[tuple[int, int], ...]) -> Tree:
    neighbours: list[list[tuple[int, int]]] = [[] for _ in range(len(edges) + 1)]
    incidence = [0] * len(neighbours)
    for edge_index, (first, second) in enumerate(edges):
        neighbours[first].append((second, edge_index))
        neighbours[second].append((first, edge_index))
        incidence[first] |= 1 << edge_index
        incidence[second] |= 1 << edge_index
    colours = [-1] * len(neighbours)
    colours[0] = 0
    stack = [0]
    while stack:
        vertex = stack.pop()
        for other, _ in neighbours[vertex]:
            if colours[other] == -1:
                colours[other] = 1 - colours[vertex]
                stack.append(other)
    assert -1 not in colours
    return Tree(
        edges,
        tuple(tuple(row) for row in neighbours),
        tuple(colours),
        tuple(incidence),
    )


def canonical_tree_code(tree: Tree) -> str:
    def rooted_code(vertex: int, parent: int) -> str:
        children = sorted(
            rooted_code(other, vertex)
            for other, _ in tree.neighbours[vertex]
            if other != parent
        )
        return "(" + "".join(children) + ")"

    return min(rooted_code(root, -1) for root in range(len(tree.neighbours)))


def tree_shapes(max_edges: int) -> list[list[Tree]]:
    levels = [[make_tree(())]]
    for edge_count in range(1, max_edges + 1):
        representatives: dict[str, Tree] = {}
        for previous in levels[-1]:
            for attachment in range(edge_count):
                candidate = make_tree(previous.edges + ((attachment, edge_count),))
                representatives.setdefault(canonical_tree_code(candidate), candidate)
        levels.append([representatives[code] for code in sorted(representatives)])
    return levels


def parity_regions(tree: Tree, selected_edges: int) -> list[int]:
    """Colour the complementary regions after cutting on selected circles."""
    values = [-1] * len(tree.neighbours)
    values[0] = 0
    stack = [0]
    while stack:
        vertex = stack.pop()
        for other, edge_index in tree.neighbours[vertex]:
            if values[other] == -1:
                values[other] = values[vertex] ^ ((selected_edges >> edge_index) & 1)
                stack.append(other)
    return values


def is_on_one_side(tree: Tree, first: int, second: int) -> bool:
    assert first & second == 0
    values = parity_regions(tree, second)
    occupied_sides = {
        values[edge[0]]
        for edge_index, edge in enumerate(tree.edges)
        if (first >> edge_index) & 1
    }
    return len(occupied_sides) <= 1


def direct_avvakumov_test(first: Tree, second: Tree) -> bool:
    for colour in (0, 1):
        vertices = [
            vertex for vertex, value in enumerate(first.colours) if value == colour
        ]
        for left, right in combinations(vertices, 2):
            boundary_left = first.incidence[left]
            boundary_right = first.incidence[right]
            if not is_on_one_side(second, boundary_left, boundary_right):
                return False
            if not is_on_one_side(second, boundary_right, boundary_left):
                return False
    return True


def binary_rank(rows: list[int]) -> int:
    pivots: dict[int, int] = {}
    for row in rows:
        while row:
            leading = row.bit_length() - 1
            if leading in pivots:
                row ^= pivots[leading]
            else:
                pivots[leading] = row
                break
    return len(pivots)


def chamber_cycle_ranks(first: Tree, second: Tree) -> list[int]:
    edge_count = len(first.edges)
    ranks: list[int] = []
    for first_colour in (0, 1):
        for second_colour in (0, 1):
            vertices = [
                (0, vertex)
                for vertex, colour in enumerate(first.colours)
                if colour == first_colour
            ] + [
                (1, vertex)
                for vertex, colour in enumerate(second.colours)
                if colour == second_colour
            ]
            indices = {vertex: index for index, vertex in enumerate(vertices)}
            parent = list(range(len(vertices)))

            def find(vertex: int) -> int:
                while parent[vertex] != vertex:
                    parent[vertex] = parent[parent[vertex]]
                    vertex = parent[vertex]
                return vertex

            chamber_edges = []
            for first_edge, second_edge in zip(first.edges, second.edges):
                first_end = next(
                    vertex
                    for vertex in first_edge
                    if first.colours[vertex] == first_colour
                )
                second_end = next(
                    vertex
                    for vertex in second_edge
                    if second.colours[vertex] == second_colour
                )
                left = indices[(0, first_end)]
                right = indices[(1, second_end)]
                parent[find(left)] = find(right)
                chamber_edges.append((left, right))
            vertex_counts = Counter(find(vertex) for vertex in range(len(vertices)))
            edge_counts = Counter(find(left) for left, _ in chamber_edges)
            local_ranks = [
                edge_counts[root] - count + 1 for root, count in vertex_counts.items()
            ]
            assert all(rank >= 0 for rank in local_ranks)
            rows = [
                (first if side == 0 else second).incidence[vertex]
                for side, vertex in vertices
            ]
            assert sum(local_ranks) == edge_count - binary_rank(rows)
            ranks.extend(local_ranks)
    assert sum(ranks) == len(ranks) - 4
    assert sum(ranks) <= edge_count - 1
    return sorted(ranks)


def check_pair(first: Tree, second: Tree) -> tuple[bool, list[int]]:
    direct = direct_avvakumov_test(first, second)
    assert direct == direct_avvakumov_test(second, first), "Asymmetric direct test"
    ranks = chamber_cycle_ranks(first, second)
    by_components = len(ranks) == len(first.edges) + 3
    assert direct == by_components, (first.edges, second.edges, ranks)
    return direct, ranks


def comb(m: int) -> Tree:
    backbone_vertices = 2 * m + 2
    edges = tuple((vertex, vertex + 1) for vertex in range(backbone_vertices - 1))
    edges += tuple(
        (vertex, backbone_vertices + vertex) for vertex in range(backbone_vertices)
    )
    return make_tree(edges)


def check_comb_family(m: int) -> tuple[int, int, list[int]]:
    first = comb(m)
    leaf_offset = 2 * m + 1
    odd_interior = tuple(range(1, 2 * m, 2))
    even_interior = tuple(range(2, 2 * m + 1, 2))
    expected = sorted([0] * (2 * m + 2) + [1] * (2 * m + 2) + [m, m])
    total = 0
    one_sided = 0
    for odd_targets in permutations(even_interior):
        for even_targets in permutations(odd_interior):
            correspondence = list(range(len(first.edges)))
            for source, target in zip(odd_interior, odd_targets):
                correspondence[leaf_offset + source] = leaf_offset + target
            for source, target in zip(even_interior, even_targets):
                correspondence[leaf_offset + source] = leaf_offset + target
            second = make_tree(tuple(first.edges[index] for index in correspondence))
            realizable, ranks = check_pair(first, second)
            assert realizable and ranks == expected, (m, correspondence, ranks)
            total += 1
            one_sided += even_targets == odd_interior
    assert total == factorial(m) ** 2 and one_sided == factorial(m)
    return total, one_sided, expected


def star_of_arms(arm_count: int) -> Tree:
    """Each arm is centre--x--y--z--w, with extra leaves at x and y."""
    edges = []
    for arm in range(arm_count):
        x, y, z, w, x_leaf, y_leaf = range(6 * arm + 1, 6 * arm + 7)
        edges.extend(
            ((0, x), (x, y), (y, z), (z, w), (x, x_leaf), (y, y_leaf))
        )
    return make_tree(tuple(edges))


def check_star_arm_family(arm_count: int) -> tuple[int, list[int]]:
    first = star_of_arms(arm_count)
    expected = sorted(
        [0] * (3 * arm_count)
        + [1] * (3 * arm_count)
        + [arm_count - 1, arm_count, arm_count]
    )
    total = 0
    for x_targets in permutations(range(arm_count)):
        for y_targets in permutations(range(arm_count)):
            correspondence = list(range(len(first.edges)))
            for arm in range(arm_count):
                correspondence[6 * arm + 4] = 6 * x_targets[arm] + 5
                correspondence[6 * arm + 5] = 6 * y_targets[arm] + 4
            second = make_tree(tuple(first.edges[index] for index in correspondence))
            realizable, ranks = check_pair(first, second)
            assert realizable and ranks == expected, (
                arm_count,
                x_targets,
                y_targets,
                ranks,
            )
            total += 1
    assert total == factorial(arm_count) ** 2
    return total, expected


def assert_apex_pseudoforest_chambers(first: Tree, second: Tree) -> None:
    """Certify abstract planarity, without asserting compatible port charts.

    A pseudoforest is outerplanar.  Adding one universal vertex to an
    outerplanar graph is planar; parallel edges can be drawn alongside
    their originals.  Thus the condition checked here suffices.
    """
    for first_colour in (0, 1):
        for second_colour in (0, 1):
            neighbours: dict[tuple[int, int], list[tuple[int, int]]] = {}
            for first_edge, second_edge in zip(first.edges, second.edges):
                left = (
                    0,
                    next(v for v in first_edge if first.colours[v] == first_colour),
                )
                right = (
                    1,
                    next(v for v in second_edge if second.colours[v] == second_colour),
                )
                neighbours.setdefault(left, []).append(right)
                neighbours.setdefault(right, []).append(left)
            remaining = set(neighbours)
            while remaining:
                start = next(iter(remaining))
                component = {start}
                stack = [start]
                while stack:
                    for other in neighbours[stack.pop()]:
                        if other not in component:
                            component.add(other)
                            stack.append(other)
                remaining.difference_update(component)
                certified = False
                for hub in component:
                    unvisited = component - {hub}
                    valid_hub = True
                    while unvisited:
                        start = unvisited.pop()
                        stack = [start]
                        vertex_count = 0
                        degree_sum = 0
                        while stack:
                            vertex = stack.pop()
                            vertex_count += 1
                            for other in neighbours[vertex]:
                                if other == hub:
                                    continue
                                degree_sum += 1
                                if other in unvisited:
                                    unvisited.remove(other)
                                    stack.append(other)
                        assert degree_sum % 2 == 0
                        if degree_sum // 2 > vertex_count:
                            valid_hub = False
                            break
                    if valid_hub:
                        certified = True
                        break
                assert certified, (first_colour, second_colour, component)


def perfect_matchings(sites: tuple[int, ...]):
    if not sites:
        yield ()
        return
    first = sites[0]
    for partner in sites[1:]:
        rest = tuple(site for site in sites[1:] if site != partner)
        for pairs in perfect_matchings(rest):
            yield ((first, partner),) + pairs


def full_cycles(size: int):
    for tail in permutations(range(1, size)):
        order = (0,) + tail
        cycle = [0] * size
        for first, second in zip(order, order[1:] + order[:1]):
            cycle[first] = second
        yield tuple(cycle)


def refined_arm_pair(sigma: tuple[int, ...], pairs: tuple[tuple[int, int], ...]):
    arm_count = len(sigma)
    block_count = len(pairs)
    assert 2 * block_count == arm_count
    tau = [0] * arm_count
    block_of = {}
    for block, (first, second) in enumerate(pairs):
        tau[first] = second
        tau[second] = first
        block_of[first] = block
        block_of[second] = block

    # Blocks q_0,...,q_(c-1), connector middles r_0,...,r_(c-2), then arms.
    first_edges = []
    first_arm_vertex = 2 * block_count - 1
    for arm in range(arm_count):
        start = first_arm_vertex + 6 * arm
        x, y, z, w, x_leaf, y_leaf = range(start, start + 6)
        first_edges.extend(
            ((block_of[arm], x), (x, y), (y, z), (z, w), (x, x_leaf), (y, y_leaf))
        )
    second_edges = list(star_of_arms(arm_count).edges)
    for connector in range(block_count - 1):
        middle = block_count + connector
        first_edges.extend(((connector, middle), (middle, connector + 1)))
        leaf = 6 * arm_count + 1 + 2 * connector
        second_edges.extend(((0, leaf), (0, leaf + 1)))

    correspondence = list(range(len(first_edges)))
    for arm in range(arm_count):
        correspondence[6 * arm + 4] = 6 * sigma[arm] + 5
        correspondence[6 * arm + 5] = 6 * tau[arm] + 4
    first = make_tree(tuple(first_edges))
    second = make_tree(tuple(second_edges[index] for index in correspondence))
    assert max(map(len, first.neighbours)) <= 4
    assert len(second.neighbours[0]) == 2 * arm_count - 2
    assert max(map(len, second.neighbours[1:])) <= 3
    return first, second


def check_refined_arm_family(arm_count: int) -> tuple[int, list[int]]:
    assert arm_count >= 2 and arm_count % 2 == 0
    block_count = arm_count // 2
    expected = sorted(
        [0] * (3 * arm_count + block_count - 1)
        + [1] * (3 * arm_count)
        + [2] * block_count
        + [arm_count + block_count - 2, arm_count + block_count - 1]
    )
    total = 0
    for sigma in full_cycles(arm_count):
        for pairs in perfect_matchings(tuple(range(arm_count))):
            first, second = refined_arm_pair(sigma, pairs)
            realizable, ranks = check_pair(first, second)
            assert realizable and ranks == expected, (sigma, pairs, ranks)
            assert_apex_pseudoforest_chambers(first, second)
            total += 1
    matching_count = factorial(arm_count) // (2**block_count * factorial(block_count))
    assert total == factorial(arm_count - 1) * matching_count
    return total, expected


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-edges", type=int, default=5)
    parser.add_argument("--max-comb-m", type=int, default=4)
    parser.add_argument("--max-star-arms", type=int, default=4)
    parser.add_argument("--max-refined-arms", type=int, default=4)
    args = parser.parse_args()
    assert args.max_edges >= 1 and args.max_comb_m >= 1 and args.max_star_arms >= 1
    started = perf_counter()
    total_cases = 0
    total_realizable = 0
    for edge_count, shapes in enumerate(tree_shapes(args.max_edges)):
        if edge_count == 0:
            continue
        cases = 0
        realizable_count = 0
        for first in shapes:
            for second_shape in shapes:
                for correspondence in permutations(range(edge_count)):
                    second = make_tree(
                        tuple(second_shape.edges[index] for index in correspondence)
                    )
                    realizable, _ = check_pair(first, second)
                    cases += 1
                    realizable_count += realizable
        assert cases == len(shapes) ** 2 * factorial(edge_count)
        total_cases += cases
        total_realizable += realizable_count
        print(
            f"edges={edge_count}: shapes={len(shapes)}, "
            f"bijections={cases}, realizable={realizable_count}"
        )
    for m in range(1, args.max_comb_m + 1):
        total, one_sided, ranks = check_comb_family(m)
        print(
            f"comb m={m}, edges={4 * m + 3}: two-sided={total}, "
            f"one-sided={one_sided}, cycle-rank profile={dict(Counter(ranks))}"
        )
    for arm_count in range(1, args.max_star_arms + 1):
        cases, ranks = check_star_arm_family(arm_count)
        print(
            f"star arms={arm_count}, edges={6 * arm_count}: bijections={cases}, "
            f"cycle-rank profile={dict(Counter(ranks))}"
        )
    for arm_count in range(2, args.max_refined_arms + 1, 2):
        cases, ranks = check_refined_arm_family(arm_count)
        print(
            f"refined arms={arm_count}, edges={7 * arm_count - 2}: "
            f"bijections={cases}, all chambers abstractly planar, "
            f"cycle-rank profile={dict(Counter(ranks))}"
        )
    print(
        f"PASS: {total_cases} exhaustive tree bijections "
        f"({total_realizable} realizable); "
        f"all independent tests agree; {perf_counter() - started:.3f}s"
    )


if __name__ == "__main__":
    main()
