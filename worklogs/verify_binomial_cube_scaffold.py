"""Check the fixed cubical square scaffold and both switch decoders, using zero-based axes."""

import argparse
from collections import defaultdict
from itertools import combinations
import random


def square_edges(face):
    corner, first, second = face
    return ((corner, first), (corner ^ (1 << second), first),
            (corner, second), (corner ^ (1 << first), second))


def square_corners(face):
    corner, first, second = face
    return (corner, corner ^ (1 << first), corner ^ (1 << second),
            corner ^ (1 << first) ^ (1 << second))


def scaffold_faces(rank):
    """Generate parent edges of the trees, independently of the occupancy formulas."""
    faces = set()
    for stage in range(rank):
        root = 1 << (stage - 1) if stage else 0
        for vertex in range(1 << stage):
            if vertex == root:
                continue
            parent_axis = (vertex ^ root).bit_length() - 1
            lower_corner = vertex & ~(1 << parent_axis)
            for upper_bits in range(0, 1 << rank, 1 << (stage + 1)):
                faces.add((upper_bits | lower_corner, parent_axis, stage))
    return faces


def check_edge_occupancy(rank, edges, incident):
    square_sum = 0
    for corner, axis in edges:
        stages = [face[2] for face in incident[corner, axis]]
        square_sum += len(stages) ** 2
        for endpoint in (corner, corner ^ (1 << axis)):
            root = 1 << (axis - 1) if axis else 0
            lower_bits = endpoint & ((1 << axis) - 1)
            last_difference = (lower_bits ^ root).bit_length()
            degree = axis - last_difference + int(last_difference != 0)
            expected = [axis] * degree
            if axis + 1 < rank:
                expected.append(axis + 1)
            for bit in range(axis + 1, rank - 1):
                if endpoint & (1 << bit):
                    expected.append(bit + 1)
                    break
            assert sorted(stages) == expected, (endpoint, axis, stages, expected)
    assert square_sum <= 9 * rank * (1 << rank)
    return square_sum


def fan_circle(vertex, rank):
    breaks = [bit for bit in range(1, rank - 1) if vertex & (1 << bit)]
    if not breaks:
        return list(range(rank))
    previous = breaks[0]
    circle = list(range(previous + 2))
    for current in breaks[1:]:
        left = circle.index(previous)
        right = circle.index(previous + 1)
        if (left + 1) % len(circle) == right:
            circle[left + 1:left + 1] = range(current + 1, previous + 1, -1)
        else:
            assert (right + 1) % len(circle) == left
            circle[right + 1:right + 1] = range(previous + 2, current + 2)
        previous = current
    tail = circle.index(previous + 1) + 1
    circle[tail:tail] = range(previous + 2, rank)
    return circle


def check_outer_links(rank, links):
    for vertex, link in enumerate(links):
        circle = fan_circle(vertex, rank)
        assert sorted(circle) == list(range(rank))
        position = {axis: slot for slot, axis in enumerate(circle)}
        for (a, b), (c, d) in combinations(link, 2):
            if len({a, b, c, d}) == 4:
                left, right = sorted((position[a], position[b]))
                assert (left < position[c] < right) == (left < position[d] < right), vertex


def check_collapse(order, edges, faces, incident):
    """Discard free square/edge pairs, then test the residual graph directly."""
    pending = [edge for edge in edges if len(incident[edge]) == 1]
    removed = set()
    while pending:
        edge = pending.pop()
        if len(incident[edge]) != 1:
            continue
        face, = incident[edge]
        removed.add(edge)
        for side in square_edges(face):
            incident[side].remove(face)
            if len(incident[side]) == 1:
                pending.append(side)
    assert len(removed) == len(faces)
    remaining = edges - removed
    assert len(remaining) == order - 1
    neighbours = [[] for _ in range(order)]
    for corner, axis in remaining:
        other = corner ^ (1 << axis)
        neighbours[corner].append(other)
        neighbours[other].append(corner)
    seen = {0}
    pending = [0]
    while pending:
        for other in neighbours[pending.pop()]:
            if other not in seen:
                seen.add(other)
                pending.append(other)
    assert len(seen) == order


def check_decoders(rank, edges):
    order = 1 << rank
    rng = random.Random(257 + rank)
    candidates = [(corner, i, j) for corner in range(order)
                  for i, j in combinations(range(rank), 2)
                  if not corner & ((1 << i) | (1 << j))]
    assert len(candidates) == order * rank * (rank - 1) // 8
    rng.shuffle(candidates)
    used_edges = set()
    packing = set()
    colours = {edge: edge[1] for edge in edges}
    markers = []
    local_directions = defaultdict(set)
    for face in candidates:
        if len(packing) == order * rank // 64:
            break
        sides = square_edges(face)
        if not used_edges.isdisjoint(sides):
            continue
        packing.add(face)
        used_edges.update(sides)
        _, i, j = face
        for edge in sides:
            colours[edge] = j if edge[1] == i else i
        vertex = rng.choice(square_corners(face))
        assert local_directions[vertex].isdisjoint((i, j))
        local_directions[vertex].update((i, j))
        markers.append((vertex ^ (1 << i), vertex, vertex ^ (1 << j)))
    assert len(packing) == order * rank // 64
    for vertex in range(order):
        palette = {colours[vertex & ~(1 << axis), axis] for axis in range(rank)}
        assert palette == set(range(rank))
    from_colours = set()
    for (corner, axis), colour in colours.items():
        if axis != colour:
            base = corner & ~(1 << axis) & ~(1 << colour)
            from_colours.add((base, min(axis, colour), max(axis, colour)))
    from_triangles = set()
    for a, vertex, b in markers:
        sides = (vertex ^ a, vertex ^ b)
        assert all(mask > 0 and mask & (mask - 1) == 0 for mask in sides)
        i, j = sorted(mask.bit_length() - 1 for mask in sides)
        from_triangles.add((vertex & ~(sides[0] | sides[1]), i, j))
    assert from_colours == from_triangles == packing
    return len(packing)


def verify(rank):
    order = 1 << rank
    edges = {(corner, axis) for corner in range(order) for axis in range(rank)
             if not corner & (1 << axis)}
    faces = scaffold_faces(rank)
    assert len(faces) == len(edges) - order + 1
    incident = defaultdict(set)
    links = [set() for _ in range(order)]
    for face in faces:
        for edge in square_edges(face):
            incident[edge].add(face)
        for vertex in square_corners(face):
            links[vertex].add(face[1:])
    square_sum = check_edge_occupancy(rank, edges, incident)
    check_outer_links(rank, links)
    check_collapse(order, edges, faces, incident)
    switched = check_decoders(rank, edges)
    return len(faces), len(edges), square_sum, switched


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ranks", metavar="RANK", nargs="*", type=int, default=list(range(2, 11)))
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without -O to enable the verification assertions.")
    if any(rank < 2 for rank in args.ranks):
        parser.error("Supply cube ranks of at least two.")
    print("rank squares edges sum_q_squared switches")
    for rank in args.ranks:
        print(rank, *verify(rank))
