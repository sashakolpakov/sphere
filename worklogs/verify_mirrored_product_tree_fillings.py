"""Check the sphere-filling count on trees by transporting actual torus vectors.

Run python3 -B worklogs/verify_mirrored_product_tree_fillings.py.
D = 1 denotes an annular cuff and D = 2 a one-sided cuff.
"""

from collections import Counter
from itertools import product
from math import comb
from random import Random


def offsets(distance, centred_only=False):
    if distance == 2:
        return (-1, 1)
    return (0,) if centred_only else (-2, 0, 2)


def lattice_charts(external, edges):
    ports = [{} for _ in external]
    external_keys = []
    for v, cuffs in enumerate(external):
        for i, distance in enumerate(cuffs):
            key = ("cuff", i)
            ports[v][key] = distance
            external_keys.append((v, key))
    for e, (v, w, distance) in enumerate(edges):
        for i in (v, w):
            ports[i]["edge", e] = distance

    random = Random(45672)
    centres = []
    for piece in ports:
        assert len(piece) >= 3
        doubled = {
            i: (distance == 2) + 2 * random.randint(-3, 3)
            for i, distance in piece.items()
        }
        total = sum(doubled.values())
        assert total % 2 == 0
        doubled[next(iter(piece))] -= total
        centres.append(doubled)
    return ports, centres, external_keys


def gluing_matrix(source_centre, target_centre, distance, swap_fibres):
    # Both centres supplied doubled. Columns are the images of section and fibre.
    q = distance * source_centre // 2
    r = distance * target_centre // 2
    if not swap_fibres:
        assert (q + r) % distance == 0
        return -1, 0, -(q + r) // distance, 1
    assert (1 - q * r) % distance == 0
    a, b, c, d = -q, distance, (1 - q * r) // distance, r
    assert a * d - b * c == -1
    assert (a * distance + b * q, c * distance + d * q) == (0, 1)
    return a, b, c, d


def parent_order(n, edges, root):
    neighbours = [[] for _ in range(n)]
    for e, (v, w, _) in enumerate(edges):
        neighbours[v].append((w, e))
        neighbours[w].append((v, e))
    order = [root]
    parent = {root: None}
    for v in order:
        for w, e in neighbours[v]:
            if w not in parent:
                parent[w] = (v, e)
                order.append(w)
    assert len(order) == n and len(edges) == n - 1
    return order, parent


def counted_assignments(ports, parent, root, centred_only):
    ways = 1
    for v, piece in enumerate(ports):
        poly = Counter({0: 1})
        parent_key = ("edge", parent[v][1]) if v != root else None
        for key, distance in piece.items():
            if key == parent_key:
                continue
            terms = offsets(distance, centred_only)
            if key[0] == "edge":
                terms = (-2 // distance, 2 // distance)
            new = Counter()
            for exponent, coefficient in poly.items():
                for term in terms:
                    new[exponent + term] += coefficient
            poly = new
        if v == root:
            ways *= poly[2] + poly[-2]
        else:
            ways *= poly[2 // piece[parent_key]]
    return ways


def chart_reduction(ports, centres, matrices, order, parent, external_x):
    # In a solid torus capped on all but one cuff the meridian is (1, -sum x).
    section_sums = [sum(values) for values in external_x]
    for v in reversed(order[1:]):
        w, edge = parent[v]
        x = -section_sums[v]
        # Common neighbours must meet the second eigen-slope once, even
        # when the adjoining piece has the same fibre as this one.
        key = ("edge", edge)
        if ports[v][key] * abs(2 * x - centres[v][key]) != 2:
            return False
        a, b, c, d = matrices[edge, v]
        section, fibre = a + b * x, c + d * x
        if abs(section) != 1:
            return False
        section_sums[w] += fibre // section
    return abs(section_sums[order[0]]) == 1


def determinant(matrix):
    # Fraction-free elimination for an independent integral H_1 presentation.
    matrix = [row[:] for row in matrix]
    sign = previous = 1
    for i in range(len(matrix) - 1):
        pivot = next((j for j in range(i, len(matrix)) if matrix[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
            sign *= -1
        for j in range(i + 1, len(matrix)):
            for k in range(i + 1, len(matrix)):
                entry = matrix[j][k] * matrix[i][i] - matrix[j][i] * matrix[i][k]
                assert entry % previous == 0
                matrix[j][k] = entry // previous
        previous = matrix[i][i]
    return sign * matrix[-1][-1]


def homology_order(n, edges, matrices, external_x):
    # Variables are the n fibres and the 2 independent bank section curves per edge.
    size = n + 2 * len(edges)
    rows = [[0] * size for _ in range(size)]
    for v in range(n):
        rows[v][v] = -sum(external_x[v])
    for e, (v, w, _) in enumerate(edges):
        i, j = n + 2 * e, n + 2 * e + 1
        rows[v][i] += 1
        rows[w][j] += 1
        a, b, c, d = matrices[e, v]
        rows[i][i], rows[i][j], rows[i][w] = 1, -a, -c
        rows[j][v], rows[j][j], rows[j][w] = 1, -b, -d
    return abs(determinant(rows))


def check(external, edges, centred_only, swap_edges):
    n = len(external)
    ports, centres, external_keys = lattice_charts(external, edges)
    matrices = {}
    for e, (v, w, distance) in enumerate(edges):
        for source, target in ((v, w), (w, v)):
            matrices[e, source] = gluing_matrix(
                centres[source]["edge", e],
                centres[target]["edge", e],
                distance,
                e in swap_edges,
            )
    choices = [
        [(centres[v][k] + offset) // 2 for offset in offsets(ports[v][k], centred_only)]
        for v, k in external_keys
    ]
    trials = successes = homology_checks = 0
    for root in range(n):
        order, parent = parent_order(n, edges, root)
        predicted = counted_assignments(ports, parent, root, centred_only)
        if centred_only:
            odd = [sum(d == 2 for d in piece.values()) for piece in ports]
            analytic = 2 * comb(odd[root], odd[root] // 2 + 1)
            for v in order[1:]:
                analytic *= comb(odd[v] - 1, odd[v] // 2)
            assert predicted == analytic
        count = 0
        for values in product(*choices):
            external_x = [[] for _ in ports]
            for (v, _), x in zip(external_keys, values, strict=True):
                external_x[v].append(x)
            trials += 1
            if chart_reduction(ports, centres, matrices, order, parent, external_x):
                count += 1
                if count <= 12:
                    assert homology_order(n, edges, matrices, external_x) == 1
                    homology_checks += 1
        assert predicted == count, (external, edges, root, predicted, count)
        successes += count
    return trials, successes, homology_checks


def main():
    fixtures = [
        ([(2, 2, 2, 2, 1)], []),
        ([(2, 1), (1,), (2, 1)], [(0, 1, 2), (1, 2, 2)]),
        ([(2,), (2, 1), (2, 1), (2, 1)], [(0, i, 2) for i in (1, 2, 3)]),
        ([(2, 2), (2, 2), (2, 2), ()], [(3, i, 1) for i in (0, 1, 2)]),
        ([(1, 2), (2,), (2, 2)], [(0, 1, 2), (1, 2, 1)]),
        ([(1, 1), (1, 1), (1, 1), ()], [(3, i, 1) for i in (0, 1, 2)]),
    ]
    totals = [0, 0, 0]
    for external, edges in fixtures:
        modes = (False, True) if all(d == 2 for _, _, d in edges) else (False,)
        all_edges = frozenset(range(len(edges)))
        for swap_edges in {all_edges, frozenset(), frozenset(range(0, len(edges), 2))}:
            for centred_only in modes:
                result = check(external, edges, centred_only, swap_edges)
                totals = [a + b for a, b in zip(totals, result, strict=True)]
    print(f"Rooted external assignments checked: {totals[0]}")
    print(f"Certified sphere assignments: {totals[1]}")
    print(f"Independent integral homology checks: {totals[2]}")


if __name__ == "__main__":
    main()
