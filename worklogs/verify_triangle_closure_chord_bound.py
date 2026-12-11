"""Exact constants and finite checks for the weighted link-chord bound."""

from fractions import Fraction as Q
from itertools import combinations, permutations


def weight(degree):
    return Q(2, degree * (degree + 1) * (degree + 2))


def check_coefficient(high_multiplier, expected):
    degree = 1 + 6 * high_multiplier
    slope = weight(degree) - weight(degree + 1)
    intercept = degree * weight(degree) - (degree - 1) * weight(degree + 1)
    # w(n) >= A - (n - 1)v for every n, by decreasing consecutive differences.
    # Indeed w(n)-w(n+1) = 6/[n(n+1)(n+2)(n+3)].
    for n in range(1, 100):
        assert weight(n) - weight(n + 1) == Q(6, n * (n + 1) * (n + 2) * (n + 3))
        assert weight(n) >= intercept - (n - 1) * slope
    baseline = Q(2, 7)
    assert intercept * baseline - high_multiplier * slope * Q(12, 7) == baseline * weight(degree)
    # e/g <= 6/7 + 440 delta; (3t-e)/g <= 12/7 + 880 delta, modulo O(b/g).
    gap = baseline * weight(degree) / (1 + Q(440, 3) + intercept + 880 * high_multiplier * slope)
    assert baseline - gap == expected
    return gap


def rank(rows):
    """Row rank over the rationals by incremental echelon reduction."""
    basis = {}
    for row in rows:
        reduced = list(map(Q, row))
        for pivot, existing in sorted(basis.items()):
            factor = reduced[pivot]
            if factor:
                reduced = [a - factor * b for a, b in zip(reduced, existing)]
        pivot = next((i for i, value in enumerate(reduced) if value), None)
        if pivot is not None:
            factor = reduced[pivot]
            basis[pivot] = [value / factor for value in reduced]
    return len(basis)


def forest(vertices, edges):
    """Kruskal forest in the supplied edge order, including isolated vertices."""
    representative = {v: v for v in vertices}

    def root(v):
        while representative[v] != v:
            representative[v] = representative[representative[v]]
            v = representative[v]
        return v

    chosen = []
    for x, y in edges:
        left, right = root(x), root(y)
        if left != right:
            representative[left] = right
            chosen.append((x, y))
    return chosen


def bundle(z, x):
    return (z, x) if z < x else (x, z)


def triangle_rows(triangles, bundles):
    for x, y, z in triangles:
        boundary = {(x, y): 1, (y, z): 1, (x, z): -1}
        yield [boundary.get(edge, 0) for edge in bundles]


def check_complex(triangles):
    triangles = tuple(sorted(triangles))
    vertices = sorted({v for tri in triangles for v in tri})
    sides = [frozenset(combinations(tri, 2)) for tri in triangles]
    edges = sorted(set.union(*(set(tri_sides) for tri_sides in sides)))
    degrees = {edge: sum(edge in tri_sides for tri_sides in sides) for edge in edges}
    W, e, t = len(vertices), len(edges), len(triangles)
    boundary_rank = rank(triangle_rows(triangles, edges))
    nullity, bad = t - boundary_rank, e - boundary_rank
    assert W <= 2 * bad

    links = {}
    weighted_discount = Q(0)
    exact_isolated_expectation = Q(0)
    for z in vertices:
        nodes = {v for v in vertices if bundle(z, v) in degrees}
        turns = {tuple(v for v in tri if v != z) for tri in triangles if z in tri}
        key = {v: (degrees[bundle(z, v)], v) for v in nodes}
        tree = set(forest(nodes, sorted(turns, key=lambda pair: (-min(key[x][0] for x in pair), pair))))
        assert len(tree) == len(nodes) - 1
        assigned = {v: set() for v in nodes}
        for turn in turns - tree:
            x, y = sorted(turn, key=key.__getitem__)
            assigned[x].add(y)
            weighted_discount += weight(key[x][0])
        neighbours = {x: {y for y in nodes if bundle(x, y) in tree} for x in nodes}
        for x in nodes:
            d, m = len(neighbours[x]), len(assigned[x])
            exact_isolated_expectation += Q(1, (d + 1) * (d + 2)) - Q(1, (d + m + 1) * (d + m + 2))
        links[z] = nodes, turns, tree, assigned, neighbours

    # All high thresholds use this very same tree in every link.
    for cutoff in range(max(degrees.values()) + 2):
        high = {edge for edge, d in degrees.items() if d > cutoff}
        triple_high = [tri for tri, tri_sides in zip(triangles, sides) if tri_sides <= high]
        two_high = [tri_sides for tri_sides in sides if len(tri_sides & high) == 2]
        forced = {edge for tri_sides in two_high for edge in tri_sides - high}
        high_rank = rank(triangle_rows(triple_high, edges))
        assert high_rank >= len(triple_high) - nullity
        assert len(triple_high) + len(two_high) <= len(high) + len(forced) + nullity

        tree_high_turns = low_chords = 0
        for z, (nodes, turns, tree, _, _) in links.items():
            high_nodes = {v for v in nodes if bundle(z, v) in high}
            high_turns = {turn for turn in turns if set(turn) <= high_nodes}
            high_rank_here = len(forest(high_nodes, sorted(high_turns)))
            assert len(tree & high_turns) == high_rank_here
            tree_high_turns += high_rank_here
            low_chords += len(turns - tree - high_turns)
        assert tree_high_turns >= 2 * high_rank
        assert e - len(forced) <= low_chords + len(high) + 3 * bad - W
        # With exactly these seeds every missing side is forced in one round.
        seeded = set(edges) - forced
        inferred = {edge for tri_sides in sides if len(tri_sides & seeded) == 2 for edge in tri_sides - seeded}
        assert seeded | inferred == set(edges)

    sweep_sum = tree_sum = isolated_sum = orders = 0
    for order in permutations(vertices):
        earlier = set()
        for z in order:
            nodes, turns, tree, assigned, neighbours = links[z]
            active = nodes & earlier
            active_turns = [turn for turn in turns if set(turn) <= active]
            active_tree = [turn for turn in tree if set(turn) <= active]
            sweep = len(active) - len(forest(active, active_turns))
            tree_cost = len(active) - len(active_tree)
            counted = sum(not (neighbours[x] & active) and bool(assigned[x] & active) for x in active)
            assert tree_cost - sweep >= counted
            sweep_sum += sweep
            tree_sum += tree_cost
            isolated_sum += counted
            earlier.add(z)
        orders += 1
    assert Q(tree_sum, orders) == Q(e + W, 3)
    assert Q(isolated_sum, orders) == exact_isolated_expectation >= weighted_discount
    assert Q(sweep_sum, orders) <= Q(e + W, 3) - weighted_discount
    return f"{W} patches, {e} bundles, {t} triangles, {orders} orders"


if __name__ == "__main__":
    for multiplier, coefficient in ((1, Q(187389, 655879)), (2, Q(1615178, 5653151))):
        gap = check_coefficient(multiplier, coefficient)
        print(f"{multiplier}h bound: coefficient {coefficient}, gap {gap}")
    complete = list(combinations(range(6), 3))
    mixed = [tri for tri in complete if 0 in tri or tri in {(1, 2, 3), (1, 2, 4), (2, 3, 4), (2, 4, 5)}]
    for family in (complete, mixed):
        print(check_complex(family))
