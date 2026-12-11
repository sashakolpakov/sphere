"""Minimize the weighted ordinary lengths of a portal's physical band words.

The public entry point is minimize(words, rank). Nonempty odd bands have
weight two, all other bands weight one, including the baseline at band zero.
"""

from collections import Counter
from functools import cache
from itertools import combinations, permutations, product

import networkx as nx
from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_final_matching_words import matching_data
from verify_multiband_green_paths import ordered_slots
from verify_portal_anchor_cut_renewal import (
    cut_capacity,
    increasing_seed,
    turn_graph,
)
from verify_stable_portal_word_shuffles import price
from verify_two_face_portal_word_certificates import compile_certificate


def images_for_move(rank, multiplier, shore):
    images = {}
    for x in range(1, rank + 1):
        if x == abs(multiplier):
            images[x] = (x,)
        else:
            left = (multiplier,) if x in shore else ()
            right = (-multiplier,) if -x in shore else ()
            images[x] = (*left, x, *right)
    return images


def best_move(words, rank):
    graph = turn_graph(rank, words)
    best_delta = 0
    best = None
    for positive in range(1, rank + 1):
        degree = graph.degree(positive, weight="capacity")
        if degree <= -best_delta:
            continue
        # The two signed ends have equal degree. Either may be the multiplier,
        # so a single undirected cut also optimizes the choice of sign.
        capacity, (left, right) = nx.minimum_cut(
            graph, positive, -positive, capacity="capacity"
        )
        delta = capacity - degree
        if delta < best_delta:
            best_delta = delta
            best = (-positive, right) if 0 in left else (positive, left)
    return best_delta, best


def minimize(words, rank):
    """Return a shortest based tuple in its simultaneous free-basis orbit."""
    if rank < 0:
        raise ValueError("rank must be nonnegative")
    result = {b: multiply(word) for b, word in words.items()}
    if any(not 1 <= abs(x) <= rank for word in result.values() for x in word):
        raise ValueError("word contains a letter outside the supplied rank")
    while True:
        delta, move = best_move(result, rank)
        if move is None:
            return result
        images = images_for_move(rank, *move)
        changed = {b: evaluate(word, images) for b, word in result.items()}
        assert price(changed) == price(result) + delta
        result = changed


def all_moves(rank):
    letters = {*range(1, rank + 1), *range(-rank, 0)}
    for multiplier in sorted(letters):
        free = sorted(letters - {multiplier, -multiplier})
        for size in range(len(free) + 1):
            for subset in combinations(free, size):
                yield multiplier, {multiplier, *subset}


def check_all_cuts(words, rank):
    graph = turn_graph(rank, words)
    cost = price(words)
    least = 0
    for multiplier, shore in all_moves(rank):
        images = images_for_move(rank, multiplier, shore)
        changed = {b: evaluate(w, images) for b, w in words.items()}
        delta = price(changed) - cost
        assert delta == cut_capacity(graph, shore) - graph.degree(
            multiplier, weight="capacity"
        )
        least = min(least, delta)
        if len(shore) == 2 * rank - 1:
            for b, w in words.items():
                assert changed[b] == multiply((multiplier,), w, (-multiplier,))
    delta, _ = best_move(words, rank)
    assert delta == least


def check_orbit_samples():
    assert minimize({0: ()}, 0) == {0: ()}
    assert minimize({0: (1, -1), 2: ()}, 4) == {0: (), 2: ()}
    # Cyclically reducing each of these words separately would give total two.
    opposite = {0: (1, 2, -1), 2: (-1, 2, 1)}
    assert price(minimize(opposite, 2)) == 6
    check_all_cuts(opposite, 2)

    # Check every reduced rank-two word through length four at each endpoint.
    # Reverse and invert the companion to exercise noncyclic weights jointly.
    letters = (-2, -1, 1, 2)
    checked = 0
    for length in range(1, 5):
        for w in product(letters, repeat=length):
            if multiply(w) != w:
                continue
            words = {0: w, 1: inverse(w[1:]), 2: multiply((1,), w, (-1,))}
            check_all_cuts(words, 2)
            checked += 1

    words = {0: (3, 2, -3), 1: (1, -2, 3, -2), 2: (3, 2, -3, 1)}
    check_all_cuts(words, 3)
    minimum = price(minimize(words, 3))
    for multiplier, shore in all_moves(3):
        images = images_for_move(3, multiplier, shore)
        neighbour = {b: evaluate(w, images) for b, w in words.items()}
        assert price(minimize(neighbour, 3)) == minimum
    return checked + 2


def face_words(outer, words):
    orders = ordered_slots(range(1, len(outer) + 1), outer)
    for side, order in enumerate(orders):
        yield tuple(
            x for band in order for x in (inverse(words[band]) if side else words[band])
        )


def face_traversals(word):
    # A nonroot reduced prefix names the undirected edge to its parent.
    outward, inward = Counter(), Counter()
    prefix = ()
    for x in word:
        if prefix and prefix[-1] == -x:
            inward[prefix] += 1
            prefix = prefix[:-1]
        else:
            prefix = (*prefix, x)
            outward[prefix] += 1
    assert not prefix and outward == inward
    return outward + inward


def reduction_count(word):
    # The partner of the first letter cuts a noncrossing matching into two.
    @cache
    def count(lo, hi):
        if lo == hi:
            return 1
        return sum(
            count(lo + 1, partner) * count(partner + 1, hi)
            for partner in range(lo + 1, hi, 2)
            if word[partner] == -word[lo]
        )

    return count(0, len(word))


def check_minimum_faces(outer, words):
    for word in face_words(outer, words):
        assert set(face_traversals(word).values()) <= {2}
        assert reduction_count(word) == 1
    _, _, physical, discarded = compile_certificate(outer, words)
    assert discarded == 0 and physical == price(words)


def check_native():
    order, words, _ = increasing_seed(4)
    minimum = minimize(words, 4)
    check_minimum_faces(order, minimum)
    # Transport every physical band together and independently recover the cost.
    for multiplier, shore in all_moves(4):
        if len(shore) != 7:
            continue
        images = images_for_move(4, multiplier, shore)
        twisted = {b: evaluate(w, images) for b, w in words.items()}
        transported = minimize(twisted, 4)
        assert price(transported) == price(minimum)
        check_minimum_faces(order, transported)

    order = (1, 2, 3)
    ambiguous = {0: (3,), 1: (-3, -1), 2: (), 3: (1, 3, -2), 4: (), 5: (2, -3), 6: ()}
    assert compile_certificate(order, ambiguous)[2:] == (15, 0)
    for word in face_words(order, ambiguous):
        assert sorted(face_traversals(word).values()) == [2, 2, 4]
        assert reduction_count(word) == 2
    shortest = minimize(ambiguous, len(order))
    assert price(shortest) == 9
    check_minimum_faces(order, shortest)

    costs = []
    sites = (1, 2, 3)
    for outer in permutations(sites):
        _, order, words, _ = matching_data(outer, sites)
        shortest = minimize(words, len(order))
        check_minimum_faces(order, shortest)
        costs.append((price(words), price(shortest)))
    return costs


if __name__ == "__main__":
    cases = check_orbit_samples()
    native = check_native()
    print(f"All type-II cuts verified on {cases} based tuples.")
    print(
        "Sixteen native minima have unique face reductions, two traversals per used edge, and no discarded circles."
    )
    print("Both faces of the nonminimum rank-three witness have two reductions.")
    print(f"Matching costs (input, minimum) {native}.")
