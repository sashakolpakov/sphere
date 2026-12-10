"""Exact matrix and anonymous core-basis checks for crosscap pair twists.

Run with standard Python and assertions enabled:
    python3 -B worklogs/verify_crosscap_pair_twist_graphs.py
    python3 -B worklogs/verify_crosscap_pair_twist_graphs.py --max-vertices 8

For a simple cubic graph G, put a_i=x_i+y_i and l_i=x_i*-y_i*.
The edge ij contributes N_ij=(a_i+a_j)(l_i+l_j).  All products
N_e N_f vanish, including e=f.  Thus the integral transvections commute,
their product is A=I+sum N_e, and A^-1=I-sum N_e.

The independent closed formula uses the signless Laplacian K of G:
each (i,j) block of A-I is K_ij [[1,-1],[1,-1]].  On a diagonal
block A has absolute entries 4,3,3,2.  An off-diagonal block is all
absolute ones exactly for graph edges, and otherwise zero.  Consequently
the bipartite graph of entries of absolute value >=2 consists of K_2,2
components.  These recover the paired row and column bases without
knowing names, orientations, or their original orders.  Absolute-one
blocks then recover G.  The same argument applies to A^-1 and A^T.

For any symmetric integral linking matrix L, set Q=3L+I and
M=I+sum a_i Q_ij l_j.  Nonzero entries modulo three form one three-edge
path on two rows and two columns per vertex.  This registers the pairs
even with arbitrary signed diagonal framings or isolated vertices.
Every off-diagonal block has four absolute entries 3|L_ij|.  The general
decoder returns the anonymous absolute off-diagonal matrix, not its signs
or diagonal framings.  No string-link realizability is tested.

The default exhausts labelled simple cubic graphs through six vertices,
including disconnected graphs when available, and adds larger fixtures.
It checks all 720 factor orders for K4 and systematic independent signed
row/column renamings.  The displayed block proof, not the finite tests,
justifies arbitrary sizes and renamings.  Mixed individual twist signs
are a deliberate negative control: the stated threshold decoder is not
claimed for those matrices.  This program certifies algebra and graph
readout only; it constructs no surface, handlebody, or sphere.
"""

import argparse
from collections import Counter, deque
from itertools import combinations, permutations, product


def identity(size):
    return {(i, i): 1 for i in range(size)}


def add(left, right, scale=1):
    result = left.copy()
    for key, value in right.items():
        result[key] = result.get(key, 0) + scale * value
        if not result[key]:
            del result[key]
    return result


def multiply(left, right):
    by_row = {}
    for (row, col), value in right.items():
        by_row.setdefault(row, []).append((col, value))
    result = Counter()
    for (row, middle), value in left.items():
        for col, other in by_row.get(middle, ()):
            result[row, col] += value * other
    return {key: value for key, value in result.items() if value}


def edge_increment(edge):
    """Literal outer product, independently of the Laplacian formula."""
    slots = tuple(2 * vertex + side for vertex in edge for side in range(2))
    return {(row, col): (-1 if col % 2 else 1) for row in slots for col in slots}


def check_graph(vertices, edges):
    if vertices < 4 or len(set(edges)) != len(edges):
        raise ValueError("Expected a simple cubic graph")
    degree = [0] * vertices
    for left, right in edges:
        if not 0 <= left < right < vertices:
            raise ValueError("Edges must be distinct ordered pairs of vertices")
        degree[left] += 1
        degree[right] += 1
    if degree != [3] * vertices:
        raise ValueError("Expected degree three at every vertex")


def laplacian_matrix(vertices, edges, sign=1):
    """Independent direct block formula, including the identity entries."""
    laplacian = Counter()
    for left, right in edges:
        laplacian[left, left] += 1
        laplacian[right, right] += 1
        laplacian[left, right] += 1
        laplacian[right, left] += 1
    result = identity(2 * vertices)
    for (left, right), value in laplacian.items():
        for row_side, col_side in product(range(2), repeat=2):
            key = (2 * left + row_side, 2 * right + col_side)
            result[key] = result.get(key, 0) + sign * value * (1 - 2 * col_side)
            if not result[key]:
                del result[key]
    return result


def paired_components(size, matrix, selected):
    """Find two-row/two-column components of a selected entry graph."""
    if (
        size < 2
        or size % 2
        or any(
            not (0 <= row < size and 0 <= col < size and isinstance(value, int))
            for (row, col), value in matrix.items()
        )
    ):
        raise ValueError("Invalid square integer matrix")
    adjacency = [set() for _ in range(2 * size)]
    for (row, col), value in matrix.items():
        if selected(value):
            adjacency[row].add(size + col)
            adjacency[size + col].add(row)
    components, unseen = [], set(range(2 * size))
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        queue, component = deque([root]), {root}
        while queue:
            for neighbour in adjacency[queue.popleft()]:
                if neighbour not in component:
                    component.add(neighbour)
                    unseen.remove(neighbour)
                    queue.append(neighbour)
        rows = tuple(sorted(x for x in component if x < size))
        cols = tuple(sorted(x - size for x in component if x >= size))
        if len(rows) != 2 or len(cols) != 2:
            raise ValueError(
                "An entry component does not register two rows and columns"
            )
        components.append((rows, cols))
    return tuple(sorted(components))


def decode(size, matrix):
    """Recover an anonymous cubic graph from heavy-entry components only."""
    components = paired_components(size, matrix, lambda value: abs(value) >= 2)
    for rows, cols in components:
        if sorted(abs(matrix.get((r, c), 0)) for r in rows for c in cols) != [
            2,
            3,
            3,
            4,
        ]:
            raise ValueError("Incorrect diagonal block")
    directed = set()
    for i, (rows, _) in enumerate(components):
        for j, (_, cols) in enumerate(components):
            if i == j:
                continue
            values = {abs(matrix.get((r, c), 0)) for r in rows for c in cols}
            if values == {1}:
                directed.add((i, j))
            elif values != {0}:
                raise ValueError("An off-diagonal block is neither zero nor unit")
    if any((j, i) not in directed for i, j in directed):
        raise ValueError("Decoded adjacency is not symmetric")
    edges = tuple(sorted((i, j) for i, j in directed if i < j))
    check_graph(len(components), edges)
    return components, edges


def folded_linking_matrix(linking):
    """Build I+U(3L+I)V for a nonempty symmetric integral matrix L."""
    vertices = len(linking)
    if not vertices or any(len(row) != vertices for row in linking):
        raise ValueError("Expected a nonempty square linking matrix")
    if any(
        not isinstance(linking[i][j], int) or linking[i][j] != linking[j][i]
        for i, j in product(range(vertices), repeat=2)
    ):
        raise ValueError("Expected a symmetric integral linking matrix")
    result = identity(2 * vertices)
    for i, j in product(range(vertices), repeat=2):
        coefficient = 3 * linking[i][j] + (i == j)
        block = {
            (2 * i + row, 2 * j + col): 1 - 2 * col
            for row, col in product(range(2), repeat=2)
        }
        result = add(result, block, coefficient)
    return result


def decode_mod_three(size, matrix):
    """Return registered anonymous pairs and the absolute off-diagonal L.

    Independent signed row/column permutations are allowed.  Zero edges
    and isolated vertices are retained.  Returned diagonal entries are
    zero by convention; no recovery of framings or linking signs is claimed.
    """
    components = paired_components(size, matrix, lambda value: value % 3 != 0)
    for rows, cols in components:
        if sum(matrix.get((r, c), 0) % 3 != 0 for r in rows for c in cols) != 3:
            raise ValueError("A residue component is not a three-edge path")
    weights = [[0] * len(components) for _ in components]
    for i, (rows, _) in enumerate(components):
        for j, (_, cols) in enumerate(components):
            if i == j:
                continue
            values = {abs(matrix.get((r, c), 0)) for r in rows for c in cols}
            if len(values) != 1 or next(iter(values)) % 3:
                raise ValueError(
                    "Off-diagonal absolute entries are not equal multiples of three"
                )
            weights[i][j] = next(iter(values)) // 3
    if any(
        weights[i][j] != weights[j][i]
        for i, j in product(range(len(weights)), repeat=2)
    ):
        raise ValueError("Decoded absolute matrix is not symmetric")
    return components, tuple(tuple(row) for row in weights)


def rename(matrix, row_order, col_order, row_signs, col_signs):
    """Orders give old indices at new indices; signs are fully independent."""
    old_rows = {old: new for new, old in enumerate(row_order)}
    old_cols = {old: new for new, old in enumerate(col_order)}
    return {
        (old_rows[row], old_cols[col]): value
        * row_signs[old_rows[row]]
        * col_signs[old_cols[col]]
        for (row, col), value in matrix.items()
    }


def verify_readout(vertices, edges, matrix, row_order, col_order, rs, cs):
    transformed = rename(matrix, row_order, col_order, rs, cs)
    components, recovered = decode(2 * vertices, transformed)
    old_vertices = []
    for rows, cols in components:
        row_vertices = {row_order[row] // 2 for row in rows}
        col_vertices = {col_order[col] // 2 for col in cols}
        assert len(row_vertices) == 1 and row_vertices == col_vertices
        old_vertices.append(next(iter(row_vertices)))
    pulled_back = {
        tuple(sorted((old_vertices[left], old_vertices[right])))
        for left, right in recovered
    }
    assert pulled_back == set(edges)


def orders_and_signs(size):
    straight = tuple(range(size))
    orders = (
        straight,
        straight[::-1],
        straight[1::2] + straight[::2],
        straight[3:] + straight[:3],
    )
    signs = (
        (1,) * size,
        tuple(1 - 2 * (i % 2) for i in range(size)),
        tuple(1 - 2 * ((i // 2) % 2) for i in range(size)),
    )
    return orders, signs


def cubic_graphs(vertices):
    """Exhaustive labelled simple cubic graphs, without connectivity filtering."""
    degree = [0] * vertices
    edges = []

    def visit(vertex):
        if vertex == vertices:
            if degree == [3] * vertices:
                yield tuple(edges)
            return
        need = 3 - degree[vertex]
        available = [x for x in range(vertex + 1, vertices) if degree[x] < 3]
        for targets in combinations(available, need):
            for target in targets:
                degree[target] += 1
                edges.append((vertex, target))
            degree[vertex] = 3
            if all(3 - degree[x] <= vertices - vertex - 2 for x in available):
                yield from visit(vertex + 1)
            degree[vertex] -= need
            for target in reversed(targets):
                degree[target] -= 1
                assert edges.pop() == (vertex, target)

    yield from visit(0)


def fixtures():
    yield (
        8,
        tuple(
            (i, i ^ (1 << bit))
            for i in range(8)
            for bit in range(3)
            if i < i ^ (1 << bit)
        ),
    )
    yield (
        8,
        tuple(
            (base + i, base + j)
            for base in (0, 4)
            for i, j in combinations(range(4), 2)
        ),
    )
    for half in (5, 7):
        edges = {(i, i + half) for i in range(half)}
        edges.update(
            tuple(sorted((base + i, base + (i + 1) % half)))
            for base in (0, half)
            for i in range(half)
        )
        yield 2 * half, tuple(sorted(edges))
    edges = {(i, i + 5) for i in range(5)}
    edges.update(tuple(sorted((i, (i + 1) % 5))) for i in range(5))
    edges.update(tuple(sorted((5 + i, 5 + (i + 2) % 5))) for i in range(5))
    yield 10, tuple(sorted(edges))


def verify_graph(vertices, edges, exhaustive_orders, counts):
    check_graph(vertices, edges)
    size = 2 * vertices
    eye = identity(size)
    increments = [edge_increment(edge) for edge in edges]
    for left, right in product(increments, repeat=2):
        assert not multiply(left, right)
        counts["zero products"] += 1
    total = {}
    for increment in increments:
        total = add(total, increment)
    forward, backward = add(eye, total), add(eye, total, -1)
    assert forward == laplacian_matrix(vertices, edges)
    assert backward == laplacian_matrix(vertices, edges, -1)
    assert multiply(forward, backward) == eye == multiply(backward, forward)
    edge_orders = (
        permutations(range(len(edges)))
        if exhaustive_orders
        else (tuple(range(len(edges))), tuple(reversed(range(len(edges)))))
    )
    for order in edge_orders:
        actual, undo = eye, eye
        for index in order:
            actual = multiply(actual, add(eye, increments[index]))
            undo = multiply(add(eye, increments[index], -1), undo)
        assert actual == forward and undo == backward
        counts["factor orders"] += 1
    for scale in (-3, 0, 2):
        assert multiply(add(eye, total, scale), add(eye, total, -scale)) == eye
    orders, signs = orders_and_signs(size)
    for matrix in (
        forward,
        backward,
        {(col, row): value for (row, col), value in forward.items()},
    ):
        for row_order, col_order in product(orders, repeat=2):
            for rs, cs in product(signs, repeat=2):
                verify_readout(vertices, edges, matrix, row_order, col_order, rs, cs)
                counts["signed readouts"] += 1
    counts["graphs"] += 1


def negative_control():
    edges = tuple(combinations(range(4), 2))
    matrix = identity(8)
    for index, edge in enumerate(edges):
        matrix = add(matrix, edge_increment(edge), -1 if index == 0 else 1)
    try:
        decode(8, matrix)
    except ValueError:
        return
    raise AssertionError("Mixed edge signs should fail this threshold certificate")


def linking_samples():
    for framing in (-100, -3, -1, 0, 1, 3, 100):
        yield ((framing,),)
    for left, right, edge in product(range(-2, 3), repeat=3):
        yield ((left, edge), (edge, right))
    yield ((0, 0, 0),) * 3
    yield ((-7, 0, -2, 0), (0, 11, 0, 0), (-2, 0, 0, 3), (0, 0, 3, -9))


def verify_linking(linking, counts):
    vertices, size = len(linking), 2 * len(linking)
    eye = identity(size)
    forward = folded_linking_matrix(linking)
    increment = add(forward, eye, -1)
    assert not multiply(increment, increment)
    backward = add(eye, increment, -1)
    assert multiply(forward, backward) == eye == multiply(backward, forward)
    orders, signs = orders_and_signs(size)
    for matrix in (forward, backward, {(c, r): v for (r, c), v in forward.items()}):
        for row_order, col_order in product(orders, repeat=2):
            for rs, cs in product(signs, repeat=2):
                transformed = rename(matrix, row_order, col_order, rs, cs)
                components, weights = decode_mod_three(size, transformed)
                assert len(components) == vertices
                originals = []
                for rows, cols in components:
                    old_rows = {row_order[row] // 2 for row in rows}
                    old_cols = {col_order[col] // 2 for col in cols}
                    assert len(old_rows) == 1 and old_rows == old_cols
                    originals.append(next(iter(old_rows)))
                assert weights == tuple(
                    tuple(
                        0 if i == j else abs(linking[left][right])
                        for j, right in enumerate(originals)
                    )
                    for i, left in enumerate(originals)
                )
                counts["mod-three readouts"] += 1
    counts["linking matrices"] += 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-vertices", type=int, choices=(4, 6, 8), default=6)
    args = parser.parse_args()
    counts, census = Counter(), {}
    for vertices in range(4, args.max_vertices + 1, 2):
        census[vertices] = 0
        for edges in cubic_graphs(vertices):
            verify_graph(vertices, edges, vertices == 4, counts)
            census[vertices] += 1
    assert census[4] == 1
    if 6 in census:
        assert census[6] == 70
    if 8 in census:
        assert census[8] == 19355
    for vertices, edges in fixtures():
        verify_graph(vertices, edges, False, counts)
    negative_control()
    for linking in linking_samples():
        verify_linking(linking, counts)
    print("Labelled cubic graph census:", census)
    print("Exact checks:", dict(counts))
    print("PASS: matrix identities and anonymous graph inverse; no topology tested.")


if __name__ == "__main__":
    main()
