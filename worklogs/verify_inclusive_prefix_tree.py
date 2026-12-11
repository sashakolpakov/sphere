"""Check the plane-tree slit and the inclusive donor coordinates independently."""
from collections import defaultdict
from itertools import permutations, pairwise
from random import Random

from verify_dynamic_portal_packets import inverse, multiply


def adjacency(walk):
    graph = defaultdict(set)
    graph[walk[0]]
    for a, b in pairwise(walk):
        assert a != b
        graph[a].add(b)
        graph[b].add(a)
    return graph


def path_from_identity(word):
    return [word[:length] for length in range(len(word) + 1)]


def check(permutation):
    walk = [()]
    gaps = [0]
    sequence = []
    rank_order = []
    cost = 0

    for rank in range(len(permutation)):
        time = permutation.index(rank)
        i = sum(v < time for v in rank_order)
        corner = gaps[i]
        f = walk[corner]
        h = (rank + 1,)
        path = path_from_identity(f)
        left = walk[:corner + 1] + list(reversed(path[:-1]))
        right = walk[corner:] + path[1:]

        if f:
            old, prefix, suffix = map(adjacency, (walk, left, right))
            for v in path:
                p = 1 if v in (path[0], path[-1]) else 2
                a, b = len(prefix[v]) - p, len(suffix[v]) - p
                assert min(a, b) >= 0 and a + b + p == len(old[v])
                assert 2 * (a + p + 1) * (b + p + 1) >= (
                    (min(a, b) + 1) * (a + b + p + 1)
                )

        walk = left + [multiply(h, inverse(f), v) for v in right] + [()]
        gaps = gaps[:i + 1] + [j + len(f) + 1 for j in gaps[i:]]
        sequence.insert(i, multiply(inverse(f), h))
        rank_order.insert(i, time)
        cost += len(f)

        positions = [()]
        for raw in sequence:
            positions.append(multiply(positions[-1], raw))
        assert [walk[g] for g in gaps] == positions
        assert len(positions) == len(set(positions))
        assert len(walk) == 2 * (rank + 1 + cost) + 1
        tree = adjacency(walk)
        assert len(tree) == rank + 1 + cost + 1
        for v, targets in tree.items():
            assert all(len(multiply(inverse(v), w)) == 1 for w in targets)

    direct = {}
    total = 0
    for time, rank in enumerate(permutation):
        lower = [direct[v] for v in permutation[:time] if v < rank]
        g = multiply(*lower)
        total += len(g)
        direct[rank] = multiply(inverse(g), (rank + 1,))
    assert direct == dict(zip(permutation, sequence))
    assert total == cost


def contour_cost(values, edges):
    """Count the actual uninterrupted edge walks in literal strict H-words."""
    raw = []
    costs = []
    for t, value in enumerate(values):
        word = multiply(*(raw[s] for s in range(t) if values[s] < value))
        walks = 0
        last = None
        for letter in word:
            start, end = edges[abs(letter) - 1]
            if letter < 0:
                start, end = end, start
            if start != last:
                walks += 1
            last = end
        costs.append(walks)
        raw.append(multiply(inverse(word), (t + 1,)))
    return costs


def compatible_merges():
    count = 0
    for seed in range(50):
        rng = Random(seed)
        values = list(range(6))
        rng.shuffle(values)
        # Give the initial increasing runs separate star components.
        edges = []
        fresh = 0
        for t, v in enumerate(values):
            if not t or values[t - 1] > v:
                center = fresh
                fresh += 1
            edges.append((fresh, center))
            fresh += 1
        for _ in range(4):
            old = contour_cost(values, edges)
            cuts = [i for i in range(1, len(values))
                    if values[i - 1] > values[i] or rng.randrange(len(values)) < 2]
            packets = list(pairwise([0, *cuts, len(values)]))
            q = len(packets)
            full_values, full_edges, high = [], [], []
            for j, (a, b) in enumerate(packets):
                r = edges[a][1]
                assert all(end == r for _, end in edges[a:b])
                low, leaf = fresh, fresh + 1
                fresh += 2
                # A singleton low packet and its cap.
                full_values.extend([j, q + j])
                full_edges.extend([(leaf, low), (r, low)])
                for t in range(a, b):
                    high.append((t, len(full_values), t == a))
                    full_values.append(2 * q + values[t])
                    full_edges.append((edges[t][0], low))
            forest = defaultdict(set)
            for a, b in full_edges:
                assert a != b and b not in forest[a]
                forest[a].add(b)
                forest[b].add(a)
            seen = set()
            for root in forest:
                if root in seen:
                    continue
                seen.add(root)
                todo = [(root, None)]
                while todo:
                    v, parent = todo.pop()
                    for w in forest[v] - {parent}:
                        assert w not in seen
                        seen.add(w)
                        todo.append((w, v))
            updated = contour_cost(full_values, full_edges)
            assert all(updated[i] <= old[t] + first for t, i, first in high)
            assert sum(updated) <= sum(old) + 5 * q
            values, edges = full_values, full_edges
            count += 1
    return count


if __name__ == '__main__':
    count = 0
    for n in range(1, 8):
        for p in permutations(range(n)):
            check(p)
            count += 1
    merges = compatible_merges()
    print(f'{count} permutations checked for slit trees and angle costs, '
          f'{merges} repeated merges checked for signed walks')
