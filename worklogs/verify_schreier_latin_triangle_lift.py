#!/usr/bin/env python3
"""Check the Euler split / simple double lift on the completed q8 supports.

This reads the existing support census.  It does not enumerate face gluings,
recognize manifolds, or construct triangulated sphere hosts.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import time
from collections import Counter, defaultdict, deque
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ColouredEdge:
    first: int
    second: int
    colour: int


def physical_edges(face_mates: list[int]) -> list[tuple[int, int]]:
    """Read each physical dual edge once, retaining loops and multiplicities."""
    assert len(face_mates) % 4 == 0
    assert all(mate != dart for dart, mate in enumerate(face_mates))
    assert all(face_mates[mate] == dart for dart, mate in enumerate(face_mates))
    return [
        (dart // 4, mate // 4) for dart, mate in enumerate(face_mates) if dart < mate
    ]


def euler_orientation(
    vertex_count: int, edges: list[tuple[int, int]]
) -> list[tuple[int, int]]:
    """Orient the deterministic Hierholzer circuit starting at vertex zero."""
    incident: list[list[int]] = [[] for _ in range(vertex_count)]
    for edge_number, (first, second) in enumerate(edges):
        incident[first].append(edge_number)
        incident[second].append(edge_number)
    assert all(len(edge_list) == 4 for edge_list in incident)

    used = [False] * len(edges)
    next_incidence = [0] * vertex_count
    vertex_stack = [0]
    edge_stack: list[tuple[int, int, int]] = []
    reverse_circuit: list[tuple[int, int, int]] = []
    while vertex_stack:
        current = vertex_stack[-1]
        choices = incident[current]
        while next_incidence[current] < len(choices):
            edge_number = choices[next_incidence[current]]
            if not used[edge_number]:
                break
            next_incidence[current] += 1
        if next_incidence[current] == len(choices):
            vertex_stack.pop()
            if edge_stack:
                reverse_circuit.append(edge_stack.pop())
            continue
        edge_number = choices[next_incidence[current]]
        used[edge_number] = True
        first, second = edges[edge_number]
        following = second if current == first else first
        vertex_stack.append(following)
        edge_stack.append((current, following, edge_number))

    circuit = list(reversed(reverse_circuit))
    assert all(used) and len(circuit) == len(edges)
    assert circuit[0][0] == 0
    assert all(
        circuit[index][1] == circuit[(index + 1) % len(circuit)][0]
        for index in range(len(circuit))
    )
    oriented: list[tuple[int, int] | None] = [None] * len(edges)
    for first, second, edge_number in circuit:
        oriented[edge_number] = (first, second)
    assert Counter(first for first, _, _ in circuit) == Counter(
        {vertex: 2 for vertex in range(vertex_count)}
    )
    assert Counter(second for _, second, _ in circuit) == Counter(
        {vertex: 2 for vertex in range(vertex_count)}
    )
    assert all(edge is not None for edge in oriented)
    return [edge for edge in oriented if edge is not None]


def split_and_colour(
    vertex_count: int, oriented: list[tuple[int, int]]
) -> list[ColouredEdge]:
    """Use black=2v, white=2v+1; alternate colours on the other two-factor."""
    edges = [
        ColouredEdge(2 * vertex, 2 * vertex + 1, 0) for vertex in range(vertex_count)
    ]
    remaining = [(2 * first, 2 * second + 1) for first, second in oriented]
    incident: list[list[int]] = [[] for _ in range(2 * vertex_count)]
    for edge_number, (first, second) in enumerate(remaining):
        incident[first].append(edge_number)
        incident[second].append(edge_number)
    assert all(len(edge_list) == 2 for edge_list in incident)
    colours = [-1] * len(remaining)
    for start_edge, endpoints in enumerate(remaining):
        if colours[start_edge] != -1:
            continue
        start_vertex = min(endpoints)
        current_vertex = start_vertex
        current_edge = start_edge
        current_colour = 1
        while True:
            assert colours[current_edge] == -1
            colours[current_edge] = current_colour
            first, second = remaining[current_edge]
            following = second if current_vertex == first else first
            choices = incident[following]
            following_edge = choices[0] if choices[1] == current_edge else choices[1]
            current_colour = 3 - current_colour
            if following_edge == start_edge:
                assert following == start_vertex and current_colour == 1
                break
            current_vertex, current_edge = following, following_edge
    edges.extend(
        ColouredEdge(first, second, colours[edge_number])
        for edge_number, (first, second) in enumerate(remaining)
    )
    for vertex in range(2 * vertex_count):
        assert sorted(
            edge.colour for edge in edges if vertex in (edge.first, edge.second)
        ) == [0, 1, 2]
    assert all(edge.first % 2 != edge.second % 2 for edge in edges)
    return edges


def connected_without_edge(
    vertex_count: int, edges: list[ColouredEdge], omitted: int
) -> bool:
    adjacency: list[list[int]] = [[] for _ in range(vertex_count)]
    for edge_number, edge in enumerate(edges):
        if edge_number != omitted:
            adjacency[edge.first].append(edge.second)
            adjacency[edge.second].append(edge.first)
    seen = {0}
    queue = deque([0])
    while queue:
        for following in adjacency[queue.popleft()]:
            if following not in seen:
                seen.add(following)
                queue.append(following)
    return len(seen) == vertex_count


def choose_signs(vertex_count: int, edges: list[ColouredEdge]) -> tuple[list[int], int]:
    """Give every parallel pair opposite signs, or sign one nonbridge edge."""
    parallel: dict[tuple[int, int], list[int]] = defaultdict(list)
    for edge_number, edge in enumerate(edges):
        parallel[tuple(sorted((edge.first, edge.second)))].append(edge_number)
    assert max(map(len, parallel.values())) <= 2
    signs = [0] * len(edges)
    pair_count = 0
    for edge_numbers in parallel.values():
        if len(edge_numbers) == 2:
            signs[edge_numbers[1]] = 1
            pair_count += 1
    if pair_count == 0:
        selected = next(
            edge_number
            for edge_number in range(len(edges))
            if connected_without_edge(vertex_count, edges, edge_number)
        )
        signs[selected] = 1
    return signs, pair_count


def double_lift(
    vertex_count: int, edges: list[ColouredEdge], signs: list[int]
) -> tuple[list[list[int]], list[int]]:
    permutations = [[-1] * (2 * vertex_count) for _ in range(3)]
    for edge, sign in zip(edges, signs, strict=True):
        for sheet in range(2):
            first = 2 * edge.first + sheet
            second = 2 * edge.second + (sheet ^ sign)
            row = permutations[edge.colour]
            assert row[first] == row[second] == -1
            row[first], row[second] = second, first
    deck = [vertex ^ 1 for vertex in range(2 * vertex_count)]
    for vertex in range(2 * vertex_count):
        neighbours = [row[vertex] for row in permutations]
        assert vertex not in neighbours and len(set(neighbours)) == 3
        for row in permutations:
            assert row[row[vertex]] == vertex
            assert row[deck[vertex]] == deck[row[vertex]]
    rooted_code(permutations, 0)  # Also asserts connectedness.
    return permutations, deck


def rooted_code(
    permutations: list[list[int]], root: int, deck: list[int] | None = None
) -> tuple[int, ...]:
    """Canonical discovery order from a root, with generator names fixed."""
    labels = [-1] * len(permutations[0])
    labels[root] = 0
    order = [root]
    for vertex in order:
        for row in permutations:
            following = row[vertex]
            if labels[following] == -1:
                labels[following] = len(order)
                order.append(following)
    assert len(order) == len(labels), "The lift must be connected."
    code: list[int] = []
    for vertex in order:
        code.extend(labels[row[vertex]] for row in permutations)
        if deck is not None:
            code.append(labels[deck[vertex]])
    return tuple(code)


def canonical_code(
    permutations: list[list[int]], deck: list[int] | None = None
) -> tuple[int, ...]:
    return min(
        rooted_code(permutations, root, deck) for root in range(len(permutations[0]))
    )


def check_midpoint_inverse(permutations: list[list[int]], deck: list[int]) -> None:
    vertex_count = len(permutations[0])
    midpoint_values: list[list[int]] = []
    for row in permutations:
        values = [-1] * vertex_count
        next_value = 0
        for vertex, neighbour in enumerate(row):
            if vertex < neighbour:
                values[vertex] = values[neighbour] = next_value
                next_value += 1
        assert next_value == vertex_count // 2
        assert set(Counter(values).values()) == {2}
        midpoint_values.append(values)

    triples = [
        tuple(values[vertex] for values in midpoint_values)
        for vertex in range(vertex_count)
    ]
    assert len(set(triples)) == vertex_count
    for first in range(vertex_count):
        for second in range(first):
            assert sum(a == b for a, b in zip(triples[first], triples[second])) <= 1

    for colour, values in enumerate(midpoint_values):
        buckets: dict[int, list[int]] = defaultdict(list)
        for vertex, value in enumerate(values):
            buckets[value].append(vertex)
        recovered = [-1] * vertex_count
        for first, second in buckets.values():
            recovered[first], recovered[second] = second, first
            assert values[deck[first]] == values[deck[second]]
            assert values[deck[first]] != values[first]
        assert recovered == permutations[colour]


def check_deck_quotient(
    permutations: list[list[int]],
    deck: list[int],
    original_edges: list[tuple[int, int]],
) -> None:
    """Quotient by the actual deck map, then contract the colour-zero matching."""
    orbit = [-1] * len(deck)
    representatives: list[int] = []
    for vertex in range(len(deck)):
        if orbit[vertex] == -1:
            assert deck[vertex] != vertex and deck[deck[vertex]] == vertex
            orbit[vertex] = orbit[deck[vertex]] = len(representatives)
            representatives.append(vertex)
    quotient = [
        [orbit[row[vertex]] for vertex in representatives] for row in permutations
    ]
    for colour, row in enumerate(quotient):
        for vertex, representative in enumerate(representatives):
            assert orbit[permutations[colour][deck[representative]]] == row[vertex]
            assert row[row[vertex]] == vertex and row[vertex] != vertex

    contracted = [-1] * len(representatives)
    next_vertex = 0
    for vertex, neighbour in enumerate(quotient[0]):
        if contracted[vertex] == -1:
            assert contracted[neighbour] == -1
            contracted[vertex] = contracted[neighbour] = next_vertex
            next_vertex += 1
    recovered_edges = Counter(
        tuple(sorted((contracted[vertex], contracted[neighbour])))
        for row in quotient[1:]
        for vertex, neighbour in enumerate(row)
        if vertex < neighbour
    )
    assert recovered_edges == Counter(tuple(sorted(edge)) for edge in original_edges)


def read_statuses(path: Path, pairings: list[dict]) -> dict[int, str]:
    statuses: dict[int, str] = {}
    for line in path.read_text().splitlines():
        record = json.loads(line)
        pairing = record["pairing"]
        assert record["status"] in {"supported", "exhausted"}
        assert record["graph_sha256"] == pairings[pairing]["sha256"]
        if pairing in statuses:
            assert statuses[pairing] == record["status"]
        statuses[pairing] = record["status"]
    assert set(statuses) == set(range(len(pairings)))
    return statuses


def file_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    directory = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--pairings",
        type=Path,
        default=directory / "euler-matching-support-n8-pairings.json",
    )
    parser.add_argument(
        "--checkpoints",
        type=Path,
        default=directory / "euler-matching-support-n8-checkpoints.jsonl",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=directory / "schreier-latin-triangle-lift-n8.json",
    )
    arguments = parser.parse_args()
    started = time.perf_counter()
    metadata = json.loads(arguments.pairings.read_text())
    pairings = metadata["pairings"]
    original_vertex_count = metadata["N"]
    assert original_vertex_count >= 2
    assert len(pairings) == metadata["canonical_pairings"]
    statuses = read_statuses(arguments.checkpoints, pairings)

    classes: dict[tuple[int, ...], list[int]] = defaultdict(list)
    deck_classes: set[tuple[int, ...]] = set()
    parallel_pair_histogram: Counter[int] = Counter()
    for record in pairings:
        pairing = record["pairing"]
        assert pairing == len(deck_classes)
        original_edges = physical_edges(record["face_mates"])
        oriented = euler_orientation(original_vertex_count, original_edges)
        split_edges = split_and_colour(original_vertex_count, oriented)
        signs, parallel_pairs = choose_signs(2 * original_vertex_count, split_edges)
        parallel_pair_histogram[parallel_pairs] += 1
        permutations, deck = double_lift(2 * original_vertex_count, split_edges, signs)
        check_midpoint_inverse(permutations, deck)
        check_deck_quotient(permutations, deck, original_edges)
        classes[canonical_code(permutations)].append(pairing)
        marked_code = canonical_code(permutations, deck)
        assert marked_code not in deck_classes
        deck_classes.add(marked_code)

    supported_classes = 0
    exhausted_only_classes = 0
    cross_status_collisions: list[dict] = []
    collisions: list[dict] = []
    for code, members in classes.items():
        source_statuses = {statuses[pairing] for pairing in members}
        supported_classes += "supported" in source_statuses
        exhausted_only_classes += source_statuses == {"exhausted"}
        if len(members) > 1:
            collision = {
                "code_sha256": hashlib.sha256(bytes(code)).hexdigest(),
                "pairings": members,
                "supported_pairings": [
                    p for p in members if statuses[p] == "supported"
                ],
                "exhausted_pairings": [
                    p for p in members if statuses[p] == "exhausted"
                ],
            }
            collisions.append(collision)
            if len(source_statuses) > 1:
                cross_status_collisions.append(collision)

    summary = {
        "original_tetrahedra": original_vertex_count,
        "input_supports": len(pairings),
        "input_status_counts": dict(sorted(Counter(statuses.values()).items())),
        "split_vertices": 2 * original_vertex_count,
        "lift_vertices": 4 * original_vertex_count,
        "lift_edges": 6 * original_vertex_count,
        "midpoint_values_per_colour": 2 * original_vertex_count,
        "latin_triples": 4 * original_vertex_count,
        "midpoint_degree": 2,
        "all_construction_and_inverse_checks_passed": True,
        "generator_preserving_classes": len(classes),
        "sphere_supported_classes": supported_classes,
        "exhausted_source_only_classes": exhausted_only_classes,
        "deck_marked_classes": len(deck_classes),
        "class_fibre_histogram": dict(
            sorted(Counter(map(len, classes.values())).items())
        ),
        "base_parallel_pair_histogram": dict(sorted(parallel_pair_histogram.items())),
        "collision_class_count": len(collisions),
        "cross_status_collision_class_count": len(cross_status_collisions),
        "collisions": collisions,
        "cross_status_collisions": cross_status_collisions,
        "pairings_sha256": file_digest(arguments.pairings),
        "checkpoints_sha256": file_digest(arguments.checkpoints),
        "seconds": time.perf_counter() - started,
        "scope": (
            "Exact finite graph verification using the completed support census; "
            "no face-gluing enumeration, manifold recognition, or sphere mesh construction. "
            "Exhausted refers to the original eight-vertex support only."
        ),
    }
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                key: value
                for key, value in summary.items()
                if key not in {"collisions", "cross_status_collisions"}
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
