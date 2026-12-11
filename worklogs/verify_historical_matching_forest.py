"""Verify the historical adjacency forest bound on the complete physical words."""

from collections import Counter
from itertools import combinations, pairwise, permutations

import networkx as nx

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_final_matching_words import matching_data
from verify_stable_portal_word_shuffles import price
from verify_two_face_portal_word_certificates import compile_certificate


def link(a, b):
    return tuple(sorted((abs(a), abs(b))))


def forest_images(forest, slot, h):
    # Contract the selected link edges: positive end names are left ends.
    ends = nx.Graph()
    ends.add_nodes_from([end for z in slot for end in (z, -z)])
    for a, b in forest.edges:
        i, j = sorted((a, b), key=slot.get, reverse=True)
        ends.add_edge(-i, j)
    owner = {}
    for group in nx.connected_components(ends):
        owner.update({end: min(group) for end in group})
    quotient = nx.Graph()
    quotient.add_edges_from((owner[z], owner[-z]) for z in slot)
    assert quotient.number_of_edges() == len(slot) and nx.is_forest(quotient)
    next_letter = h + 1
    potential = {}
    for group in nx.connected_components(quotient):
        root = min(group)
        potential[root] = ()
        for vertex in sorted(group - {root}):
            potential[vertex] = (next_letter,)
            next_letter += 1
    assert next_letter == h + len(slot) + 1
    return {z: multiply(inverse(potential[owner[z]]), potential[owner[-z]])
            for z in slot}


def check_dual_drawing(destinations, forest, h, omitted):
    r = len(destinations)
    # Use actual spatial ranks in the polygon and time labels in the dual.
    primal = {link(destinations[a - h - 1], destinations[b - h - 1])
              for a, b in forest.edges}
    primal.update({(0, 1), (r, r + 1)})
    dual = nx.MultiGraph()
    dual.add_nodes_from(range(r + 1))  # zero is the exterior
    born = {(0, r + 1): 0}
    crossings = 0
    for time, v in enumerate(destinations, 1):
        gap = next((a, b) for a, b in born if a < v < b)
        parent = born.pop(gap)
        if gap not in primal:
            dual.add_edge(parent, time)
        a, b = gap
        born[a, v] = born[v, b] = time
        if time < r:
            low, high = sorted((v, destinations[time]))
            for a, b in born:
                # The interior track a+(b-a)/(r+2) avoids all slots.
                scaled = a * (r + 2) + b - a
                if (a, b) not in primal and low * (r + 2) < scaled < high * (r + 2):
                    crossings += 1
    for gap, parent in born.items():
        if gap not in primal:
            dual.add_edge(parent, 0)
    assert nx.is_tree(dual)
    assert 2 * crossings <= 4 * r + omitted


def check(destinations, *, physical=False, exhaustive=False):
    r = len(destinations)
    h, order, words, events = matching_data(destinations, range(1, r + 1))
    slot = {y: v for _, v, _, _, y in events}
    order_by_slot = sorted(slot, key=slot.get, reverse=True)
    q = [()]
    for _, v, _, _, y in events:
        q.append(tuple(z for z in order_by_slot if z < y and slot[z] > v))
    q.append(())
    chunks = [multiply(inverse(a), b) for a, b in pairwise(q)]
    history = nx.Graph()
    history.add_nodes_from(slot)
    for y in slot:
        live = [z for z in order_by_slot if z <= y]
        history.add_edges_from(pairwise(live))
    assert history.number_of_edges() <= max(0, 2 * r - 3)
    weights = Counter()
    for weight, chunk in [(2, w) for w in chunks] + [(1, order_by_slot)]:
        for a, b in pairwise(chunk):
            edge = link(a, b)
            assert history.has_edge(*edge)
            weights[edge] += weight
    for a, b in history.edges:
        history[a][b]["weight"] = weights[link(a, b)]
    forest = nx.maximum_spanning_tree(history)
    kept = sum(weights[link(a, b)] for a, b in forest.edges)
    if exhaustive:
        best = 0
        for edges in combinations(history.edges, r - 1):
            trial = nx.Graph()
            trial.add_nodes_from(slot)
            trial.add_edges_from(edges)
            if nx.is_tree(trial):
                best = max(best, sum(weights[link(a, b)] for a, b in edges))
        assert kept == best
    omitted = sum(weights.values()) - kept
    check_dual_drawing(destinations, forest, h, omitted)
    z_images = forest_images(forest, slot, h)
    for chunk in [*chunks, order_by_slot]:
        missing = sum(not forest.has_edge(*link(a, b)) for a, b in pairwise(chunk))
        assert missing + bool(chunk) <= len(evaluate(chunk, z_images)) <= 2 * (missing + 1)
    change = {j: (j,) for j in range(1, h + 1)}
    for u, _, U, V, y in events:
        pivot = evaluate(V, change)
        assert evaluate(multiply(U, inverse(V)), change) == evaluate(q[u], z_images)
        change[y] = multiply(inverse(pivot), z_images[y], pivot)
        change[u] = multiply((u,), inverse(evaluate(q[u], z_images)))
    rebased = {b: evaluate(w, change) for b, w in words.items()}
    assert omitted <= price(rebased) <= 4 * h + 16 * r + 5 + 2 * omitted
    if physical:
        compile_certificate(order, rebased)


def main():
    cases = compiled = 0
    for r in range(1, 7):
        for destinations in permutations(range(1, r + 1)):
            check(destinations, physical=r <= 4, exhaustive=r <= 5)
            cases += 1
            compiled += r <= 4
    print(f"{cases} full matching word bounds checked; "
          f"{compiled} physical forest bases compiled")


if __name__ == "__main__":
    main()
