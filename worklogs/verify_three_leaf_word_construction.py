#!/usr/bin/env python3
"""Check the three-event word construction and its finite-palette inverse.

Dependencies: the adjacent verify_two_sphere_chamber_ranks.py and Python's
standard library.  This script writes no files.
"""

from __future__ import annotations

import argparse
import random
from collections import Counter
from dataclasses import dataclass
from itertools import product
from math import factorial
from time import perf_counter

from verify_two_sphere_chamber_ranks import (
    Tree,
    canonical_tree_code,
    check_pair,
    make_tree,
)


@dataclass(frozen=True)
class Record:
    first: Tree
    second: Tree
    seed_edges: frozenset[int]
    backbone_edges: frozenset[int]
    start_stem_edges: frozenset[int]
    backbone_root: int
    clock_start: int


def make_seed(alphabet_size: int):
    edges = [(vertex, vertex + 1) for vertex in range(alphabet_size - 1)]
    backbone = frozenset(range(len(edges)))
    next_vertex = alphabet_size
    inputs = []
    for vertex in range(alphabet_size):
        parent = vertex
        if vertex % 2:
            edges.append((vertex, next_vertex))
            parent = next_vertex
            next_vertex += 1
        edges.append((parent, next_vertex))
        inputs.append(next_vertex)
        next_vertex += 1
    stem = frozenset((len(edges), len(edges) + 1))
    edges.extend(((0, next_vertex), (next_vertex, next_vertex + 1)))
    clock_start = next_vertex + 1
    assert len(edges) == 2 * alphabet_size + alphabet_size // 2 + 1
    tree = make_tree(tuple(edges))
    assert all(tree.colours[vertex] == 1 for vertex in inputs)
    assert tree.colours[clock_start] == 0
    return edges, inputs, clock_start, backbone, stem


def build_word(alphabet_size: int, word: tuple[int, ...], check_events: bool = False):
    initial, active, head, backbone, stem = make_seed(alphabet_size)
    first_edges = list(initial)
    second_edges = list(initial)
    clock_start = head
    frames = []

    def add_event(first_edge: tuple[int, int], second_edge: tuple[int, int]) -> None:
        first_edges.append(first_edge)
        second_edges.append(second_edge)
        if check_events:
            realizable, _ = check_pair(
                make_tree(tuple(first_edges)), make_tree(tuple(second_edges))
            )
            assert realizable

    for letter in word:
        assert 0 <= letter < alphabet_size
        representative = active[letter]
        first_edge_index = len(first_edges)
        # The two trees use independent vertices with these same numeric names.
        intermediate = len(first_edges) + 1
        next_head = intermediate + 1
        refreshed = intermediate + 2
        add_event((head, intermediate), (representative, intermediate))
        add_event((intermediate, next_head), (representative, next_head))
        add_event((head, refreshed), (intermediate, refreshed))
        frames.append((head, representative, next_head, refreshed, first_edge_index))
        head = next_head
        active[letter] = refreshed

    record = Record(
        make_tree(tuple(first_edges)),
        make_tree(tuple(second_edges)),
        frozenset(range(len(initial))),
        backbone,
        stem,
        0,
        clock_start,
    )
    return record, frames


def decode_word(record: Record) -> tuple[int, ...]:
    """Use only the final trees, their edge matching, and finite role marks."""
    first, second = record.first, record.second
    backbone_vertices = []
    previous = -1
    vertex = record.backbone_root
    while True:
        backbone_vertices.append(vertex)
        onward = [
            other
            for other, edge_index in second.neighbours[vertex]
            if edge_index in record.backbone_edges and other != previous
        ]
        if not onward:
            break
        assert len(onward) == 1
        previous, vertex = vertex, onward[0]

    alphabet_roots = {}
    for letter, vertex in enumerate(backbone_vertices):
        twig = [
            other
            for other, edge_index in second.neighbours[vertex]
            if edge_index in record.seed_edges
            and edge_index not in record.backbone_edges
            and edge_index not in record.start_stem_edges
        ]
        assert len(twig) == 1
        previous, current = vertex, twig[0]
        while True:
            onward = [
                other
                for other, edge_index in second.neighbours[current]
                if edge_index in record.seed_edges and other != previous
            ]
            if not onward:
                break
            assert len(onward) == 1
            previous, current = current, onward[0]
        alphabet_roots[current] = letter

    seed_vertices = {
        vertex for edge_index in record.seed_edges for vertex in second.edges[edge_index]
    }
    origin = {vertex: vertex for vertex in seed_vertices}
    stack = list(seed_vertices)
    while stack:
        vertex = stack.pop()
        for other, edge_index in second.neighbours[vertex]:
            if edge_index in record.seed_edges:
                continue
            if other in origin:
                assert origin[other] == origin[vertex]
            else:
                origin[other] = origin[vertex]
                stack.append(other)
    assert len(origin) == len(second.neighbours)

    word = []
    head = record.clock_start
    previous = -1
    while True:
        onward = [
            (other, edge_index)
            for other, edge_index in first.neighbours[head]
            if edge_index not in record.seed_edges and other != previous
        ]
        if not onward:
            break
        assert len(onward) == 2
        clock_edges = [item for item in onward if len(first.neighbours[item[0]]) == 2]
        side_edges = [item for item in onward if len(first.neighbours[item[0]]) == 1]
        assert len(clock_edges) == len(side_edges) == 1
        intermediate, edge_index = clock_edges[0]
        left, right = second.edges[edge_index]
        assert origin[left] == origin[right]
        word.append(alphabet_roots[origin[left]])
        following = [other for other, _ in first.neighbours[intermediate] if other != head]
        assert len(following) == 1
        previous, head = intermediate, following[0]
    assert 3 * len(word) == len(first.edges) - len(record.seed_edges)
    return tuple(word)


def quadrant_components(first: Tree, second: Tree, first_sign: int, second_sign: int):
    edges = {}
    neighbours = {}
    for edge_index, (first_edge, second_edge) in enumerate(zip(first.edges, second.edges)):
        left = (0, next(v for v in first_edge if first.colours[v] == first_sign))
        right = (1, next(v for v in second_edge if second.colours[v] == second_sign))
        edges[edge_index] = (left, right)
        neighbours.setdefault(left, []).append((right, edge_index))
        neighbours.setdefault(right, []).append((left, edge_index))
    remaining = set(neighbours)
    components = []
    while remaining:
        start = next(iter(remaining))
        vertices = {start}
        edge_indices = set()
        stack = [start]
        while stack:
            for other, edge_index in neighbours[stack.pop()]:
                edge_indices.add(edge_index)
                if other not in vertices:
                    vertices.add(other)
                    stack.append(other)
        remaining.difference_update(vertices)
        components.append((vertices, edge_indices))
    return edges, components


def check_structure(record: Record, frames, word_length: int) -> None:
    first, second = record.first, record.second
    assert max(map(len, first.neighbours)) <= 3
    assert max(map(len, second.neighbours)) <= 3
    assert len(first.edges) == len(record.seed_edges) + 3 * word_length
    realizable, _ = check_pair(first, second)
    assert realizable
    for first_sign in (0, 1):
        for second_sign in (0, 1):
            edges, components = quadrant_components(first, second, first_sign, second_sign)
            if (first_sign, second_sign) == (0, 1):
                assert len(components) == 1
                vertices, edge_indices = components[0]
                assert len(edge_indices) - len(vertices) + 1 == word_length
                for head, representative, next_head, refreshed, edge_index in frames:
                    assert edges[edge_index] == ((0, head), (1, representative))
                    assert edges[edge_index + 1] == ((0, next_head), (1, representative))
                    assert edges[edge_index + 2] == ((0, head), (1, refreshed))
            else:
                assert all(len(es) - len(vs) + 1 <= 2 for vs, es in components)


def relabel(record: Record, random_source: random.Random) -> Record:
    vertex_count = len(record.first.neighbours)
    first_names = list(range(vertex_count))
    second_names = list(range(vertex_count))
    edge_order = list(range(len(record.first.edges)))
    random_source.shuffle(first_names)
    random_source.shuffle(second_names)
    random_source.shuffle(edge_order)
    new_edge_index = {old: new for new, old in enumerate(edge_order)}

    def rename_tree(tree: Tree, names: list[int]) -> Tree:
        return make_tree(
            tuple(
                (names[tree.edges[index][0]], names[tree.edges[index][1]])
                for index in edge_order
            )
        )

    return Record(
        rename_tree(record.first, first_names),
        rename_tree(record.second, second_names),
        frozenset(new_edge_index[index] for index in record.seed_edges),
        frozenset(new_edge_index[index] for index in record.backbone_edges),
        frozenset(new_edge_index[index] for index in record.start_stem_edges),
        second_names[record.backbone_root],
        first_names[record.clock_start],
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-alphabet", type=int, default=4)
    parser.add_argument("--max-length", type=int, default=4)
    args = parser.parse_args()
    assert args.max_alphabet >= 1 and args.max_length >= 0
    started = perf_counter()
    random_source = random.Random(20261210)
    total = 0
    for alphabet_size in range(1, args.max_alphabet + 1):
        cases = 0
        for length in range(args.max_length + 1):
            for word in product(range(alphabet_size), repeat=length):
                record, frames = build_word(alphabet_size, word)
                check_structure(record, frames, length)
                assert decode_word(record) == word
                assert decode_word(relabel(record, random_source)) == word
                cases += 1
        total += cases
        print(
            f"alphabet={alphabet_size}, words={cases}: "
            "topology, degrees, graph and inverse PASS"
        )

    balanced_shapes = set()
    balanced_count = 0
    for word in product(range(3), repeat=6):
        if Counter(word) != {0: 2, 1: 2, 2: 2}:
            continue
        record, frames = build_word(3, word)
        check_structure(record, frames, len(word))
        assert decode_word(relabel(record, random_source)) == word
        balanced_shapes.add(
            (canonical_tree_code(record.first), canonical_tree_code(record.second))
        )
        balanced_count += 1
    assert balanced_count == factorial(6) // factorial(2) ** 3 == 90
    assert len(balanced_shapes) == 1
    print("balanced alphabet=3, multiplicity=2: all 90 words, one pair of tree shapes PASS")

    prefix_word = (0, 2, 0, 1, 2, 2, 0, 1)
    record, frames = build_word(3, prefix_word, check_events=True)
    check_structure(record, frames, len(prefix_word))
    assert decode_word(record) == prefix_word
    print("all 24 intermediate matched-leaf events on a repeated word PASS")

    long_word = tuple((index * index + 3 * index) % 7 for index in range(60))
    record, frames = build_word(7, long_word)
    check_structure(record, frames, len(long_word))
    assert decode_word(relabel(record, random_source)) == long_word
    print("alphabet=7, length=60: repeated-input refresh and inverse PASS")
    print(
        f"PASS: {total} exhaustive words, 90 balanced words, and repeated-word checks; "
        f"{perf_counter() - started:.3f}s"
    )


if __name__ == "__main__":
    main()
