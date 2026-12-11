"""Minimize physical band lengths while retaining the named old generators.

A signed old end may be pinned. Every other end has its own young-word
gauge, and the young free basis is changed jointly with those gauges.
"""

from itertools import combinations, pairwise, permutations, product

import networkx as nx
from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_final_matching_words import matching_data
from verify_portal_anchor_cut_renewal import cut_capacity
from verify_stable_portal_word_shuffles import price
from verify_two_face_portal_word_certificates import compile_certificate


def port(end, pinned):
    return ("port", 0 if end in pinned else end)


def relative_turns(words, high, pinned):
    """The high letters are compulsory crossings. Only their ends enter cuts."""
    graph = nx.Graph()
    base = port(0, pinned)
    graph.add_node(base)
    for band, word in words.items():
        weight = 1 + band % 2
        previous = base
        for x in (*word, 0):
            endpoint = port(x, pinned) if abs(x) <= high else x
            if previous != endpoint:
                data = graph.get_edge_data(previous, endpoint, default={})
                graph.add_edge(
                    previous, endpoint, capacity=data.get("capacity", 0) + weight
                )
            previous = port(-x, pinned) if abs(x) <= high else -x
    return graph


def change(words, high, multiplier, shore, pinned):
    images = {}
    for word in words.values():
        for letter in word:
            x = abs(letter)
            if x in images:
                continue
            if x == abs(multiplier):
                images[x] = (x,)
                continue
            left = port(x, pinned) if x <= high else x
            right = port(-x, pinned) if x <= high else -x
            images[x] = (
                *((multiplier,) if left in shore else ()),
                x,
                *((-multiplier,) if right in shore else ()),
            )
    return {band: evaluate(word, images) for band, word in words.items()}


def minimize_relative(words, high, pinned=()):
    """Keep high letters 1..high. Pin a signed end by including it in pinned."""
    if high < 0:
        raise ValueError("high must be nonnegative")
    pinned = frozenset(pinned)
    if any(abs(x) > high for x in pinned):
        raise ValueError("only an old end can be pinned")
    if any(0 in word for word in words.values()):
        raise ValueError("zero is reserved for the band endpoint")
    current = {band: multiply(word) for band, word in words.items()}
    while True:
        graph = relative_turns(current, high, pinned)
        best_delta, best = 0, None
        for x in graph:
            if not isinstance(x, int) or x <= 0:
                continue
            capacity, (left, right) = nx.minimum_cut(graph, x, -x, capacity="capacity")
            delta = capacity - graph.degree(x, weight="capacity")
            if delta < best_delta:
                best_delta = delta
                best = (-x, right) if port(0, pinned) in left else (x, left)
        if best is None:
            return current
        updated = change(current, high, *best, pinned)
        assert price(updated) == price(current) + best_delta
        current = updated


def test_all_shores(words, high, pinned):
    graph = relative_turns(words, high, pinned)
    original = price(words)
    for signed in (x for x in graph if isinstance(x, int)):
        interior = set(graph) - {signed, -signed, port(0, pinned)}
        for size in range(len(interior) + 1):
            for extra in combinations(interior, size):
                shore = {signed, *extra}
                changed = change(words, high, signed, shore, pinned)
                delta = cut_capacity(graph, shore) - graph.degree(
                    signed, weight="capacity"
                )
                assert price(changed) == original + delta


def check_forest():
    # A weighted triangle and a loop carry two independent fundamental
    # loops. Their minimum cost is the light triangle edge plus the loop.
    geom = [(1, 2, (), 1), (2, 3, (), 1), (3, 1, (4,), 0), (3, 3, (5,), 1)]
    words = {
        2 * i + parity: (u, *twist, -v) for i, (u, v, twist, parity) in enumerate(geom)
    }
    compulsory = sum(2 * (1 + parity) for _, _, _, parity in geom)
    # Distort the young basis and translate each right endpoint. This test
    # checks attainment of the analytic optimum in a non-adapted chart.
    images = {1: (1, 4, 5), 2: (2, -5), 3: (3, 4), 4: (4, 5, 5), 5: (5,)}
    distorted = {band: evaluate(w, images) for band, w in words.items()}
    assert price(minimize_relative(distorted, 3)) == compulsory + 3


def check_native():
    results = []
    for order in permutations((1, 2, 3)):
        for schedule in ((1, 2, 3), (2, 3, 1)):
            high, outer, words, _ = matching_data(order, schedule)
            pinned = range(1, high + 1)
            minimum = minimize_relative(words, high, pinned)
            assert price(minimize_relative(words, high)) == price(minimum)
            compile_certificate(outer, minimum)
            results.append((price(words), price(minimum)))
    return results


if __name__ == "__main__":
    assert minimize_relative({0: ()}, 0) == {0: ()}
    assert minimize_relative({0: (1, 2, -1)}, 2) == {0: (1, 2, -1)}
    cases = 0
    for letters in product((1, -1, 2, -2, 3, -3), repeat=3):
        if any(a == -b for a, b in pairwise(letters)):
            continue
        sample = {0: letters, 1: multiply((-1, 3), inverse(letters), (1,))}
        for fixed in ((), (1,)):
            test_all_shores(sample, 1, fixed)
            cases += 1
    check_forest()
    costs = check_native()
    print(f"{cases} mixed tuples checked on every shore and signed multiplier")
    print(f"{len(costs)} native sphere certificates compiled after joint minimization")
