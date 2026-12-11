"""Renew marked outer prefixes by shearing the signed ends of the old letters."""

from collections import Counter, deque
from itertools import combinations_with_replacement, pairwise, product

import networkx as nx
from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_stable_portal_word_shuffles import price
from verify_two_face_portal_word_certificates import compile_certificate


def turn_graph(rank, words):
    graph = nx.Graph()
    graph.add_nodes_from(range(-rank, rank + 1))
    for band, word in words.items():
        if not word:
            continue
        turns = [(0, word[0]), *[(-a, b) for a, b in pairwise(word)], (-word[-1], 0)]
        for u, v in turns:
            assert u != v
            weight = 1 + band % 2
            if graph.has_edge(u, v):
                graph[u][v]["capacity"] += weight
            else:
                graph.add_edge(u, v, capacity=weight)
    return graph


def cut_capacity(graph, shore):
    return sum(
        w for u, v, w in graph.edges.data("capacity") if (u in shore) != (v in shore)
    )


def isolating_shore(graph, inside, outside):
    network = graph.to_directed()
    bound = graph.size(weight="capacity") + 1
    network.add_edges_from((("source", v) for v in inside), capacity=bound)
    network.add_edges_from(((v, "sink") for v in outside), capacity=bound)
    residual = nx.algorithms.flow.preflow_push(
        network, "source", "sink", capacity="capacity"
    )
    seen = {"source"}
    queue = deque(seen)
    while queue:
        u = queue.popleft()
        for v, arc in residual[u].items():
            if v not in seen and arc["flow"] < arc["capacity"]:
                seen.add(v)
                queue.append(v)
    shore = seen.intersection(graph)
    assert inside <= shore and not shore.intersection(outside)
    assert cut_capacity(graph, shore) == residual.graph["flow_value"]
    return shore


def distance(a, b):
    return 0 if a == b else int(a != 0) + int(b != 0)


def end_colours(graph, fixed, exhaustive=False):
    labels = {v: 0 for v in graph}
    paid = 0
    colours = sorted(set(fixed.values()) - {0})
    for colour in colours:
        forced = {v for v, c in fixed.items() if c == colour}
        shore = isolating_shore(graph, forced, set(fixed) - forced)
        assert all(not labels[v] for v in shore)
        paid += cut_capacity(graph, shore)
        for v in shore:
            labels[v] = colour
    assert all(labels[v] == c for v, c in fixed.items())

    def cost(assignment):
        return sum(
            w * distance(assignment[u], assignment[v])
            for u, v, w in graph.edges.data("capacity")
        )

    assert cost(labels) == paid
    free = sorted(set(graph) - set(fixed))
    if exhaustive and (len(colours) + 1) ** len(free) <= 5000:
        optimum = min(
            cost(fixed | dict(zip(free, choice)))
            for choice in product([0, *colours], repeat=len(free))
        )
        assert optimum == paid
    return labels, paid


def increasing_seed(h):
    data = {b: () for b in range(2 * h + 1)}
    data[0] = (h,)
    for i in range(1, h + 1):
        data[2 * i - 1] = (i - 1, -i) if i > 1 else (-1,)
    return tuple(range(1, h + 1)), data, {i: i for i in range(1, h + 1)}


def renew(order, high, anchors, slots, *, physical=True, exhaustive=False):
    h, k = len(order), len(slots)
    counts = Counter(slots)
    assert k and set(counts) <= anchors.keys() and h in anchors
    fixed = {0: 0}
    low_count = 0
    gap_prefix = {}
    new_anchors = {}
    outer = []
    for gap, high_id in enumerate(order, 1):
        outer.append(k + high_id)
        for _ in range(counts[gap]):
            low_count += 1
            outer.append(low_count)
            gap_prefix[low_count] = (anchors[gap],)
        if gap in anchors:
            letter = anchors[gap]
            assert letter not in fixed and -letter not in fixed
            fixed[letter] = 0
            fixed[-letter] = low_count
            new_anchors[gap + low_count] = letter
    labels, energy = end_colours(turn_graph(h, high), fixed, exhaustive=exhaustive)

    def low_letter(c):
        return (h + c,) if c else ()

    images = {
        i: multiply(low_letter(labels[i]), (i,), inverse(low_letter(labels[-i])))
        for i in range(1, h + 1)
    }
    images.update({h + i: (h + i,) for i in range(1, k + 1)})
    assert (
        price({b: evaluate(w, images) for b, w in high.items()}) == price(high) + energy
    )

    mixed = {2 * k + b: w for b, w in high.items() if b}
    base = multiply(*(high[2 * i] for i in range(1, h + 1)))
    for i in range(1, k + 1):
        p = gap_prefix[i]
        a = multiply(low_letter(i - 1), inverse(low_letter(i)))
        mixed[2 * i - 1] = multiply(p, a, inverse(p))
        nxt = gap_prefix[i + 1] if i < k else base
        mixed[2 * i] = multiply(p, inverse(nxt))
    mixed[0] = multiply((anchors[h],), low_letter(k), inverse(gap_prefix[1]))
    result = {b: evaluate(w, images) for b, w in mixed.items()}
    prefix = ()
    for gap, label in enumerate(outer, 1):
        prefix = multiply(inverse(result[2 * label - 1]), prefix)
        if gap in new_anchors:
            assert prefix == (new_anchors[gap],)
    assert price(result) <= price(high) + 4 * k - 1 + energy + 12 * k + 4
    if physical:
        compile_certificate(tuple(outer), result)
    return tuple(outer), result, new_anchors, energy


def main():
    total = 0
    for h in range(1, 6):
        order, words, anchors = increasing_seed(h)
        for bits in range(1 << (h - 1)):
            pool = {j: a for j, a in anchors.items() if j == h or bits & (1 << (j - 1))}
            for slots in combinations_with_replacement(pool, 2):
                *_, energy = renew(order, words, pool, slots, exhaustive=True)
                assert energy <= 4 * len(set(slots)) + 3
                total += 1
    order, words, anchors = increasing_seed(11)
    for indices in ((0, 3, 8), (0, 1, 3, 8), (1, 4, 8), (2, 7), (1, 3, 7), (0, 4)):
        slots = [sorted(anchors)[i] for i in indices]
        order, words, anchors, _ = renew(order, words, anchors, slots)
    print(
        f"{total} two-entry renewals, six successive geometric renewals, {len(anchors)} unit prefixes retained"
    )


if __name__ == "__main__":
    main()
