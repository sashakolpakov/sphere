"""Exact insertion witnesses for the chronological ribbon's sphere page.

The register uses the actual even numerical output edges. This checks the
combinatorics required by the existing positive Hopf stabilization theorem.
It is not a separate native triangulation or sphere-recognition census.

Run: python3 -B worklogs/verify_chronological_stack_hopf_paths.py
"""

from __future__ import annotations

import argparse
from itertools import pairwise


def edge(x, y):
    return tuple(sorted((x, y)))


def rank(x, bits):
    return sum((j + 1) * ((x >> j) & 1) for j in range(bits))


def move(x, label):
    return x ^ (1 if label == -1 else 3 << label)


def gate_labels(x, bits):
    return [j for j in range(bits - 1) if ((x >> j) ^ (x >> (j + 1))) & 1]


def downward_labels(x, bits):
    return ([-1] if x & 1 else []) + [
        j for j in range(bits - 1) if not ((x >> j) & 1) and ((x >> (j + 1)) & 1)
    ]


def physical_label(x, label, bits):
    if label == -1:
        # Incoming output foot at odd x, outgoing at even x.
        return bits - 1 if x & 1 else bits
    return label


def turn_distance(x, first, second, bits):
    ports = gate_labels(x, bits) + [bits - 1, bits]
    first = physical_label(x, first, bits)
    second = physical_label(x, second, bits)
    distance = abs(ports.index(first) - ports.index(second))
    return min(distance, len(ports) - distance)


def successor_route(x, bits):
    trailing = 0
    while trailing < bits and (x >> trailing) & 1:
        trailing += 1
    if trailing == 0:
        return [x, x ^ 1], [-1]
    labels = []
    removals = trailing if trailing == bits else trailing - 1
    for j in range(removals):
        labels.extend(range(j - 1, -1, -1))
        labels.append(-1)
    if trailing < bits:
        labels.append(trailing - 1)
    vertices = [x]
    for label in labels:
        vertices.append(move(vertices[-1], label))
    return vertices, labels


def check(bits):
    size = 1 << bits
    ordered = sorted(range(size), key=lambda x: rank(x, bits))
    parents = {}
    installed = set()
    for x in ordered[1:]:
        labels = downward_labels(x, bits)
        assert labels
        parent = move(x, labels[0])
        assert rank(parent, bits) == rank(x, bits) - 1
        parents[x] = parent
        installed.add(edge(x, parent))
    assert len(installed) == size - 1
    for x in range(size):
        current = x
        while current:
            current = parents[current]

    squares = 0
    maximum_square_turn = 0
    for x in ordered:
        labels = downward_labels(x, bits)
        for p, q in pairwise(labels):
            xp, xq = move(x, p), move(x, q)
            bottom = move(xp, q)
            assert bottom == move(xq, p)
            path = [x, xp, bottom, xq]
            assert len(set(path)) == 4
            assert all(edge(v, w) in installed for v, w in pairwise(path))
            assert edge(x, xq) not in installed
            turns = [turn_distance(v, p, q, bits) for v in path]
            maximum_square_turn = max(maximum_square_turn, *turns)
            assert max(turns) <= 4
            installed.add(edge(x, xq))
            squares += 1

    expected = {edge(x, x ^ 1) for x in range(size)}
    expected.update(
        edge(x, move(x, j)) for x in range(size) for j in gate_labels(x, bits)
    )
    assert installed == expected
    assert len(installed) == size * (bits + 1) // 4
    assert squares == len(installed) - size + 1

    all_length = odd_length = maximum_successor_turn = 0
    for x in range(size):
        path, labels = successor_route(x, bits)
        assert path[-1] == (x + 1) % size
        assert len(set(path)) == len(path)
        assert all(edge(v, w) in installed for v, w in pairwise(path))
        all_length += len(labels)
        if x & 1:
            odd_length += len(labels)
            turns = [
                turn_distance(x, bits, labels[0], bits),
                turn_distance(path[-1], labels[-1], bits - 1, bits),
            ]
            turns.extend(
                turn_distance(path[j], labels[j - 1], labels[j], bits)
                for j in range(1, len(labels))
            )
            maximum_successor_turn = max(maximum_successor_turn, *turns)
            assert max(turns) <= 2
    assert all_length == 2 * size - 2
    assert odd_length == 3 * size // 2 - 2

    # Literal oriented ribbon face walk: cross a band, then take the next
    # foot at its new disk. The outgoing output darts form one full face.
    rotation = {}
    crossing = {}
    for x in range(size):
        ports = gate_labels(x, bits) + [bits - 1, bits]
        for i, label in enumerate(ports):
            rotation[x, label] = (x, ports[(i + 1) % len(ports)])
            if label == bits - 1:
                crossing[x, label] = ((x - 1) % size, bits)
            elif label == bits:
                crossing[x, label] = ((x + 1) % size, bits - 1)
            else:
                crossing[x, label] = (move(x, label), label)
    face = {dart: rotation[crossing[dart]] for dart in rotation}
    for x in range(size):
        assert face[x, bits] == ((x + 1) % size, bits)
    seen = set()
    boundary_count = 0
    for dart in face:
        if dart in seen:
            continue
        boundary_count += 1
        current = dart
        while current not in seen:
            seen.add(current)
            current = face[current]
        assert current == dart
    twice_genus = 2 + (bits - 1) * size // 4 - boundary_count
    assert twice_genus >= 0 and twice_genus % 2 == 0
    return size, squares, odd_length, maximum_square_turn, maximum_successor_turn


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-bits", type=int, default=12)
    args = parser.parse_args()
    assert args.max_bits >= 2
    vertices = squares = path_edges = 0
    for bits in range(2, args.max_bits + 1):
        size, count, length, square_turn, successor_turn = check(bits)
        vertices += size
        squares += count
        path_edges += length
        print(
            f"PASS bits={bits}: H={size}, squares={count}, "
            f"odd-path edges={length}, turns={square_turn}/{successor_turn}"
        )
    print(
        f"PASS total: {vertices} vertices, {squares} square insertions, "
        f"{vertices // 2} odd output insertions, {path_edges} odd-path edges"
    )


if __name__ == "__main__":
    main()
