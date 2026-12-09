#!/usr/bin/env python3
"""Exact all-degree cut certificate for the fixed cyclic sphere seed.

This needs only Python's standard library.  It reads the two literal constants
from the topological seed verifier without importing Regina or executing it.
The output proves the cut assertion for every degree, not just sampled lifts.
"""

import ast
from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path


def seed_constants():
    path = Path(__file__).with_name('verify_primitive_cyclic_branch_seed.py')
    constants = {}
    for node in ast.parse(path.read_text()).body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in {
                    'BASE_ROWS', 'INTEGER_VOLTAGES'
                }:
                    constants[target.id] = ast.literal_eval(node.value)
    return constants['BASE_ROWS'], constants['INTEGER_VOLTAGES']


def main():
    rows, voltages = seed_constants()
    n = len(rows[0])
    order = 2 * n
    edges = [(i, n + rows[c][i], voltages[c][i])
             for c in range(4) for i in range(n)]
    adjacency = [[] for _ in range(order)]
    for edge, (u, v, voltage) in enumerate(edges):
        adjacency[u].append((v, voltage, edge))
        adjacency[v].append((u, -voltage, edge))
    assert order == 20 and len(edges) == 40
    assert all(len(row) == 4 for row in adjacency)

    def voltage_image(vertices, removed=()):
        """Components and the nonnegative generator of integer cycle voltages."""
        vertices, removed = set(vertices), set(removed)
        potential, image, component_count = {}, 0, 0
        for start in vertices:
            if start in potential:
                continue
            potential[start] = 0
            pending = [start]
            component_count += 1
            while pending:
                u = pending.pop()
                for v, voltage, edge in adjacency[u]:
                    if edge in removed or v not in vertices:
                        continue
                    if v not in potential:
                        potential[v] = potential[u] + voltage
                        pending.append(v)
                    else:
                        image = gcd(image, potential[u] + voltage - potential[v])
        return component_count, image

    deletions = 0
    for size in range(3):
        for removed in combinations(range(len(edges)), size):
            assert voltage_image(range(order), removed) == (1, 1)
            deletions += 1
    assert deletions == 821

    # Keep vertex 0 outside.  Gray code examines each nonempty cut shore once,
    # up to complementation, with an exact four-edge update per step.
    shore_mask, boundary, previous_gray = 0, 0, 0
    four_cuts = []
    for step in range(1, 1 << (order - 1)):
        gray = step ^ (step >> 1)
        changed = gray ^ previous_gray
        vertex = changed.bit_length()  # bit zero of gray represents vertex 1
        entering = (gray >> (vertex - 1)) & 1
        old_internal = sum((shore_mask >> v) & 1
                           for v, _, _ in adjacency[vertex])
        boundary += 4 - 2 * old_internal if entering else -4 + 2 * old_internal
        shore_mask ^= 1 << vertex
        previous_gray = gray
        assert boundary >= 4
        if boundary != 4:
            continue
        shore = tuple(v for v in range(order) if (shore_mask >> v) & 1)
        complement = tuple(v for v in range(order) if not (shore_mask >> v) & 1)
        images = []
        for part in (shore, complement):
            components, image = voltage_image(part)
            assert components == 1
            assert image == (0 if len(part) == 1 else 1)
            images.append(image)
        four_cuts.append((shore, complement, tuple(images)))

    assert len(four_cuts) == 22
    nontrivial = [cut for cut in four_cuts if min(map(len, cut[:2])) > 1]
    assert {cut[0] for cut in nontrivial} == {(8, 12), (6, 16)}
    assert all(cut[2] == (1, 1) for cut in nontrivial)
    print(f'All {deletions} deletions of at most two base edges: connected, voltage image Z.')
    print(f'All {(1 << (order - 1)) - 1} base shores examined up to complement.')
    print('Exactly 22 four-cuts: 20 singleton cuts and two cuts with shore sizes 2/18.')
    print('Every four-cut shore with at least two chambers has integer voltage image Z.')
    print('Coarea certificate: every cyclic degree d>=2 has only singleton four-cuts.')


if __name__ == '__main__':
    main()
