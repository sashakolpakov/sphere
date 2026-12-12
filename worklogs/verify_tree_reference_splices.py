"""Compare actual spliced permutations to the path-cluster rule at every live state."""

from functools import lru_cache
from itertools import permutations
from math import factorial, prod


def updated(reference, x, y):
    return {v: (reference[x] if w == y else w)
            for v, w in reference.items() if v != x}


def check_graph(j, edges):
    vertices = tuple(range(j))
    identity = {v: v for v in vertices}
    refs = [identity]
    for a, b in edges:
        new = identity.copy()
        new[a], new[b] = new[b], new[a]
        refs.append(new)
    states, finished = set(), set()

    def replay(paths, pairs, actual):
        state = tuple(sorted(pairs))
        if state in states:
            return
        states.add(state)
        if not paths:
            finished.add(tuple(dict(pairs)[v] for v in vertices))
            return
        active = {v: path for path in paths for v in path}
        baseline = {path[-1]: path[0] for path in paths}
        assert actual[0] == baseline
        for (a, b), ref in zip(edges, actual[1:], strict=True):
            expected = baseline.copy()
            if a in active and b in active and active[a] != active[b]:
                end_a, end_b = active[a][-1], active[b][-1]
                expected[end_a], expected[end_b] = expected[end_b], expected[end_a]
            assert ref == expected
        legal = {(x, y) for ref in actual for x, y in ref.items()}
        for x, y in legal:
            a, b = active[x], active[y]
            other = [path for path in paths if path != a and path != b]
            if a != b:
                other.append(a + b)
            replay(other, pairs + [(x, y)], [updated(ref, x, y) for ref in actual])

    replay([(v,) for v in vertices], [], refs)
    return len(states), finished


def check_tree(j):
    edges = tuple(((v - 1) // 2, v) for v in range(1, j))
    states, outputs = check_graph(j, edges)

    @lru_cache(None)
    def size(vertex):
        return 1 + sum(size(child) for parent, child in edges if parent == vertex)

    count = 0
    for tail in permutations(range(1, j)):
        path = (0,) + tail
        position = {v: i for i, v in enumerate(path)}
        if all(position[a] < position[b] for a, b in edges):
            cycle = dict(zip(path, path[1:] + path[:1], strict=True))
            assert tuple(cycle[v] for v in range(j)) in outputs
            count += 1
    assert count * prod(size(v) for v in range(j)) == factorial(j)
    return states


def main():
    checked = 0
    for j in range(2, 7):
        states, outputs = check_graph(j, tuple((0, v) for v in range(1, j)))
        checked += states + check_tree(j)
        for tail in permutations(range(1, j)):
            path = (0,) + tail
            cycle = dict(zip(path, path[1:] + path[:1], strict=True))
            assert tuple(cycle[v] for v in range(j)) in outputs
    states, _ = check_graph(5, ((0, 1), (1, 2), (0, 2), (2, 3), (1, 4)))
    print(f"Compared every reference at {checked + states} distinct partial outputs.")


if __name__ == "__main__":
    main()
