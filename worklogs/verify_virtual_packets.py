"""Exact checks for virtual packet links, the order average and pivot costs."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations, product
from math import comb

# Scale L, coefficient t, cap b, corrections c indexed by link degree.
COEFFICIENTS = {
    4: (72, 60, 144, (4, 3, 0, 0)),
    5: (100, 59, 212, (5, 3, 3, 0, 0)),
    6: (10000, 6337, 25135, (419, 243, 206, 204, 0, 0)),
}


def canonical(n, edges):
    """A degree ordered representative, minimizing over ties."""
    degrees = Counter(v for e in edges for v in e)
    blocks = [[v for v in range(n) if degrees[v] == d] for d in range(n)]
    candidates = []
    for order in product(*(permutations(block) for block in blocks if block)):
        rename = {v: j for j, v in enumerate(sum(order, ()))}
        candidates.append(
            tuple(sorted(tuple(sorted((rename[x], rename[y]))) for x, y in edges))
        )
    return min(candidates)


def extend(n, smaller):
    return {
        canonical(n, edges + tuple((v, n - 1) for v in range(n - 1) if mask >> v & 1))
        for edges in smaller
        for mask in range(1 << (n - 1))
    }


@cache
def probability(n, k, m, r):
    # One particular choice of k vertices and r of the m induced edges.
    # Integral s^(2k+r) (1-s²)^(n-k) (1-s)^(m-r) ds on [0,1].
    return sum(
        F((-1) ** (i + j) * comb(n - k, i) * comb(m - r, j), 2 * k + r + 2 * i + j + 1)
        for i in range(n - k + 1)
        for j in range(m - r + 1)
    )


def component_count(vertices, edges):
    root = {i: i for i in vertices}
    for i, j in edges:
        a, b = root[i], root[j]
        if a != b:
            for v, col in root.items():
                if col == b:
                    root[v] = a
    return len(set(root.values()))


def order_average(n, edges):
    expectation, total = F(0), F(0)
    for mask in range(1 << n):
        selected = {i for i in range(n) if mask >> i & 1}
        internal = [e for e in edges if selected.issuperset(e)]
        for r in range(len(internal) + 1):
            prob = probability(n, len(selected), len(internal), r)
            assert prob > 0
            expectation += prob * sum(
                component_count(selected, sub) for sub in combinations(internal, r)
            )
            total += comb(len(internal), r) * prob
    assert total == 1
    return expectation


def test_link(n, edges):
    # A literal system of signed triangles with link J_x equal to this graph.
    # Also give each y_i,z_i a common extra neighbor, producing a length-two
    # path in the second join forest even when the link has no edges.
    a, b = -2, -1
    triangles = []
    for i in range(n):
        triangles.extend([(a, b, i), (a, i, n + i), (b, i, n + i)])
    for i, j in edges:
        triangles.extend([(a, i, j), (b, i, j)])
        signed = Counter()
        for phase, tri in enumerate(combinations((a, b, i, j), 3)):
            for step, name in enumerate(combinations(tri, 2)):
                signed[name] += (-1) ** (phase + step)
        assert len(signed) == 6 and not any(signed.values())

    supports = {frozenset(combinations(tri, 2)) for tri in triangles}
    degree = Counter(v for s in supports for v in s)
    x = (a, b)
    merge = {(b, i): (a, i) for i in range(n)}
    compressed = {
        frozenset(merge.get(label, label) for label in t)
        for t in supports
        if x not in t
    }
    assert all(len(t) == 3 for t in compressed)
    for i in range(n):
        y, z = (a, i), (b, i)
        pairs = [tuple(t - {y}) for t in compressed if y in t]
        p = sum(i in e for e in edges)
        assert len(pairs) == degree[y] + degree[z] - 2 - p
        vertices = {v for e in pairs for v in e}
        assert component_count(vertices, pairs) + len(pairs) == len(vertices)
        assert 1 + n + 1 + len(pairs) == degree[x] + degree[y] + degree[z] - p


def local_certificates():
    graphs = {()}
    maxima = {h: F(0) for h in COEFFICIENTS}
    for n in range(1, 7):
        graphs = extend(n, graphs)
        assert len(graphs) == (1, 2, 4, 11, 34, 156)[n - 1]
        for edges in graphs:
            test_link(n, edges)
            degrees = Counter(v for e in edges for v in e)
            avg = order_average(n, edges)
            for h, (scale, t, cap, correction) in COEFFICIENTS.items():
                if n <= h:
                    lhs = (
                        t * avg
                        + F(scale * n, 3)
                        + sum(
                            correction[degrees[i]] * (2 * h + 2 + degrees[i] - 3 * n)
                            for i in range(n)
                        )
                    )
                    assert lhs <= cap, (h, n, edges, lhs)
                    maxima[h] = max(maxima[h], lhs)
    for h, (scale, t, cap, correction) in COEFFICIENTS.items():
        assert min(correction) >= 0
        print(f"H={h}, maximum {maxima[h]} <= {cap}")
        defect = 2 - F(cap - t, scale)
        if h == 6:
            defect -= F(90, 100000)
        assert 1 / defect <= {4: F(6, 5), 5: F(100, 47), 6: F(42, 5)}[h]


def cost():
    prices = [F(15 - i, 2) for i in range(6)]
    bounds = [F(42, 5), 3, F(100, 47), F(3, 2), F(6, 5)]
    dual = [F(x, 1000000) for x in (4861, 8136, 10010, 12338, 14925)]
    rate = F(599, 4000)
    for j, price in enumerate(prices):
        coeff = rate * price + sum(
            dual[i] * (price if i < j else -bounds[i]) for i in range(5)
        )
        assert coeff >= 1
    assert rate - sum(b * c for b, c in zip(bounds, dual)) >= F(1, 40)
    print(f"rate {rate}, free-loss slack at least 1/40")


if __name__ == "__main__":
    local_certificates()
    cost()
