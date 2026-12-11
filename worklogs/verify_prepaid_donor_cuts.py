"""Compare explicit subtree copies and connecting paths with the cut-side prices."""

from collections import deque
from itertools import pairwise, permutations


def tree_paths(edges):
    graph = {}
    for x, y in edges:
        graph.setdefault(x, []).append(y)
        graph.setdefault(y, []).append(x)
    paths = {}
    for x in graph:
        queue = deque([(x, (x,))])
        visits = set()
        while queue:
            y, path = queue.popleft()
            visits.add(y)
            paths[x, y] = tuple(sorted(edge) for edge in pairwise(path))
            for z in graph[y]:
                if z not in visits:
                    queue.append((z, (*path, z)))
    return paths


def buckets(order, mask):
    result = [[order[0]]]
    for i, x in enumerate(order[1:]):
        if mask & (1 << i):
            result.append([])
        result[-1].append(x)
    return result


def check(terminals, edges):
    paths = tree_paths(edges)
    edges = [sorted(edge) for edge in edges]
    sides = {
        tuple(edge): {x for x in terminals if edge in paths[edge[0], x]}
        for edge in edges
    }
    trials = 0
    for order in permutations(terminals):
        for mask in range(1 << (len(terminals) - 1)):
            blocks = buckets(order, mask)
            uses = []
            hulls = []
            for block in blocks:
                hull = {tuple(e) for x in block for e in paths[block[0], x]}
                uses.extend(hull)
                hulls.append(set(block) | {x for e in hull for x in e})
            for first, second in pairwise(hulls):
                bridge = min((paths[u, v] for u in first for v in second), key=len)
                uses.extend(tuple(e) for e in bridge)
            for edge, side in sides.items():
                states = [{x in side for x in block} for block in blocks]
                mixed = sum(len(state) == 2 for state in states)
                opposite = sum(a.isdisjoint(b) for a, b in pairwise(states))
                flips = sum((x in side) != (y in side) for x, y in pairwise(order))
                assert uses.count(edge) == mixed + opposite <= flips
            trials += 1
    return trials


if __name__ == "__main__":
    trees = [
        ((0, 1, 2, 3, 4), [(0, 5), (1, 5), (2, 5), (3, 5), (4, 5)]),
        ((0, 1, 2, 3, 4), [(0, 5), (1, 5), (5, 6), (2, 6), (6, 7), (7, 3), (7, 4)]),
        ((0, 1, 2, 3, 4), [(0, 1), (1, 2), (2, 3), (3, 4)]),
        ((0, 1, 2, 3, 4), [(0, 5), (1, 5), (5, 2), (2, 3), (2, 4)]),
    ]
    print(
        f"{sum(check(points, edges) for points, edges in trees)} checkpoint trees verified"
    )
