"""Check graphic pin choices, signed winding weights, and actual nested-bigon schedules."""

from collections import Counter
from functools import lru_cache
from itertools import combinations

from verify_adaptive_cycle_certificates import compose, length
from verify_batched_rotation_faces import UnionFind
from verify_clock_cycle_substitution import cycles, inverse
from verify_four_meridians_on_product_trees import determinant
from verify_one_cheap_chord_order import eliminates, toggle


def crossing_pairs(circle, dimers):
    position = {name: i for i, name in enumerate(circle)}
    spans = [sorted((position[a], position[b])) for a, b in dimers]
    return [
        (i, j) for i, j in combinations(range(len(spans)), 2)
        if (spans[i][0] < spans[j][0] < spans[i][1]) !=
           (spans[i][0] < spans[j][1] < spans[i][1])
    ]


def incidence(vertices, edges, winding):
    columns = []
    for tail, head, weight in edges:
        vector = [0] * vertices
        vector[tail] -= 1
        vector[head] += 1
        column = vector[1:]
        if winding:
            column.append(weight)
        columns.append(column)
    return columns


def compatible_determinant(vertices, edges, crossings, winding=False):
    columns = incidence(vertices, edges, winding)
    rank = vertices - 1 + int(winding)

    @lru_cache(maxsize=None)
    def gram(omitted):
        remaining = [col for i, col in enumerate(columns) if not (omitted >> i & 1)]
        matrix = [
            [sum(col[a] * col[b] for col in remaining) for b in range(rank)]
            for a in range(rank)
        ]
        return determinant(matrix)

    # A bad event excludes both ends of one crossing from the pin set.
    coefficients = {0: 1}
    for i, j in crossings:
        pair = (1 << i) | (1 << j)
        updated = Counter(coefficients)
        for omitted, c in coefficients.items():
            updated[omitted | pair] -= c
        coefficients = {omitted: c for omitted, c in updated.items() if c}
    return sum(c * gram(omitted) for omitted, c in coefficients.items())


def tree_or_winding(vertices, edges, pins, winding):
    """Independent connectedness and signed-cycle check using a spanning tree."""
    forest = UnionFind(vertices)
    neighbors = [[] for _ in range(vertices)]
    extras = []
    for i in pins:
        a, b, w = edges[i]
        if forest.join(a, b):
            neighbors[a].append((b, w))
            neighbors[b].append((a, -w))
        else:
            extras.append((a, b, w))
    if len({forest.root(i) for i in range(vertices)}) != 1:
        return 0
    if not winding:
        assert not extras
        return 1
    assert len(extras) == 1
    potential = {0: 0}
    stack = [0]
    while stack:
        a = stack.pop()
        for b, w in neighbors[a]:
            if b not in potential:
                potential[b] = potential[a] + w
                stack.append(b)
    a, b, w = extras[0]
    return abs(w + potential[a] - potential[b])


def check_graph(vertices, edges, crossings, winding=False):
    rank = vertices - 1 + int(winding)
    columns = incidence(vertices, edges, winding)
    weights = {}
    for pins in combinations(range(len(edges)), rank):
        matrix = [[columns[i][r] for i in pins] for r in range(rank)]
        weight = tree_or_winding(vertices, edges, pins, winding)
        assert abs(determinant(matrix)) == weight
        if weight and all(i in pins or j in pins for i, j in crossings):
            weights[pins] = weight
    square_sum = sum(weight * weight for weight in weights.values())
    assert square_sum == compatible_determinant(vertices, edges, crossings, winding)
    return weights


def graph_fixtures():
    # Loops, parallel edges, mixed orientations and a non-unit winding.
    vertices = 4
    edges = [
        (0, 1, 2), (2, 1, -1), (2, 3, 3), (3, 0, -2),
        (0, 2, 0), (0, 1, -1), (2, 2, 2),
    ]
    k = len(edges)
    dimers = [(i, i + k) for i in range(k)]
    circles = [
        list(range(k)) + list(reversed(range(k, 2 * k))),
        list(range(2 * k)),
        [0, 1, 3, 4, 10, 7, 8, 2, 5, 6, 12, 13, 9, 11],
    ]
    totals = []
    for circle in circles:
        crossings = crossing_pairs(circle, dimers)
        for winding in (False, True):
            weights = check_graph(vertices, edges, crossings, winding)
            totals.append((len(crossings), winding, len(weights), sum(w*w for w in weights.values())))
    assert any(0 < cross < k * (k-1) // 2 and count > 0 for cross, _, count, _ in totals)
    assert any(winding and squares > count > 0 for _, winding, count, squares in totals)
    assert any(cross and count == 0 for cross, _, count, _ in totals)
    return totals


def successor(circle):
    p = [0] * len(circle)
    for j, i in enumerate(circle):
        p[i] = circle[(j+1) % len(circle)]
    return p


def intervals_graph(k, starts):
    # The free prefix variables at gaps i and i+3 are identified by the relator.
    gaps = UnionFind(k+1)
    for i in starts:
        assert gaps.join(i, i+3)
    roots = sorted({gaps.root(i) for i in range(k+1)})
    v = [roots.index(gaps.root(i)) for i in range(k+1)]
    edges = [(v[i], v[i+1], 0) for i in range(k)]
    return len(roots), edges


def check_nested():
    inputs = completions = nontrivial_crossings = 0
    for k in range(3, 8):
        dimers = [(i, k+i) for i in range(k)]
        circle = [*range(k), *reversed(range(k, 2*k)), 2*k]
        start = successor(circle)
        midpoint = toggle(range(2*k+1), dimers)
        assert length(compose(inverse(midpoint), start)) == k
        for mask in range(1, 1 << (k-2)):
            begins = [i for i in range(k-2) if mask >> i & 1]
            vertices, edges = intervals_graph(k, begins)
            assert vertices == k + 1 - len(begins)
            # All length-three cuts except the last one are restored in place.
            # Test the in-place last move, then every possible reinsertion gap.
            p = start
            signed_words = []
            for i in begins:
                left = inverse(p)[i]
                right = i+2
                split = toggle(p, [(left, right)])
                assert [i, i+1, i+2] in cycles(split)
                signed_words.append((i+1, i+2, i+3))
                p = toggle(split, [(left, right)])
                assert p == start
            for target in circle:
                if target in (i, i+1, i+2):
                    continue
                r = toggle(split, [(right, target)])
                r_order, = cycles(r)
                cross = crossing_pairs(r_order, dimers)
                allowed = check_graph(vertices, edges, cross)
                inputs += 1
                for pins in allowed:
                    q = r
                    for j in pins:
                        dart, mate = dimers[j]
                        pred = inverse(q)[dart]
                        isolated = toggle(q, [(pred, dart)])
                        assert isolated[dart] == dart
                        q = toggle(isolated, [(dart, mate)])
                    assert len(cycles(q)) == 1
                    assert length(compose(inverse(midpoint), q)) == k
                    # Bigon rows first set a_{k+j}=a_j^-1; the extra name is pinned by X.
                    words = signed_words + [(j+1,) for j in pins]
                    assert eliminates(words, set(range(1,k+1)))
                    completions += 1
                    nontrivial_crossings += bool(cross)
    assert nontrivial_crossings > 0
    return inputs, completions, nontrivial_crossings


if __name__ == '__main__':
    print('Graph fixtures (crossings, winding, count, squared weight):', graph_fixtures())
    print('Nested prefixes, verified completions, completions with crossings:', check_nested())
