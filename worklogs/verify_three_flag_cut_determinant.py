"""Check the three projected cut matrices on joined and synthetic flag tables.

PYTHONPATH=/tmp/tetra-regina-runtime:worklogs python3 -B worklogs/verify_three_flag_cut_determinant.py
"""

from verify_bounded_return_homology_seeds import rank_q
from verify_common_flag_forest import common, connect, verify
from verify_flag_origami_realization import flag_matchings, regina
from verify_paired_polygon_hulls import determinant
from verify_universal_order_three_pin import components, cycles, mul


def head_side(labels, edges, selected):
    """The head side of a cut in a tree projected to these vertex labels."""
    _, tail, head = selected
    adjacent = {v: [] for v in labels}
    for edge in edges:
        if edge != selected:
            _, a, b = edge
            adjacent[labels[a]].append(labels[b])
            adjacent[labels[b]].append(labels[a])
    reached = {labels[head]}
    queue = [labels[head]]
    for v in queue:
        for w in adjacent[v]:
            if w not in reached:
                reached.add(w)
                queue.append(w)
    assert labels[tail] not in reached
    return [int(v in reached) for v in labels]


def check(rows, trees, expected_det):
    verify(rows, trees)
    sizes = [len(cycles(p)) for p in rows]
    n = len(rows[0])
    edges = [
        (i, tail, cycle[0])
        for i, x in enumerate(trees)
        for cycle in cycles(x)
        for tail in cycle[1:]
    ]
    assert len(edges) == n - 1
    columns = []
    for edge in edges:
        i = edge[0]
        same_colour = [e for e in edges if e[0] == i]
        h = head_side(components(rows[i]), same_colour, edge)
        f = head_side(range(n), edges, edge)
        x, clock = trees[i], mul(rows[i], trees[i])
        # Verify (I-L^-1)h = (I-X^-1)f in the site coordinates.
        assert all(h[j] - h[clock[j]] == f[j] - f[x[j]] for j in range(n))
        columns.append([h[b] - h[a] for _, a, b in edges])
    matrix = [list(row) for row in zip(*columns)]
    assert determinant(matrix) == expected_det

    for i, size in enumerate(sizes):
        own = [j for j, e in enumerate(edges) if e[0] == i]
        other = [j for j, e in enumerate(edges) if e[0] != i]
        assert all(matrix[j][k] == (j == k) for j in own for k in own)
        block = [[matrix[j][k] for k in own] for j in other]
        rank = rank_q(block, len(other), len(own))
        joins = components(rows[i], *(x for j, x in enumerate(trees) if i != j))
        assert rank == size - len(set(joins))

    dimension = len(edges)
    sym = [
        [matrix[j][k] + matrix[k][j] for k in range(dimension)]
        for j in range(dimension)
    ]
    defects = sum(
        any(j != k and x for k, x in enumerate(row)) for j, row in enumerate(sym)
    )
    positive = all(
        determinant([row[:k] for row in sym[:k]]) > 0 for k in range(1, dimension + 1)
    )
    difference = [
        [x - (j == k) for k, x in enumerate(row)] for j, row in enumerate(matrix)
    ]
    cut_rank = rank_q(difference, dimension, dimension)
    if positive and abs(expected_det) == 1:
        assert cut_rank <= 4 * defects
    return defects, cut_rank, positive


def main():
    trees = ((1, 0, 2, 3), (0, 2, 1, 3), (0, 1, 3, 2))
    identity_case = ((0, 3, 1, 2), (1, 0, 3, 2), (2, 0, 1, 3))
    one_changed_cut = ((0, 2, 3, 1), (3, 0, 2, 1), (2, 0, 1, 3))
    assert check(identity_case, trees, 1) == (0, 0, True)
    assert check(one_changed_cut, trees, 1) == (2, 1, True)
    for tri, signed_det in (
        (regina.Example3.threeSphere(), -1),
        (regina.Example3.lens(5, 2), 5),
        (regina.Example3.lens(7, 2), -7),
    ):
        raw = flag_matchings(tri)
        trees = common(raw, 1)
        result = check(connect(raw, trees), trees, signed_det)
        homology = tri.homology()
        order = 1
        for j in range(homology.countInvariantFactors()):
            order *= int(str(homology.invariantFactor(j)))
        assert homology.rank() == 0 and abs(signed_det) == order
        if tri.isSphere():
            assert not result[2]
        print(
            f"{tri.isoSig()}  determinant={signed_det}  defects, rank, positive={result}"
        )


if __name__ == "__main__":
    main()
