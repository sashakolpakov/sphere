"""Check the common-tree orders and their local permutation decoder."""

from itertools import permutations, product
from math import factorial, prod
from random import Random


def tree_from_prufer(code):
    size = len(code) + 2
    degree = [1] * size
    for site in code:
        degree[site] += 1
    edges = []
    for site in code:
        leaf = next(v for v in range(size) if degree[v] == 1)
        edges.append((leaf, site))
        degree[leaf] -= 1
        degree[site] -= 1
    edges.append(tuple(v for v in range(size) if degree[v] == 1))
    return edges


def noncrossing(edges, order):
    position = {v: i for i, v in enumerate(order)}
    intervals = [sorted((position[u], position[v])) for u, v in edges]
    return not any(a < c < b < d for a, b in intervals for c, d in intervals)


def local_rows(edges, order):
    neighbours = {v: [] for v in order}
    for u, v in edges:
        neighbours[u].append(v)
        neighbours[v].append(u)
    parent = {0: None}
    todo = [0]
    while todo:
        site = todo.pop()
        for adjacent in neighbours[site]:
            if adjacent != parent[site]:
                parent[adjacent] = site
                todo.append(adjacent)
    return {v: [u for u in order if v == u or parent[u] == v] for v in order}


def expand(rows, site):
    order = []
    for member in rows[site]:
        if member == site:
            order.append(site)
        else:
            order.extend(expand(rows, member))
    return order


def check():
    trees = orders = 0
    for size in range(2, 7):
        for code in product(range(size), repeat=size-2):
            edges = tree_from_prufer(code)
            degrees = [sum(v in edge for edge in edges) for v in range(size)]
            count = 0
            for tail in permutations(range(1, size)):
                order = (0, *tail)
                if noncrossing(edges, order):
                    rows = local_rows(edges, order)
                    assert tuple(expand(rows, 0)) == order
                    count += 1
            assert count == prod(factorial(degree) for degree in degrees)
            trees += 1
            orders += count
    print(f"Checked {orders:,} noncrossing orders of {trees:,} labelled trees.")


def decode_grid(sites):
    by_row = sorted(sites)
    by_column = sorted(sites, key=lambda cell: (cell[1], cell[0]))
    column_position = {cell: i for i, cell in enumerate(by_column)}
    permutation = [column_position[cell] for cell in by_row]
    inverse = [0] * len(permutation)
    for i, position in enumerate(permutation):
        inverse[position] = i

    def run_numbers(word):
        result = [0]
        for left, right in zip(word, word[1:]):
            result.append(result[-1] + int(left > right))
        return result

    rows = run_numbers(permutation)
    columns = run_numbers(inverse)
    return {(rows[i], columns[position]) for i, position in enumerate(permutation)}


def check_grid():
    rng = Random(1583)
    tested = 0
    for side in (8, 16, 24):
        grid = list(product(range(side), repeat=2))
        size = side * side // 2
        for _ in range(120):
            sites = set(rng.sample(grid, size))
            lines = [[] for _ in range(2 * side)]
            for row, column in sites:
                lines[row].append(column)
                lines[side + column].append(row)
            if all(line and min(line) < side // 4 and max(line) >= 3 * side // 4
                   for line in lines):
                assert decode_grid(sites) == sites
                tested += 1
    assert tested > 0
    print(f"Recovered all selected cells on {tested} sampled square restrictions.")


if __name__ == "__main__":
    check()
    check_grid()
