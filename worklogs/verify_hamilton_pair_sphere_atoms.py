#!/usr/bin/env python3
"""Count rooted colour-named sphere atoms with a Hamiltonian colour pair.

Fix I=id and A=(0,...,s-1); enumerate both noncrossing B,C rows.
An atom has no physical two-edge cut.  The fast test uses invariant
cyclic intervals and is checked against literal edge deletion at small s.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
import math
from pathlib import Path
import time


def cycle_count(permutation: tuple[int, ...]) -> int:
    seen = 0
    count = 0
    for start in range(len(permutation)):
        if seen & (1 << start):
            continue
        count += 1
        current = start
        while not seen & (1 << current):
            seen |= 1 << current
            current = permutation[current]
    return count


def noncrossing_permutations(size: int) -> list[tuple[int, ...]]:
    rows = [()]
    for current_size in range(1, size + 1):
        newest = current_size - 1
        next_rows = []
        for row in rows:
            next_rows.append(row + (newest,))
            for predecessor in range(newest):
                inserted = list(row) + [row[predecessor]]
                inserted[predecessor] = newest
                candidate = tuple(inserted)
                complement = tuple((value - 1) % current_size for value in candidate)
                if cycle_count(candidate) + cycle_count(complement) == current_size + 1:
                    next_rows.append(candidate)
        rows = next_rows
    catalan = math.comb(2 * size, size) // (size + 1)
    assert len(rows) == len(set(rows)) == catalan
    return rows


def cyclic_interval_masks(size: int) -> list[int]:
    return [
        sum(1 << ((start + offset) % size) for offset in range(length))
        for start in range(size)
        for length in range(1, size)
    ]


def invariant_interval_flags(row: tuple[int, ...], intervals: list[int]) -> int:
    flags = 0
    for index, interval in enumerate(intervals):
        image = 0
        for point, target in enumerate(row):
            if interval & (1 << point):
                image |= 1 << target
        if image == interval:
            flags |= 1 << index
    return flags


def physical_two_edge_cut(rows: tuple[tuple[int, ...], ...]) -> bool:
    """Independent test allowing any two physical edges, even unlike colours."""
    size = len(rows[0])
    edges = [(black, size + row[black]) for row in rows for black in range(size)]
    adjacency = [[] for _ in range(2 * size)]
    for edge_index, (left, right) in enumerate(edges):
        adjacency[left].append((right, edge_index))
        adjacency[right].append((left, edge_index))
    for first, second in combinations(range(len(edges)), 2):
        seen = {0}
        stack = [0]
        while stack:
            vertex = stack.pop()
            for neighbour, edge_index in adjacency[vertex]:
                if edge_index in (first, second) or neighbour in seen:
                    continue
                seen.add(neighbour)
                stack.append(neighbour)
        if len(seen) != 2 * size:
            return True
    return False


def direct_hamilton_pair_count(rows: tuple[tuple[int, ...], ...]) -> int:
    total = 0
    for first, second in combinations(rows, 2):
        inverse = [0] * len(first)
        for point, target in enumerate(first):
            inverse[target] = point
        relative = tuple(inverse[target] for target in second)
        total += cycle_count(relative) == 1
    return total


def count_size(size: int, check_cuts_through: int, full_meanders_through: int) -> dict:
    started = time.monotonic()
    rows = noncrossing_permutations(size)
    identity = tuple(range(size))
    full_cycle = tuple((point + 1) % size for point in range(size))
    intervals = cyclic_interval_masks(size)
    flags = [invariant_interval_flags(row, intervals) for row in rows]
    complement_flags = [
        invariant_interval_flags(tuple((value - 1) % size for value in row), intervals)
        for row in rows
    ]
    inverses = []
    for row in rows:
        inverse = [0] * size
        for point, target in enumerate(row):
            inverse[target] = point
        inverses.append(tuple(inverse))

    h_histogram = Counter()
    atom_count = 0
    meander_count = 0
    full_meander_count = 0
    graph_checks = 0
    for left_index, left in enumerate(rows):
        for right_index, right in enumerate(rows):
            atom = not (
                flags[left_index] & flags[right_index]
                or complement_flags[left_index] & complement_flags[right_index]
            )
            if size <= check_cuts_through:
                literal_cut = physical_two_edge_cut((identity, full_cycle, left, right))
                assert atom == (not literal_cut), (size, left, right)
                graph_checks += 1
            connected_meander = False
            if atom or size <= full_meanders_through:
                inverse = inverses[left_index]
                relative = tuple(inverse[target] for target in right)
                connected_meander = cycle_count(relative) == 1
                if connected_meander:
                    assert atom, ("Connected meander rejected", size, left, right)
                full_meander_count += connected_meander
            if not atom:
                continue
            atom_count += 1
            meander_count += connected_meander
            if size == 1:
                hamilton_pairs = 6
            else:
                left_extreme = left in (identity, full_cycle)
                right_extreme = right in (identity, full_cycle)
                if left_extreme or right_extreme:
                    assert (left, right) in (
                        (identity, full_cycle),
                        (full_cycle, identity),
                    )
                hamilton_pairs = 1 + left_extreme + right_extreme + connected_meander
            if size <= check_cuts_through:
                assert hamilton_pairs == direct_hamilton_pair_count(
                    (identity, full_cycle, left, right)
                )
            h_histogram[hamilton_pairs] += 1

    weighted = 6 * sum(
        (Fraction(multiplicity, h) for h, multiplicity in h_histogram.items()),
        Fraction(0),
    )
    assert weighted.denominator == 1
    if size >= 2:
        assert weighted == 6 * atom_count - 3 * meander_count - 3
        assert h_histogram[4] == 2
        assert set(h_histogram) <= {1, 2, 4}
    if size <= full_meanders_through:
        assert full_meander_count == meander_count
    return {
        "sheets": size,
        "tetrahedra": 2 * size,
        "noncrossing_rows": len(rows),
        "ordered_pairs": len(rows) ** 2,
        "fixed_hamilton_pair_atoms": atom_count,
        "connected_meanders": meander_count,
        "hamilton_pair_histogram": dict(sorted(h_histogram.items())),
        "union_rooted_colour_named_atoms": int(weighted),
        "literal_graph_checks": graph_checks,
        "full_meander_enumeration": size <= full_meanders_through,
        "seconds": round(time.monotonic() - started, 6),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-size", type=int, default=8)
    parser.add_argument("--check-cuts-through", type=int, default=5)
    parser.add_argument("--full-meanders-through", type=int, default=7)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    report = []
    for size in range(1, arguments.max_size + 1):
        result = count_size(
            size, arguments.check_cuts_through, arguments.full_meanders_through
        )
        report.append(result)
        print(json.dumps(result, sort_keys=True), flush=True)
        if arguments.output:
            arguments.output.parent.mkdir(parents=True, exist_ok=True)
            arguments.output.write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
