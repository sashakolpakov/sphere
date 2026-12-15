"""Check the sparse alternating disk links, expurgation and relative collapses."""

from collections import defaultdict
from random import Random

from verify_one_retirement_per_cube_face import reporters


def edge(x, i):
    return x & ~(1 << i), i


def square_edges(square):
    x, i, j = square
    return {edge(x, i), edge(x ^ (1 << j), i), edge(x, j), edge(x ^ (1 << i), j)}


def disk(r, order):
    return [
        (r & ~(1 << i | 1 << j), min(i, j), max(i, j))
        for i, j in zip(order, order[1:] + order[:1])
    ]


def excess_reporters(d, squares):
    links = defaultdict(list)
    for (x, i, j), owner in squares.items():
        for v in (x, x ^ (1 << i), x ^ (1 << j), x ^ (1 << i) ^ (1 << j)):
            links[v].append((i, j, owner))

    excess = set()
    for entries in links.values():
        parent = list(range(d))
        cyclic = [False] * d

        def root(i):
            while i != parent[i]:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        for i, j, r in entries:
            a, b = root(i), root(j)
            if cyclic[a] and cyclic[b]:
                excess.add(r)
            elif a == b:
                cyclic[a] = True
            else:
                parent[b] = a
                cyclic[a] |= cyclic[b]
    return excess


def sample(d, p, rng):
    orders = {}
    squares = {}
    uses = defaultdict(set)
    for r in sorted(reporters(d)):
        if rng.random() >= p:
            continue
        # Fix the first even direction at zero. The following odd direction
        # determines the candidate private outer edge, for either orientation.
        evens = [0] + rng.sample(range(2, d, 2), d // 2 - 1)
        odds = rng.sample(range(1, d, 2), d // 2)
        order = [i for pair in zip(evens, odds, strict=True) for i in pair]
        orders[r] = order
        for square in disk(r, order):
            assert square not in squares
            squares[square] = r
            for e in square_edges(square):
                uses[e].add(square)
    excess = excess_reporters(d, squares)
    shared = {r for r, order in orders.items() if len(uses[edge(r ^ 1, order[1])]) != 1}
    removed = excess | shared
    kept = {square: r for square, r in squares.items() if r not in removed}
    assert not excess_reporters(d, kept)

    remaining = {e: {s for s in faces if s in kept} for e, faces in uses.items()}
    erased = set()
    for r, order in orders.items():
        if r in removed:
            continue
        faces = disk(r, order)
        free_edges = [edge(r ^ 1, order[1])] + [edge(r, j) for j in order[1:]]
        for square, free in zip(faces, free_edges, strict=True):
            assert free not in erased and remaining[free] == {square}
            erased.add(free)
            for e in square_edges(square):
                remaining[e].remove(square)
        assert sum(edge(r, j) not in erased for j in order) == 1
    assert not any(remaining.values())
    return len(orders), len(excess), len(shared), len(orders) - len(removed)


def main():
    rng = Random(57721)
    for d in (4, 6, 8, 10, 12):
        stats = [0] * 4
        # Higher densities exercise the removals as well as the theorem's law.
        for p in (1 / 64, 1 / 4, 1 / 2):
            for _ in range(4):
                for k, value in enumerate(sample(d, p, rng)):
                    stats[k] += value
        print(f"d={d}: active={stats[0]}, excess={stats[1]}, "
              f"shared={stats[2]}, fully collapsed={stats[3]}")


if __name__ == "__main__":
    main()
