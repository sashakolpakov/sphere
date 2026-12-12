"""Exhaust the two-tour permutation construction on two or three input sites.

Run with Python's standard library. The default tests both orders of two sites.
Pass 3 to test all six orders of three sites. Each output permutation must
recover the input order and the named endpoints of every dart of the first tour.
"""

import argparse
from collections import Counter, defaultdict
from itertools import permutations, product

if not __debug__:
    raise RuntimeError("This verifier requires assertions. Run without Python optimization.")


def dart_heads(order):
    """Number vertices a_i, b_i consecutively. Darts 3v, 3v+1, 3v+2 leave v."""
    vertex_count = 2 * len(order)
    next_block = dict(zip(order, order[1:] + order[:1], strict=True))
    heads = []
    for tail in range(vertex_count):
        block, vertex_type = divmod(tail, 2)
        a_head = (tail + 1) % vertex_count
        b_head = 2 * next_block[block] + 1 if vertex_type == 0 else 2 * block
        assert a_head != b_head
        heads.extend((a_head, b_head, b_head))
    return heads


def rooted_tours(heads):
    """Dart zero is the prescribed first edge from a_0 to b_0."""
    path = [0]
    used = {0}

    def extend():
        head = heads[path[-1]]
        if len(path) == len(heads):
            if head == 0:
                yield tuple(path)
            return
        for dart in range(3 * head, 3 * head + 3):
            if dart not in used:
                path.append(dart)
                used.add(dart)
                yield from extend()
                used.remove(dart)
                path.pop()

    yield from extend()


def complementary_readings(heads, tour, start):
    """Try the two matchings making a single local hexagon at each vertex."""
    turns = defaultdict(list)
    for incoming, outgoing in zip(tour, tour[1:] + tour[:1], strict=True):
        turns[heads[incoming]].append((incoming, outgoing))

    options = []
    for vertex in range(len(heads) // 3):
        pairs = turns[vertex]
        assert len(pairs) == 3
        # Relative to the first matching, the second must be a three-cycle.
        options.append([
            [(incoming, pairs[(index + shift) % 3][1]) for index, (incoming, _) in enumerate(pairs)]
            for shift in (1, 2)
        ])

    first_tour_index = {dart: index for index, dart in enumerate(tour)}
    for local_choices in product(*options):
        successor = dict(pair for matching in local_choices for pair in matching)
        dart = start
        reading = []
        while True:
            reading.append(first_tour_index[dart])
            dart = successor[dart]
            if dart == start:
                break
        if len(reading) == len(tour):
            yield tuple(reading)


def recover(reading):
    """Recover both named cycles from the two successor orders alone."""
    dart_count = len(reading)
    vertex_count = dart_count // 3
    assert dart_count % 3 == 0 and set(reading) == set(range(dart_count))
    second_successor = dict(zip(reading, reading[1:] + reading[:1], strict=True))
    parent = list(range(dart_count))

    def representative(dart):
        while parent[dart] != dart:
            dart = parent[dart]
        return dart

    # The two successors after an incoming dart start at the same vertex.
    # The single local hexagon connects all three outgoing darts.
    for dart in range(dart_count):
        first_next = (dart + 1) % dart_count
        parent[representative(first_next)] = representative(second_successor[dart])
    tails = [representative(dart) for dart in range(dart_count)]
    assert sorted(Counter(tails).values()) == [3] * vertex_count

    multiplicities = defaultdict(Counter)
    ordered_edges = list(zip(tails, tails[1:] + tails[:1], strict=True))
    for tail, head in ordered_edges:
        multiplicities[tail][head] += 1
    single, doubled = {}, {}
    for tail, row in multiplicities.items():
        assert sorted(row.values()) == [1, 2]
        single[tail], doubled[tail] = sorted(row, key=row.get)

    names = {}
    vertex = tails[0]
    while vertex not in names:
        names[vertex] = len(names)
        vertex = single[vertex]
    assert len(names) == vertex_count and vertex == tails[0] and single[vertex] == tails[1]

    root = tails[reading[0]]
    assert doubled[root] == tails[(reading[0] + 1) % dart_count]
    order = []
    vertex = root
    for _ in range(vertex_count // 2):
        assert names[vertex] % 2 == 1 and names[doubled[vertex]] == names[vertex] - 1
        order.append(names[vertex] // 2)
        vertex = doubled[doubled[vertex]]
    assert vertex == root and len(set(order)) == vertex_count // 2
    return tuple(order), tuple((names[tail], names[head]) for tail, head in ordered_edges)


def check(site_count):
    selected_outputs, all_outputs = Counter(), Counter()
    tours_per_order, complements_per_tour = Counter(), Counter()
    decoded = {}
    for order in permutations(range(site_count)):
        heads = dart_heads(order)
        # Start S at the first of the two labelled B darts leaving b_order[0].
        start = 3 * (2 * order[0] + 1) + 1
        tour_count = 0
        for tour in rooted_tours(heads):
            tour_count += 1
            expected = order, tuple((dart // 3, heads[dart]) for dart in tour)
            completion_count = 0
            for reading in complementary_readings(heads, tour, start):
                if reading not in decoded:
                    decoded[reading] = recover(reading)
                assert decoded[reading] == expected
                if completion_count == 0:
                    selected_outputs[reading] += 1
                all_outputs[reading] += 1
                completion_count += 1
            assert completion_count > 0
            complements_per_tour[completion_count] += 1
        tours_per_order[tour_count] += 1

    expected_counts = {2: ({240: 2}, 60, 372), 3: ({4032: 3, 7488: 3}, 1080, 20880)}
    assert (tours_per_order, len(selected_outputs), len(all_outputs)) == expected_counts[site_count]
    fibre = 2 ** (2 * site_count - 1)
    assert set(selected_outputs.values()) == set(all_outputs.values()) == {fibre}
    print(f"Sites={site_count}, tours per input={dict(sorted(tours_per_order.items()))}")
    print(f"Complementary tours per first tour={dict(sorted(complements_per_tour.items()))}")
    print(f"Selecting one complement gives {len(selected_outputs)} outputs. "
          f"Using all complements gives {len(all_outputs)}. Each fibre has size {fibre}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sites", type=int, choices=(2, 3), default=2, nargs="?")
    check(parser.parse_args().sites)
