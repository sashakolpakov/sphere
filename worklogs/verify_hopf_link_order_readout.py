"""Check the two-generator peripheral quotient and the anonymous selector inverse."""

import argparse
from itertools import combinations, permutations
from random import Random


def sublink_word(first, second, pair):
    """Green meridians are positive and red meridians become their inverses."""
    generators = {component: index for index, component in enumerate(pair, 1)}
    word = []
    for order, sign in ((first, 1), (second, -1)):
        for component in order:
            if component in generators:
                letter = sign * generators[component]
                if word and word[-1] == -letter:
                    word.pop()
                else:
                    word.append(letter)
    return word


def knot_readout(first, second):
    graph = {component: set() for component in first}
    for left, right in combinations(first, 2):
        word = sublink_word(first, second, (left, right))
        if word:
            assert word == [1, 2, -1, -2]
        else:
            graph[left].add(right)
            graph[right].add(left)
    return graph


def guarded_orders(permutation):
    size = len(permutation)
    anchors = list(range(size, 2 * size - 1))
    selector = 2 * size - 1
    first = [selector]
    for datum in range(size):
        first.append(datum)
        if datum < size - 1:
            first.append(anchors[datum])
    return first, anchors + [selector] + list(permutation)


def decode(graph):
    size = len(graph) // 2
    all_vertices = set(graph)
    decoded = set()
    for selector, anchors in graph.items():
        if len(anchors) != size - 1:
            continue
        if any(graph[anchor] & anchors for anchor in anchors):
            continue
        data = all_vertices - anchors - {selector}
        counts = {vertex: len(graph[vertex] & anchors) for vertex in data}
        if set(counts.values()) != set(range(size)):
            continue
        first = sorted(data, key=counts.get, reverse=True)
        # Identify the target rank of each datum from all binary comparisons.
        ranks = [0] * size
        for left, right in combinations(range(size), 2):
            later = left if first[right] in graph[first[left]] else right
            ranks[later] += 1
        if set(ranks) == set(range(size)):
            decoded.add(tuple(sorted(range(size), key=ranks.__getitem__)))
    return decoded


def check(size, rng):
    names = list(range(2 * size))
    total = 0
    largest = 0
    for permutation in permutations(range(size)):
        first, second = guarded_orders(permutation)
        graph = knot_readout(first, second)
        # The decoder receives an anonymous graph, with no saved bank or selector.
        rng.shuffle(names)
        anonymous_graph = {
            names[vertex]: {names[other] for other in graph[vertex]} for vertex in graph
        }
        candidates = decode(anonymous_graph)
        assert candidates == {permutation}
        largest = max(largest, len(candidates))
        total += 1
    print(f"h={size}  permutations={total}  max_candidates={largest}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-size", type=int, default=7)
    args = parser.parse_args()
    if args.max_size < 1:
        parser.error("--max-size must be positive")
    random = Random(2831)
    for size in range(1, args.max_size + 1):
        check(size, random)
