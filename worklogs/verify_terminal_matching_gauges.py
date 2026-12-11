"""Minimize the final matching word cost by common-letter cuts in the young free group."""

from itertools import product
from random import Random

import networkx as nx
from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_final_matching_words import matching_data
from verify_stable_portal_word_shuffles import price
from verify_two_face_portal_word_certificates import compile_certificate


def energy(edges, positions):
    return sum(
        weight * len(multiply(inverse(positions[i]), twist, positions[j]))
        for i, j, twist, weight in edges
    )


def best_step(edges, positions, letter):
    # Vertex 0 stays at the root. Source-side vertices append the same letter.
    source, sink = "source", "sink"
    net = nx.DiGraph()
    net.add_nodes_from([source, sink, *range(1, len(positions))])
    unary = [0] * len(positions)

    def arc(i, j, weight):
        prior = net.get_edge_data(i, j, default={}).get("capacity", 0)
        net.add_edge(i, j, capacity=prior + weight)

    for i, j, twist, weight in edges:
        word = multiply(inverse(positions[i]), twist, positions[j])
        if word:
            unary[i] += -weight if word[0] == letter else weight
            unary[j] += -weight if word[-1] == -letter else weight
        elif i != j:
            if not i or not j:
                unary[i or j] += weight
            else:
                arc(i, j, weight)
                arc(j, i, weight)
    offset = 0
    for i, cost in enumerate(unary[1:], 1):
        if cost < 0:
            offset += cost
            arc(source, i, -cost)
        elif cost > 0:
            arc(i, sink, cost)
    value, (shore, _) = nx.minimum_cut(net, source, sink)
    return value + offset, shore - {source}


def minimize(edges, initial, generators):
    positions = list(initial)
    current = energy(edges, positions)
    letters = [signed for g in generators for signed in (g, -g)]
    while True:
        best_delta = 0
        for letter in letters:
            delta, shore = best_step(edges, positions, letter)
            if delta < best_delta:
                best_delta, step, moving = delta, letter, shore
        if not best_delta:
            return current, positions
        for i in moving:
            positions[i] = multiply(positions[i], (step,))
        current += best_delta
        assert energy(edges, positions) == current


def terminal_gauges(destinations, schedule, young_basis=None):
    h, order, words, entries = matching_data(destinations, schedule)
    generators = [y for _, _, _, _, y in entries]
    if young_basis is None:
        young_basis = {y: (y,) for y in generators}
    edges = [(i - 1, i, (), 2) for i in range(1, h + 1)]
    edges.append((h, 0, evaluate(tuple(generators), young_basis), 1))
    for u, v, first, second, y in entries:
        loop = multiply(second, (-y,), inverse(second))
        chord = multiply(first, inverse(second))
        edges.append((v, v, evaluate(loop, young_basis), 2))
        edges.append((u, v, evaluate(chord, young_basis), 2))
    cost, positions = minimize(edges, [()] * (h + 1), generators)
    images = {i: multiply((i,), inverse(positions[i])) for i in range(1, h + 1)}
    images.update(young_basis)
    optimized = {b: evaluate(w, images) for b, w in words.items()}
    assert price(optimized) == 4 * h - 1 + 8 * len(entries) + cost
    compile_certificate(order, optimized)
    return cost, energy(edges, [()] * (h + 1))


def check_small_networks():
    rng = Random(15293)
    letters = (1, -1, 2, -2)
    ball = [(), *((g,) for g in letters)]
    ball.extend((g, k) for g, k in product(letters, repeat=2) if g != -k)
    for _ in range(50):
        edges = [(0, 1, (), 1), (1, 2, (), 1)]
        edges.extend(
            (rng.randrange(3), rng.randrange(3), rng.choice(ball), rng.randint(1, 4))
            for _ in range(4)
        )
        initial = [(), rng.choice(ball), rng.choice(ball)]
        for g in letters:
            delta, _ = best_step(edges, initial, g)
            trial = min(
                energy(
                    edges,
                    [
                        (),
                        *(
                            multiply(p, (g,)) if b else p
                            for p, b in zip(initial[1:], mask)
                        ),
                    ],
                )
                for mask in product((False, True), repeat=2)
            )
            assert delta == trial - energy(edges, initial)
        cost, positions = minimize(edges, initial, (1, 2))
        trial = min(energy(edges, [(), *pair]) for pair in product(ball, repeat=2))
        assert cost <= trial
        if max(map(len, positions)) <= 2:
            assert cost == trial


def main():
    from itertools import permutations

    check_small_networks()
    strict = 0
    for dest in permutations((1, 2, 3)):
        for schedule in permutations((1, 2, 3)):
            cost, raw = terminal_gauges(dest, schedule)
            strict += cost < raw
    # A change of the young basis can be made before minimizing the old words.
    h = 8
    basis = {h + 1: (h + 1, h + 2), h + 2: (h + 2,), h + 3: (h + 3,)}
    terminal_gauges((3, 1, 2), (2, 1, 3), basis)
    print(
        f"50 cut and brute-force network checks; 37 physical compilations; "
        f"{strict}/36 strict energy gains in the chronological basis"
    )


if __name__ == "__main__":
    main()
