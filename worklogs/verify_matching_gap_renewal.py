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
            for q in live - {p}:
                check_transport(augmented, after, actual, train, live, p, q, r, h, new)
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
    print("Checked both auxiliary hub costs on all 153 permutations through five pairs.")
    print(f"Checked all {len(matchings)} distinct two-block stratified sweep matchings.")
