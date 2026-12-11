"""Check upper-corner tree collapses and independently assigned square heights.

    python3 -B worklogs/verify_upper_corner_cube_trees.py

The small cases check incidence formulas and actual free faces. The expectation
and logarithmic-count estimates for general ranks are proved in the worklog.
"""

from collections import defaultdict
from itertools import product
from random import Random


def directions(x, dimension):
    return [i for i in range(dimension) if x >> i & 1]


def cube_edges(dimension):
    return [(x, j) for x in range(1 << dimension)
            for j in range(dimension) if not x >> j & 1]


def square_edges(square):
    x, i, j = square
    return ((x, i), (x, j), (x ^ (1 << i), j), (x ^ (1 << j), i))


def prufer_tree(labels, code):
    remaining = set(labels)
    result = []
    for index, v in enumerate(code):
        leaf = min(remaining.difference(code[index:]))
        remaining.remove(leaf)
        result.append(tuple(sorted((leaf, v))))
    if len(remaining) == 2:
        result.append(tuple(sorted(remaining)))
    return result


def prune(tree, root):
    """List leaf, parent pairs after rooting a small tree."""
    neighbors = defaultdict(list)
    for u, v in tree:
        neighbors[u].append(v)
        neighbors[v].append(u)
    parent, queue = {root: None}, [root]
    for v in queue:
        for w in neighbors[v]:
            if w != parent[v]:
                assert w not in parent
                parent[w] = v
                queue.append(w)
    assert len(queue) == len(tree) + 1
    return [(v, parent[v]) for v in reversed(queue[1:])]


def corner_scaffold(dimension, rng):
    trees = {}
    schedule = []
    squares = set()
    for top in sorted(range(1, 1 << dimension), key=int.bit_count, reverse=True):
        down = directions(top, dimension)
        word = [rng.choice(down) for _ in range(max(0, len(down) - 2))]
        tree = trees[top] = prufer_tree(down, word)
        for i, j in prune(tree, down[0]):
            square = (top ^ (1 << i) ^ (1 << j), min(i, j), max(i, j))
            squares.add(square)
            schedule.append(((top ^ (1 << i), i), square))
    return trees, squares, schedule


def verify_collapse(dimension, squares, schedule):
    edges = set(cube_edges(dimension))
    incidence = {e: set() for e in edges}
    for s in squares:
        for e in square_edges(s):
            incidence[e].add(s)
    sizes = {e: len(rows) for e, rows in incidence.items()}
    assert len(schedule) == len(squares) == len(edges) - (1 << dimension) + 1
    for edge, square in schedule:
        assert incidence[edge] == {square}
        for e in square_edges(square):
            incidence[e].remove(square)
        edges.remove(edge)
    assert all(not s for s in incidence.values())
    # All vertices were kept. The surviving edges must be a spanning tree.
    prune([(v, v ^ (1 << i)) for v, i in edges], 0)
    return sizes


def check_corners(dimension, rng):
    trees, squares, schedule = corner_scaffold(dimension, rng)
    sizes = verify_collapse(dimension, squares, schedule)
    for (lower, j), count in sizes.items():
        top = lower ^ (1 << j)
        own = sum(j in edge for edge in trees[top])
        later = sum(tuple(sorted((i, j))) in trees[top ^ (1 << i)]
                    for i in range(dimension) if not top >> i & 1)
        assert count == own + later
    if dimension <= 6:
        # Every labelled tree appears once. Check both the degree and the
        # single-edge probabilities used above across the complete stock.
        labels = tuple(range(dimension))
        unique = set()
        incident_total = degree_squares = edge_total = 0
        for code in product(labels, repeat=dimension-2):
            tree = tuple(sorted(prufer_tree(labels, code)))
            unique.add(tree)
            degree = sum(0 in edge for edge in tree)
            incident_total += degree
            degree_squares += degree * degree
            edge_total += (0, 1) in tree
        assert len(unique) == dimension**(dimension-2)
        assert incident_total <= 2 * len(unique) and degree_squares <= 5 * len(unique)
        assert dimension * edge_total == 2 * len(unique)
    print(f"Q_{dimension}: {len(squares)} upper-corner squares peeled; all edge counts verified")


def random_cube_tree(dimension, rng):
    edges = cube_edges(dimension)
    rng.shuffle(edges)
    parents = list(range(1 << dimension))

    def representative(u):
        while parents[u] != u:
            parents[u] = parents[parents[u]]
            u = parents[u]
        return u

    tree = []
    for v, i in edges:
        w = v ^ (1 << i)
        left, right = representative(v), representative(w)
        if left != right:
            parents[left] = right
            tree.append((v, w))
    return tree


def check_product(h, k, rng):
    _, base, base_schedule = corner_scaffold(k, rng)
    squares, schedule = set(), []
    heights = {s: rng.randrange(1 << h) for s in sorted(base)}
    trees = {e: random_cube_tree(h, rng) for e in cube_edges(k)}
    for (v, i), tree in trees.items():
        for a, b in tree:
            j = (a ^ b).bit_length()-1
            squares.add(((v << h) + min(a, b), j, h + i))
    for (v, i, j), a in heights.items():
        squares.add(((v << h) + a, h + i, h + j))

    def trim_edge(edge, root):
        v, i = edge
        for a, b in prune(trees[edge], root):
            j = (a ^ b).bit_length()-1
            s = ((v << h) + min(a, b), j, h+i)
            schedule.append((((v << h) + a, h+i), s))

    paired = set()
    for e, s in base_schedule:
        paired.add(e)
        a = heights[s]
        trim_edge(e, a)
        schedule.append((((e[0] << h) + a, h+e[1]),
                         ((s[0] << h) + a, h+s[1], h+s[2])))
    for e in trees.keys() - paired:
        trim_edge(e, rng.randrange(1 << h))
    for v in range(1 << k):
        _, fibre, fibre_schedule = corner_scaffold(h, rng)
        offset = v << h
        for a, i, j in fibre:
            squares.add((offset+a, i, j))
        for (u, i), (a, j, l) in fibre_schedule:
            schedule.append(((offset+u, i), (offset+a, j, l)))
    sizes = verify_collapse(h+k, squares, schedule)
    for (v, j), tree in trees.items():
        for a in range(1 << h):
            degree = sum(a in edge for edge in tree)
            extra = sum((v, j) in square_edges(s) and heights[s] == a for s in base)
            assert sizes[((v << h) + a, h+j)] == degree + extra
    print(f"Q_{h} x Q_{k}: {len(squares)} squares peeled with independent horizontal heights")


if __name__ == "__main__":
    rng = Random(1209)
    for dimension in range(2, 9):
        check_corners(dimension, rng)
    for h, k in ((2, 3), (3, 3), (3, 4), (4, 4)):
        check_product(h, k, rng)
