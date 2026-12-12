"""Check the polygon collapses and both registrations of every horizontal handle."""

from collections import defaultdict
from itertools import product
from random import Random


def edge(a, b):
    return tuple(sorted((a, b)))


def preorder(parents):
    children = defaultdict(list)
    for vertex, parent in enumerate(parents[1:], 1):
        children[parent].append(vertex)
    order = []

    def visit(vertex):
        order.append(vertex)
        for child in children[vertex]:
            visit(child)

    visit(0)
    return order


def product_edges(banks):
    result = []
    for side in (0, 1):
        for child, parent in enumerate(banks[side][1:], 1):
            for other in range(len(banks[1 - side])):
                endpoints = ((child, other), (parent, other))
                if side == 1:
                    endpoints = tuple(point[::-1] for point in endpoints)
                result.append(edge(*endpoints))
    return result


def is_tree(vertices, edges):
    if len(edges) != len(vertices) - 1:
        return False
    adjacent = defaultdict(set)
    for a, b in edges:
        adjacent[a].add(b)
        adjacent[b].add(a)
    reached = set()
    stack = [next(iter(vertices))]
    while stack:
        v = stack.pop()
        if v not in reached:
            reached.add(v)
            stack.extend(adjacent[v] - reached)
    return reached == vertices


def verify(banks, vertices, state_edges):
    adjacent = {z: set() for z in vertices}
    horizontal = defaultdict(list)
    faces_by_spoke = defaultdict(set)
    faces = set()
    for first, second in state_edges:
        adjacent[first].add(second)
        adjacent[second].add(first)
        for side in (0, 1):
            face = side, first, second
            faces.add(face)
            for z in (first, second):
                faces_by_spoke[side, z].add(face)
            if first[side] != second[side]:
                assert first[1 - side] == second[1 - side]
            else:
                assert first[1 - side] != second[1 - side]

    for side in (0, 1):
        rank = {v: i for i, v in enumerate(preorder(banks[1 - side]))}
        for bank_vertex in range(len(banks[side])):
            rows = sorted((z for z in vertices if z[side] == bank_vertex),
                          key=lambda z: rank[z[1 - side]])
            stationary = set()
            for z in rows:
                for w in sorted(adjacent[z]):
                    if w[side] == bank_vertex:
                        stationary.add(edge(rank[z[1 - side]], rank[w[1 - side]]))
                    else:
                        horizontal[side, bank_vertex, w[side]].append(z[1 - side])
            for a, b in stationary:
                for c, d in stationary:
                    assert not a < c < b < d
    for (side, a, b), lanes in list(horizontal.items()):
        assert lanes == horizontal[side, b, a]
        assert len(lanes) == len(set(lanes))

    leaves = [z for z in vertices if len(adjacent[z]) == 1]
    while len(adjacent) > 1:
        z = leaves.pop()
        w, = adjacent.pop(z)
        first, second = edge(z, w)
        for side in (0, 1):
            face = side, first, second
            assert faces_by_spoke.pop((side, z)) == {face}
            faces_by_spoke[side, w].remove(face)
            faces.remove(face)
        adjacent[w].remove(z)
        if len(adjacent[w]) == 1:
            leaves.append(w)
    assert not faces


def main():
    banks = ([None, 0, 0], [None, 0, 0])
    all_edges = product_edges(banks)
    all_states = list(product(range(3), repeat=2))
    for z in all_states:
        verify(banks, {z}, [])
    count = len(all_states)
    for mask in range(1, 1 << len(all_edges)):
        chosen = [e for i, e in enumerate(all_edges) if mask & (1 << i)]
        states = {z for e in chosen for z in e}
        if is_tree(states, chosen):
            verify(banks, states, chosen)
            count += 1

    rng = Random(173)
    for _ in range(200):
        banks = [[None] + [rng.randrange(i) for i in range(1, 12)]
                 for _ in (0, 1)]
        edges = product_edges(banks)
        rng.shuffle(edges)
        components = {z: z for z in product(range(12), repeat=2)}

        def root(z):
            while components[z] != z:
                z = components[z]
            return z

        tree = []
        for a, b in edges:
            ca, cb = root(a), root(b)
            if ca != cb:
                components[ca] = cb
                tree.append((a, b))
        verify(banks, set(components), tree)
    print(f"Checked {count} distinct small product trees and 200 larger spanning trees.")


if __name__ == "__main__":
    main()
