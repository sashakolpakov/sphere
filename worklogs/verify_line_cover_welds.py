#!/usr/bin/env python3
"""Verify native K3,3 line covers, two independent chord welds, and tags.

Dependencies: Python standard library only.  No files are written.
Permutations act on the left; compose(a, b) means first b, then a.
Base colour of B_i--W_j is (j-i) mod 3.  The fixed path tree is
B0W0, B0W1, B1W0, B1W2, B2W1, rooted at B0.

The tests certify finite permutation identities and the stated inverse.
They do not construct a triangulated sphere or test a geometric cost bound.
The full-symmetric certificate is a full cycle, a consecutive three-cycle,
and an odd element, rather than enumeration of the generated group.
"""

import argparse
import random
from collections import deque
from itertools import combinations, permutations, product
from math import gcd

BASE_EDGES = tuple(product(range(3), repeat=2))
TREE_EDGES = ((0, 0), (0, 1), (1, 0), (1, 2), (2, 1))
CHORD_EDGES = tuple(edge for edge in BASE_EDGES if edge not in TREE_EDGES)


def compose(after, before):
    return tuple(after[value] for value in before)


def inverse(permutation):
    result = [0] * len(permutation)
    for source, target in enumerate(permutation):
        result[target] = source
    return tuple(result)


def cycles(permutation):
    unseen = set(range(len(permutation)))
    result = []
    while unseen:
        start = min(unseen)
        orbit = []
        current = start
        while current in unseen:
            unseen.remove(current)
            orbit.append(current)
            current = permutation[current]
        assert current == start
        result.append(tuple(orbit))
    return tuple(result)


def sign(permutation):
    return (-1) ** (len(permutation) - len(cycles(permutation)))


def power(permutation, exponent):
    result = tuple(range(len(permutation)))
    while exponent:
        if exponent & 1:
            result = compose(permutation, result)
        permutation = compose(permutation, permutation)
        exponent //= 2
    return result


def cycle_permutation(size, entries):
    result = list(range(size))
    if entries:
        for index, entry in enumerate(entries):
            result[entry] = entries[(index + 1) % len(entries)]
    return tuple(result)


def orbit_components(generators):
    unseen = set(range(len(generators[0])))
    result = []
    while unseen:
        start = min(unseen)
        component = {start}
        unseen.remove(start)
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            for generator in generators:
                target = generator[vertex]
                if target in unseen:
                    unseen.remove(target)
                    component.add(target)
                    queue.append(target)
        result.append(component)
    return result


def grid(q):
    sites = tuple(product(range(q), repeat=3))
    return sites, {site: index for index, site in enumerate(sites)}


def line_table(q, axis, choices):
    sites, index = grid(q)
    result = []
    for site in sites:
        context = site[:axis] + site[axis + 1 :]
        target = list(site)
        target[axis] = choices[context][site[axis]]
        result.append(index[tuple(target)])
    return tuple(result)


def random_tables(q, rng):
    result = {}
    for edge in BASE_EDGES:
        choices = {}
        for context in product(range(q), repeat=2):
            values = list(range(q))
            rng.shuffle(values)
            choices[context] = tuple(values)
        result[edge] = line_table(q, (edge[1] - edge[0]) % 3, choices)
    return result


def native_colours(tables):
    degree = len(tables[BASE_EDGES[0]])
    colours = [[None] * (6 * degree) for _ in range(3)]
    for (black, white), permutation in tables.items():
        colour = (white - black) % 3
        for source, target in enumerate(permutation):
            first = black * degree + source
            second = (white + 3) * degree + target
            colours[colour][first] = second
            colours[colour][second] = first
    for colour in colours:
        assert all(target is not None for target in colour)
        assert all(
            target != source and colour[target] == source
            for source, target in enumerate(colour)
        )
    return tuple(tuple(colour) for colour in colours)


def tree_transports(tables):
    degree = len(tables[BASE_EDGES[0]])
    adjacency = [[] for _ in range(6)]
    for black, white in TREE_EDGES:
        permutation = tables[black, white]
        adjacency[black].append((white + 3, permutation))
        adjacency[white + 3].append((black, inverse(permutation)))
    transports = {0: tuple(range(degree))}
    queue = deque([0])
    while queue:
        vertex = queue.popleft()
        for neighbour, step in adjacency[vertex]:
            if neighbour not in transports:
                transports[neighbour] = compose(step, transports[vertex])
                queue.append(neighbour)
    assert len(transports) == 6
    return transports


def fundamental_generators(tables):
    transports = tree_transports(tables)
    return tuple(
        compose(
            inverse(transports[white + 3]),
            compose(tables[black, white], transports[black]),
        )
        for black, white in CHORD_EDGES
    )


def recover_line_tables(colours, coordinate_labels, q):
    _, index = grid(q)
    degree = q**3
    recovered = {}
    for black, white in BASE_EDGES:
        colour = (white - black) % 3
        permutation = [None] * degree
        for local_vertex in range(degree):
            source = black * degree + local_vertex
            target = colours[colour][source]
            assert target // degree == white + 3
            permutation[index[tuple(coordinate_labels[source])]] = index[
                tuple(coordinate_labels[target])
            ]
        recovered[black, white] = tuple(permutation)
    return recovered


def check_coordinate_cycle_inverse(tables, q):
    sites, _ = grid(q)
    degree = len(sites)
    colours = native_colours(tables)
    coordinate_labels = [[None] * 3 for _ in range(6 * degree)]
    bicolour_counts = []
    for first, second in combinations(range(3), 2):
        components = orbit_components((colours[first], colours[second]))
        missing = 3 - first - second
        for component in components:
            values = {sites[vertex % degree][missing] for vertex in component}
            assert len(values) == 1
            value = values.pop()
            for vertex in component:
                coordinate_labels[vertex][missing] = value
        # A base bicolour return has six steps and visits its cycle once.
        returned = []
        for sheet in range(degree):
            current = sheet
            for colour in (first, second) * 3:
                current = colours[colour][current]
            assert current // degree == 0
            returned.append(current % degree)
        assert len(cycles(tuple(returned))) == len(components)
        assert len(cycles(compose(colours[second], colours[first]))) == 2 * len(
            components
        )
        bicolour_counts.append(len(components))
    assert recover_line_tables(colours, coordinate_labels, q) == tables
    # Destroy the original fibre numbering independently at each base vertex.
    relabelling = tuple(
        vertex * degree + (degree - 1 - sheet + vertex) % degree
        for vertex in range(6)
        for sheet in range(degree)
    )
    relabelled_colours = tuple(
        compose(relabelling, compose(colour, inverse(relabelling)))
        for colour in colours
    )
    relabelled_labels = [None] * (6 * degree)
    for source, target in enumerate(relabelling):
        relabelled_labels[target] = coordinate_labels[source]
    assert recover_line_tables(relabelled_colours, relabelled_labels, q) == tables
    generators = fundamental_generators(tables)
    assert len(orbit_components(colours)) == len(orbit_components(generators))
    return tuple(bicolour_counts)


def weld_chord(tables, chord_index):
    result = dict(tables)
    black, white = CHORD_EDGES[chord_index]
    transports = tree_transports(tables)
    generator = fundamental_generators(tables)[chord_index]
    target_return = compose(
        transports[white + 3], compose(generator, inverse(transports[white + 3]))
    )
    representatives = tuple(sorted(min(orbit) for orbit in cycles(target_return)))
    splice = cycle_permutation(len(generator), representatives)
    result[black, white] = compose(splice, tables[black, white])
    changed = fundamental_generators(result)
    old = fundamental_generators(tables)
    assert len(cycles(changed[chord_index])) == 1
    assert all(
        changed[index] == old[index] for index in range(4) if index != chord_index
    )
    assert sign(changed[chord_index]) == (-1) ** (len(generator) - 1)
    assert sign(splice) == (-1) ** (len(representatives) - 1)
    assert compose(inverse(splice), result[black, white]) == tables[black, white]
    return result, representatives


def undo_weld(tables, chord_index, representatives):
    result = dict(tables)
    edge = CHORD_EDGES[chord_index]
    splice = cycle_permutation(len(tables[edge]), representatives)
    result[edge] = compose(inverse(splice), result[edge])
    rewelded, canonical_representatives = weld_chord(result, chord_index)
    assert canonical_representatives == representatives
    assert rewelded == tables
    return result


def delete_sites(permutation, removed):
    survivors = tuple(site for site in range(len(permutation)) if site not in removed)
    assert survivors == tuple(range(len(survivors)))
    result = []
    for site in survivors:
        target = permutation[site]
        while target in removed:
            target = permutation[target]
        result.append(target)
    return tuple(result)


def check_tag(tables):
    degree = len(tables[BASE_EDGES[0]])
    assert gcd(degree, 3) == 1
    new_sites = (degree, degree + 1, degree + 2)
    transports = tree_transports(tables)
    old = fundamental_generators(tables)
    assert all(len(cycles(generator)) == 1 for generator in old[:2])
    extended = {edge: permutation + new_sites for edge, permutation in tables.items()}
    tag_cycle = cycle_permutation(degree + 3, new_sites)
    for edge in CHORD_EDGES[:2]:
        extended[edge] = compose(tag_cycle, extended[edge])
    first_chord = CHORD_EDGES[0]
    target_origin = transports[first_chord[1] + 3][0]
    actual_splice = cycle_permutation(degree + 3, (target_origin, degree))
    extended[first_chord] = compose(actual_splice, extended[first_chord])
    generators = fundamental_generators(extended)
    root_splice = cycle_permutation(degree + 3, (0, degree))
    expected_first = compose(root_splice, compose(tag_cycle, old[0] + new_sites))
    expected_second = compose(tag_cycle, old[1] + new_sites)
    assert generators == (
        expected_first,
        expected_second,
        old[2] + new_sites,
        old[3] + new_sites,
    )
    first, second = generators[:2]
    assert len(cycles(first)) == 1
    isolated = power(second, degree)
    assert {site for site, target in enumerate(isolated) if target != site} == set(
        new_sites
    )
    assert max(map(len, cycles(isolated))) == 3
    assert first[degree] == degree + 1 and first[degree + 1] == degree + 2
    assert first[degree + 2] == 0
    assert sign(first) == (-1) ** (degree + 2)
    assert sign(second) == (-1) ** (degree - 1)
    assert {sign(first), sign(second)} == {-1, 1}
    # Identify the tag and its attachment without its numerical names.
    tag_support = next(set(orbit) for orbit in cycles(second) if len(orbit) == 3)
    assert tag_support == set(new_sites)
    incoming = inverse(first)
    tag_entries = [site for site in tag_support if incoming[site] not in tag_support]
    assert len(tag_entries) == 1
    recovered_tag = (
        tag_entries[0],
        first[tag_entries[0]],
        first[first[tag_entries[0]]],
    )
    assert recovered_tag == new_sites
    assert first[recovered_tag[-1]] == 0
    assert len(orbit_components(native_colours(extended))) == 1
    # The tag is removed in the actual edge tables, not only in the gauges.
    recovered = {
        edge: delete_sites(permutation, set(new_sites))
        for edge, permutation in extended.items()
    }
    assert recovered == tables


def check_case(tables, q):
    counts = check_coordinate_cycle_inverse(tables, q)
    first, first_representatives = weld_chord(tables, 0)
    both, second_representatives = weld_chord(first, 1)
    assert len(orbit_components(native_colours(first))) == 1
    assert tree_transports(tables) == tree_transports(both)
    recovered = undo_weld(both, 1, second_representatives)
    recovered = undo_weld(recovered, 0, first_representatives)
    assert recovered == tables
    if gcd(q**3, 3) == 1:
        check_tag(both)
    return counts


def check_small_exhaustion(q, all_lines):
    identity = tuple(range(q**3))
    contexts = tuple(product(range(q), repeat=2))
    local_permutations = tuple(permutations(range(q)))
    assignments = (
        product(local_permutations, repeat=len(contexts))
        if all_lines
        else ((choice,) for choice in local_permutations)
    )
    catalogues = []
    for choices in assignments:
        functions = dict.fromkeys(contexts, tuple(range(q)))
        functions.update(zip(contexts, choices))
        catalogues.append(
            tuple(
                line_table(q, (edge[1] - edge[0]) % 3, functions)
                for edge in CHORD_EDGES[:2]
            )
        )
    count = 0
    for first, second in product(catalogues, repeat=2):
        tables = dict.fromkeys(BASE_EDGES, identity)
        tables[CHORD_EDGES[0]] = first[0]
        tables[CHORD_EDGES[1]] = second[1]
        check_case(tables, q)
        count += 1
    scope = "all lines on two chords" if all_lines else "one line on each of two chords"
    print(f"q={q}: exhausted {count} cases ({scope}); PASS")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=int, default=8)
    parser.add_argument("--seed", type=int, default=20261209)
    args = parser.parse_args()
    assert args.trials >= 0
    assert CHORD_EDGES == ((0, 2), (1, 1), (2, 0), (2, 2))
    check_small_exhaustion(2, all_lines=True)
    check_small_exhaustion(3, all_lines=False)
    rng = random.Random(args.seed)
    for q in (2, 3, 4, 9):
        identity = tuple(range(q**3))
        samples = [check_case(dict.fromkeys(BASE_EDGES, identity), q)]
        samples.extend(check_case(random_tables(q, rng), q) for _ in range(args.trials))
        ranges = tuple((min(values), max(values)) for values in zip(*samples))
        tagged = (
            "tag and parity PASS"
            if gcd(q**3, 3) == 1
            else "tag correctly skipped (3 divides degree)"
        )
        print(
            f"q={q}: {len(samples)} identity/random cases; "
            f"bicolour count ranges {ranges}; {tagged}"
        )
    print(
        "All native involution, orbit, inverse, independent weld, and tag checks passed."
    )


if __name__ == "__main__":
    main()
