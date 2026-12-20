"""Verify the two-colour gap criterion for the free mother."""

from collections import Counter
from itertools import pairwise
from random import Random

from verify_live_factor_mother import build, sample
from verify_matching_direct_product import classes
from verify_one_walk_free_group import inverse, mul

A, B = 0, 1


def global_order(trace):
    """Keep a separate total order and restrict it to the live positions."""
    live = []
    order = []
    for item, gap in trace:
        if item > 0:
            slot = order.index(live[gap]) if gap < len(live) else len(order)
            order.insert(slot, item)
            live.insert(gap, item)
        else:
            assert live.pop(gap) == -item
        assert live == [v for v in order if v in live]
    assert not live
    return order


def comparisons(order, trace):
    position = {v: i for i, v in enumerate(order)}
    active = [False] * len(order)
    for a, (item, gap) in enumerate(trace):
        i = position[abs(item)]
        assert sum(active[:i]) == gap
        assert active[i] == (item < 0)
        active[i] = item > 0
        if a + 1 == len(trace):
            assert not any(active)
            break
        j = position[abs(trace[a + 1][0])]
        lo, hi = sorted((i, j))
        while lo < hi and not active[lo]:
            lo += 1
        while hi > lo and not active[hi - 1]:
            hi -= 1
        runs = []
        while lo < hi:
            end = lo + 1
            while end < hi and active[end] == active[lo]:
                end += 1
            runs.append((lo, end, A if active[lo] else B))
            lo = end
        yield runs


def greedy(n, weights):
    _, join = classes(range(n + 1))
    return [edge for edge, _ in weights.most_common() if join(*edge[:2])]


def roots(n, forest):
    parts = [classes(range(n + 1)) for _ in range(3)]
    for i, j, colour in forest:
        assert parts[2][1](i, j)
        assert parts[colour][1](i, j)
    return [parts[colour][0] for colour in [A, B]]


def rank(n, edges, colour=None):
    _, join = classes(range(n + 1))
    return sum(join(a, b) for a, b, c in edges if colour is None or c == colour)


def rank_test(n, weights):
    """Check the maximum satisfiable weight, including redundant comparisons."""
    edges = list(weights)
    feasible = -1
    attainable = -1
    for mask in range(1 << len(edges)):
        sub = [e for i, e in enumerate(edges) if mask & (1 << i)]
        joint = rank(n, sub)
        if joint == rank(n, sub, A) + rank(n, sub, B):
            feasible = max(feasible, sum(weights[e] for e in sub))
        if joint == len(sub):
            root = roots(n, sub)
            attained = sum(
                w for (i, j, c), w in weights.items() if root[c](i) == root[c](j)
            )
            attainable = max(attainable, attained)
    assert feasible == attainable


def free_basis(n, root):
    def edge(i):
        return (A, root[A](i)), (B, root[B](i))

    vertices = {v for i in range(n + 1) for v in edge(i)}
    _, join = classes(vertices)
    for i in range(n + 1):
        assert join(*edge(i))
    links = {v: [] for v in vertices}
    for i in range(1, n + 1):
        u, v = edge(i)
        links[u].append((v, i))
        links[v].append((u, -i))

    # Omit edge zero and root the resulting trees at the two pins first.
    inv = {}
    for pin in [*edge(0), *sorted(vertices)]:
        if pin in inv:
            continue
        inv[pin] = []
        todo = [pin]
        while todo:
            u = todo.pop()
            for v, i in links[u]:
                if v not in inv:
                    inv[v] = inv[u] + [i]
                    todo.append(v)
    generators = [v for v in sorted(vertices) if inv[v]]
    assert len(generators) == n
    val = {v: [] for v in vertices}
    for i, v in enumerate(generators, 1):
        val[v] = [i]
    p = [mul(inverse(val[u]), val[v]) for u, v in map(edge, range(n + 1))]
    assert p[0] == []
    for v in vertices:
        recovered = mul(*(p[i] if i > 0 else inverse(p[-i]) for i in inv[v]))
        assert recovered == val[v]
    z = [mul(inverse(u), v) for u, v in pairwise(p)]
    assert all(len(w) <= 4 for w in z)
    assert all(mul(*z[:i]) == p[i] for i in range(n + 1))
    return z


def verify(trace, actual=False):
    order = global_order(trace)
    n = len(order)
    tests = list(comparisons(order, trace))
    weights = Counter(e for test in tests for e in test)
    if len(weights) <= 9:
        rank_test(n, weights)
    forest = greedy(n, weights)
    root = roots(n, forest)
    z = free_basis(n, root)
    basis = dict(zip(order, z, strict=True))
    prefixes = []
    live = []
    for item, gap in trace:
        prefixes.append(mul(*(basis[t] for t in live[:gap])))
        if item > 0:
            live.insert(gap, item)
        else:
            assert live.pop(gap) == -item
    cost = sum(map(len, z))
    failed = 0
    for runs, (x, y) in zip(tests, pairwise(prefixes), strict=True):
        delta = mul(inverse(x), y)
        region = mul(*(mul(*z[i:j]) for i, j, c in runs if c == A))
        assert delta in (region, inverse(region))
        misses = sum(root[c](i) != root[c](j) for i, j, c in runs)
        assert len(delta) <= 2 * (bool(runs) + misses)
        failed += misses
        cost += len(delta)
    assert cost <= 8 * n - 2 + 2 * failed
    assert failed <= sum(weights.values()) - sum(weights[e] for e in forest)
    if actual:
        build(trace, basis, True)
    return failed, cost


def two_orders(k, insertion, deletion):
    trace = []
    alive = []
    for sign, events in [(1, insertion), (-1, deletion)]:
        for x in events:
            gap = sum(k.index(y) < k.index(x) for y in alive)
            trace.append((sign * x, gap))
            if sign == 1:
                alive.insert(gap, x)
            else:
                assert alive.pop(gap) == x
    return trace


def main():
    rng = Random(90987)
    assert verify([(1, 0), (-1, 0)], True) == (0, 1)
    verify([(1, 0), (2, 1), (-1, 0), (3, 0), (-2, 1), (-3, 0)], True)
    # Parallel edges of opposite colours and a redundant monochromatic triangle.
    rank_test(3, Counter({(0, 1, A): 2, (0, 1, B): 1, (1, 2, A): 2, (0, 2, A): 2}))
    total = 0
    for n in (2, 3, 5, 8, 17, 35):
        ins = list(range(1, n + 1))
        for j in range(8):
            total += verify(sample(n, rng))[0]
            k = rng.sample(ins, n)
            trace = two_orders(k, ins, rng.sample(ins, n))
            assert global_order(trace) == k
            total += verify(trace, n <= 5 and j == 0)[0]
    assert total > 0
    print("Two-colour ranks, free bases, run prices, and matching recovery passed.")


if __name__ == "__main__":
    main()
