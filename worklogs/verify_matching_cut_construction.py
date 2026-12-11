"""Compare the rank-one cut construction to physical words and sphere disk systems."""

from collections import Counter
from itertools import permutations

import networkx as nx
from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import multiply
from verify_portal_anchor_cut_renewal import cut_capacity, isolating_shore, turn_graph
from verify_stable_portal_word_shuffles import price
from verify_two_bank_anchor_renewal import init, read_endpoints
from verify_two_face_portal_word_certificates import compile_certificate


def add(graph, u, v, weight=1):
    if u != v:
        if graph.has_edge(u, v):
            graph[u][v]["capacity"] += weight
        else:
            graph.add_edge(u, v, capacity=weight)


def from_words(words, original_rank, rank):
    terms = {b: w for b, w in words.items() if b}
    graph = nx.Graph()
    for u, v, w in turn_graph(rank, terms).edges.data("capacity"):
        add(
            graph,
            0 if 0 < u <= original_rank else u,
            0 if 0 < v <= original_rank else v,
            w,
        )
    for _, _, data in graph.edges(data=True):
        assert data["capacity"] % 2 == 0
        data["capacity"] //= 2
    return graph


def capacities(graph):
    return {tuple(sorted((u, v))): w for u, v, w in graph.edges.data("capacity")}


def step(graph, zero, one, u, v, new, *, minimum=True):
    augmented = graph.copy()
    add(augmented, -u, -v)
    shore = isolating_shore(augmented, one, zero) if minimum else one
    cost = cut_capacity(augmented, shore)
    after = nx.Graph()
    for a, b, weight in augmented.edges.data("capacity"):
        if (a in shore) == (b in shore):
            add(after, a, b, weight)
        else:
            add(after, a, -new if a in shore else new, weight)
            add(after, b, -new if b in shore else new, weight)
    add(after, -v, new)
    add(after, -v, -new)
    assert after.size(weight="capacity") == graph.size(weight="capacity") + 3 + cost
    return after, shore, cost


def play(destinations, schedule, *, minimum=True):
    r = len(destinations)
    order, words, nb, ob = init(r)
    h0 = len(order)
    graph = nx.Graph()
    for j in range(h0):
        add(graph, -j, -j - 1)
    assert capacities(graph) == capacities(from_words(words, h0, h0))
    accumulated = 0
    for j, u in enumerate(schedule):
        v = r + destinations[u - 1]
        before = price(words)
        ng = next(g for g, a in nb.items() if a == u)
        og = next(g for g, a in ob.items() if a == v)
        nb = {g + (g > ng): a for g, a in nb.items() if a != u}
        ob = {g + (g > og): a for g, a in ob.items() if a != v}
        one = {-a for a in nb.values() if a > u} | {-a for a in ob.values() if a > v}
        zero = (
            {0}
            | {-a for a in nb.values() if a < u}
            | {-a for a in ob.values() if a < v}
        )
        new = h0 + j + 1
        graph, shore, cost = step(graph, zero, one, u, v, new, minimum=minimum)
        images = {
            i: multiply(
                (new,) if i in shore else (), (i,), (-new,) if -i in shore else ()
            )
            for i in range(1, new)
        }
        images[new] = (new,)
        active = [words[2 * i - 1] for i in range(1, new)]
        neutral = [words[2 * i] for i in range(1, new)]
        assert not neutral[ng - 1] and words[0] == (h0,)
        active.insert(ng, (v, -new, -v))
        neutral[ng - 1 : ng] = [(u, -v), (v, -u)]
        changed = {2 * i - 1: w for i, w in enumerate(active, 1)}
        changed.update({2 * i: w for i, w in enumerate(neutral, 1)})
        changed[0] = (h0, new)
        words = {b: evaluate(w, images) for b, w in changed.items()}
        ids = [i + (i > ng) for i in order]
        order = (*ids[:og], ng + 1, *ids[og:])
        assert price(words) == before + 10 + 2 * cost
        assert capacities(graph) == capacities(from_words(words, h0, new))
        _, _, _, outer, natural = read_endpoints(order, words)
        assert all(natural[g] == ((a,), (a,)) for g, a in nb.items())
        assert all(outer[g] == (a,) for g, a in ob.items())
        compile_certificate(order, words)
        accumulated += cost
    young = {2 * j: j for j in range(1, r + 1)}
    matching = {
        young[i]: (index - r) // 2 + 1 for index, i in enumerate(order) if i in young
    }
    assert tuple(matching[j] for j in range(1, r + 1)) == tuple(destinations)
    assert price(words) == 4 * h0 - 1 + 10 * r + 2 * accumulated
    return order, accumulated


def main():
    histories = Counter()
    for dest in permutations((1, 2, 3)):
        for schedule in permutations((1, 2, 3)):
            order, _ = play(dest, schedule)
            histories[order] += 1
    assert len(histories) == 6 and set(histories.values()) == {6}
    # A feasible cut can also deliberately leave free vertices on the zero shore.
    for minimum in (False, True):
        play((5, 2, 6, 3, 1, 4), (2, 5, 4, 6, 3, 1), minimum=minimum)
    print(
        "38 complete plays checked against all word-turn capacities, exact costs and physical disk systems"
    )


if __name__ == "__main__":
    main()
