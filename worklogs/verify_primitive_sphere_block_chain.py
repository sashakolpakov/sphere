"""Verify a four-block chain, its branch axis, and all cuts of its double lift.

Requires Regina and SciPy. Colour and sheet conventions come from the
twenty-tetrahedron seed verifier. No graph-isomorphism sampling is used.
"""

from itertools import combinations

from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow

from verify_primitive_cyclic_branch_seed import cyclic_lift, native_triangulation


EDGE_PAIRS = list(combinations(range(4), 2))
FORWARD = (1, 3, 2, 0)
REVERSE = (0, 2, 3, 1)
RIGHT_END = (2, 0, 1, 3)


def block_chain(degrees):
    graph = {}
    sizes = [10 * degree for degree in degrees]
    palettes = [FORWARD, FORWARD, REVERSE, RIGHT_END]
    assert len(degrees) == len(palettes)
    for block, (degree, palette) in enumerate(zip(degrees, palettes)):
        n = sizes[block]
        for vertex in range(2 * n):
            graph[block, vertex] = [None] * 4
        for old_colour, row in enumerate(cyclic_lift(degree)):
            colour = palette[old_colour]
            for black, white in enumerate(row):
                u, v = (block, black), (block, n + white)
                graph[u][colour], graph[v][colour] = v, u
    for i in range(len(sizes) - 1):
        leaving = graph.pop((i, sizes[i]))
        entering = graph.pop((i + 1, 0))
        for c, (u, v) in enumerate(zip(leaving, entering)):
            graph[u][c], graph[v][c] = v, u
    black = sorted((i, x) for i, x in graph if x < sizes[i])
    white = sorted(set(graph) - set(black))
    white_idx = {key: i for i, key in enumerate(white)}
    rows = [[white_idx[graph[key][c]] for key in black] for c in range(4)]
    left_alt = black.index((0, 0))
    right_alt = len(black) + white_idx[len(sizes) - 1, sizes[-1]]
    return rows, left_alt, right_alt


def binary_voltage(mesh, branch, n):
    # Poincare-dual spanning chain over F_2. Each variable is a black facet.
    equations = [0] * mesh.countEdges()
    for u in range(n):
        chamber = mesh.tetrahedron(u)
        for c in range(4):
            for k, pair in enumerate(EDGE_PAIRS):
                if c not in pair:
                    equations[chamber.edge(k).index()] ^= 1 << (4 * u + c)
    basis = {}
    for i, mask in enumerate(equations):
        rhs = int(i in branch)
        while mask:
            pivot = mask.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = mask, rhs
                break
            other, value = basis[pivot]
            mask, rhs = mask ^ other, rhs ^ value
        else:
            assert rhs == 0
    solution = 0
    for p, (mask, rhs) in sorted(basis.items()):
        if (mask & solution).bit_count() % 2 != rhs:
            solution |= 1 << p
    assert {i for i, eq in enumerate(equations)
            if (eq & solution).bit_count() % 2} == branch
    return solution


def check_all_cuts(rows):
    n = len(rows[0])
    edges = [(black, n + white) for row in rows for black, white in enumerate(row)]
    assert len(set(edges)) == 4 * n
    size = 2 * n
    # Force the edge incident with chamber 0 and an arbitrary disjoint edge
    # onto opposite shores. If 0 had all four edges crossing, any other
    # vertex on its shore would belong to a component with an additional
    # crossing (the graph is connected). The far shore must contain an
    # internal edge since two independent vertices alone have boundary 8.
    a, b = zip(*edges)
    source, target = list(a + b), list(b + a)
    index = {edge: i for i, edge in enumerate(edges)}
    weights = [1] * len(source)
    def weight(edge, value):
        i = index[edge]
        weights[i] = weights[i + len(edges)] = value
    tested = 0
    for root_edge in (edge for edge in edges if edge[0] == 0):
        weight(root_edge, 5)
        for other in edges:
            if other[0] == 0 or other[1] == root_edge[1]:
                continue
            weight(other, 5)
            capacities = csr_matrix((weights, (source, target)), shape=(size, size))
            assert maximum_flow(capacities, 0, other[0]).flow_value > 4
            weight(other, 1)
            tested += 1
        weight(root_edge, 1)
    return tested


def main():
    rows, left_alt, right_alt = block_chain([2, 2, 2, 2])
    mesh = native_triangulation(rows)
    n = len(rows[0])
    assert mesh.size() == 154 and mesh.isValid() and mesh.countVertices() == 4
    def edge_at(tet, pair):
        return mesh.tetrahedron(tet).edge(EDGE_PAIRS.index(pair)).index()
    branch = {edge_at(left_alt, p) for p in [(0, 1), (1, 2), (0, 3)]}
    branch.add(edge_at(right_alt, (2, 3)))
    assert len(branch) == 4
    voltage = binary_voltage(mesh, branch, n)
    lifted = [
        [2 * w + (s ^ ((voltage >> (4 * u + c)) & 1))
         for u, w in enumerate(row) for s in range(2)]
        for c, row in enumerate(rows)
    ]
    cover = native_triangulation(lifted)
    assert cover.isValid() and cover.isClosed() and cover.isOrientable()
    assert cover.countVertices() == 4 and cover.size() == 308
    group = cover.fundamentalGroup()
    group.simplify()
    assert group.countGenerators() == 0
    tested = check_all_cuts(lifted)
    print(f'{mesh.size()} base chambers; {cover.size()} lifted chambers; four sphere links.')
    print(f'Trivial full fundamental group; all {tested} constrained cut tests passed.')


if __name__ == '__main__':
    main()
