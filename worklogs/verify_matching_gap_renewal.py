"""Check the movable natural train and stratified sweep stock in the matching graph."""

from itertools import permutations, product
from math import factorial

import networkx as nx

from verify_matching_cut_construction import add, step
from verify_portal_anchor_cut_renewal import cut_capacity, isolating_shore


def check_transport(augmented, after, actual, train, live, p, q, r, h, new):
    """Check both available hub placements for a future query in the actual graph."""
    zero = {0} | {-r - x for x in live if x < q}
    one = {-h} | {-r - x for x in live if x > q}
    p_below = p < q
    if p_below:
        zero |= train
    else:
        one |= train
    auxiliary = isolating_shore(augmented, one, zero)
    before = cut_capacity(augmented, auxiliary)
    # The actual and auxiliary variables here store their one shores.
    nested = auxiliary & actual if p_below else auxiliary | actual
    assert one <= nested and not (zero & nested)
    assert cut_capacity(augmented, nested) == before
    common = nested if p_below else nested | {new, -new}
    opposing_hub = -new if p_below else new
    alternative = common ^ {opposing_hub}
    k = cut_capacity(augmented, actual)
    opposed = 0
    for a, b, weight in augmented.edges.data("capacity"):
        if (a in actual) == (b in actual):
            continue
        # Opposite actual end is one for p<q, zero for p>q.
        endpoint = a if (a in actual) == p_below else b
        if (endpoint in nested) == p_below:
            opposed += weight
    assert cut_capacity(after, common) == before
    assert cut_capacity(after, alternative) == before + k - 2 * opposed + 1
    majority = set(nested)
    for hub in (new, -new):
        one_weight = sum(
            data["capacity"] for a, data in after[hub].items() if a in nested
        )
        if 2 * one_weight >= k + 1:
            majority.add(hub)
    assert cut_capacity(after, majority) == before - max(0, 2 * opposed - k - 1)
    return majority


def check_play(outer, *, transport=False, sweep_bound=None):
    r = len(outer)
    h = 2 * r + 2
    graph = nx.Graph()
    for x in range(h):
        add(graph, -x, -x - 1)
    live = set(range(1, r + 1))
    for j, p in enumerate(outer):
        u = j + 1
        v = r + p
        zero = {0} | {-r - x for x in live if x < p}
        train = {-x for x in range(u, r + 1)}
        one = {-h} | (train - {-u}) | {-r - x for x in live if x > p}
        new = h + j + 1
        after, actual, cost = step(graph, zero, one, u, v, new)
        if sweep_bound is not None:
            assert cost <= sweep_bound
        if transport:
            augmented = graph.copy()
            add(augmented, -u, -v)
            previous = set(after)
            for q in sorted(live - {p}):
                current = check_transport(
                    augmented, after, actual, train, live, p, q, r, h, new
                )
                assert current <= previous
                previous = current
        graph = after
        live.remove(p)


def stratified_block_stock(d, w):
    stock = []
    for bin_orders in product(permutations(range(d)), repeat=w):
        for ranks_in_bin in product(permutations(range(w)), repeat=d):
            stock.append(
                tuple(
                    1 + b * w + ranks_in_bin[b][group]
                    for group, order in enumerate(bin_orders)
                    for b in order
                )
            )
    assert len(set(stock)) == len(stock) == factorial(d) ** w * factorial(w) ** d
    return stock


def check_guard_bins(heights, m):
    size = len(heights)
    r = size + m
    h = 2 * r + 2
    graph = nx.Graph()
    for x in range(h):
        add(graph, -x, -x - 1)
    pairs = [(i, r + m + i) for i in range(1, size + 1)]
    pairs += [(size + g, r + g) for g in range(1, m + 1)]
    live = set(pairs)
    guard_test = set(range(-h, -size))
    assert cut_capacity(graph, guard_test) == 1
    new = h
    for time_bin in range(m + 1):
        batch = [pairs[i] for i, val in enumerate(heights) if val == time_bin]
        if time_bin < m:
            batch.append(pairs[size + time_bin])
        for u, v in batch:
            new += 1
            live.remove((u, v))
            zero = {0} | {-a for a, b in live if a < u} | {-b for a, b in live if b < v}
            one = {-h} | {-a for a, b in live if a > u} | {-b for a, b in live if b > v}
            after, actual, cost = step(graph, zero, one, u, v, new)
            before = cut_capacity(graph, guard_test)
            if u > size:
                assert cost <= before
                guard_test = actual | {-new}
                assert cut_capacity(after, guard_test) == 1
            else:
                choices = (guard_test, guard_test | {new, -new})
                guard_test = min(choices, key=lambda shore: cut_capacity(after, shore))
                assert cut_capacity(after, guard_test) <= before + cost + 2
            graph = after


if __name__ == "__main__":
    for n in range(1, 6):
        for outer in permutations(range(1, n + 1)):
            check_play(outer, transport=True)
    d = w = k = 2
    t = d * w
    stock = stratified_block_stock(d, w)
    matchings = {
        tuple(b * t + blocks[b][s] for s in range(t) for b in range(k))
        for blocks in product(stock, repeat=k)
    }
    assert len(matchings) == (factorial(d) ** w * factorial(w) ** d) ** k
    for outer in matchings:
        check_play(outer, sweep_bound=2 * w + 8 * d + 8)
    for heights in product(range(3), repeat=5):
        check_guard_bins(heights, 2)
    print("Checked simultaneous median shores on all 153 permutations through five pairs.")
    print(f"Checked all {len(matchings)} distinct two-block stratified sweep matchings.")
    print("Checked the guard-potential charge on all 243 five-site two-guard assignments.")
