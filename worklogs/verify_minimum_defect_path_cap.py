"""Check minimal two-chord caps, rank-selected counts, and the overlap weights."""

from collections import Counter
from itertools import combinations, pairwise, product

from verify_random_root_collar import triangulate


def axial_edges(path):
    return {tuple(sorted(pair)) for pair in pairwise(path)}


def join(left, right):
    return {(*e, *f) for e, f in product(left, right)}


def check(h):
    assert h >= 3 and h % 2
    paths = []
    for first in (0, 2):
        a, b = first, first + 1
        short = [(a, 1), (b, 0), (a, 0), (b, 1)]
        long = [
            short[0],
            *((a + j % 2, 2 + (j - 1) // 2) for j in range(1, h)),
            short[-1],
        ]
        paths.append(
            (
                axial_edges(short),
                axial_edges(long),
                {tuple(sorted((short[0], short[-1])))},
            )
        )
    (u, i, x), (v, j, y) = paths
    original = join(u, v | j) | join(i, v)
    cap = join(x, j) | join(i, y) | join(x, y)
    closed = original | cap
    assert len(original) == 6 * h + 9 and len(cap) == 2 * h + 1
    assert len(closed) == 8 * h + 10

    for facets, boundary in ((original, True), (cap, True), (closed, False)):
        mesh = triangulate(facets)
        assert mesh.isBall() if boundary else mesh.isSphere()
        assert mesh.countBoundaryTriangles() == (4 * h if boundary else 0)
    assert mesh.countVertices() == 2 * h + 6
    assert 2 * mesh.size() + 24 - 7 * mesh.countVertices() == 2 * h + 2

    edges = {pair for row in closed for pair in combinations(row, 2)}
    vertices = set.union(*(set(row) for row in closed))
    for color in range(4):
        keep = {a for a in vertices if a[0] != color}
        selected = [pair for pair in edges if set(pair) <= keep]
        assert len(selected) - 3 * len(keep) + 6 == (h + 1) // 2
    boundary_vertices = [
        sorted(a for a in vertices if a[0] == c and a[1] > 0) for c in range(4)
    ]
    possible = {
        row
        for row in product(*boundary_vertices)
        if all(pair in edges for pair in combinations(row, 2))
    }
    assert possible == cap

    # All weights have denominator 16. Each sampled tetrahedron has capacity 16.
    weight = Counter()
    for block, positions in ((join(i, v | y), (0, 1)), (join(u | x, j), (2, 3))):
        for row in block:
            for c in positions:
                weight[row[c]] += 7
    root = tuple((c, 0) for c in range(4))
    for row in join(u, v) - {root}:
        new = [a for a in row if a[1] > 0]
        assert len(new) in (1, 2)
        for a in new:
            weight[a] += 16 // len(new)
    assert all(w == (60 if a[1] == 1 else 56) for a, w in weight.items())
    assert set(weight) == vertices - set(root)
    print(f"h={h}, sphere={len(closed)}, cap={len(cap)}, defect={2 * h + 2}")


if __name__ == "__main__":
    for length in (3, 5, 9, 17):
        check(length)
