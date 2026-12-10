#!/usr/bin/env python3
"""Count dihedral Euler-matching classes from the completed support census.

The total uses Burnside's lemma.  Only sphere-negative supports have their
three local dart transitions per vertex enumerated.  No face gluings or
manifold recognition are performed.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import time
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from math import prod
from pathlib import Path

LOCAL_MATES = ((1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0))


def dihedral_permutations(stations: int) -> list[tuple[int, ...]]:
    return [
        tuple((offset + direction * index) % stations for index in range(stations))
        for direction in (1, -1)
        for offset in range(stations)
    ]


def cycle_multiplicities(permutation: tuple[int, ...]) -> Counter[int]:
    seen: set[int] = set()
    multiplicities: Counter[int] = Counter()
    for start in range(len(permutation)):
        if start in seen:
            continue
        length = 0
        current = start
        while current not in seen:
            seen.add(current)
            length += 1
            current = permutation[current]
        assert current == start
        multiplicities[length] += 1
    return multiplicities


@cache
def fixed_cycle_matchings(cycle_length: int, cycle_count: int) -> int:
    """Pair equal-length cycles, or use the antipodal matching on an even cycle."""
    if cycle_count == 0:
        return 1
    if cycle_count < 0:
        return 0
    answer = 0
    if cycle_length % 2 == 0:
        answer += fixed_cycle_matchings(cycle_length, cycle_count - 1)
    if cycle_count >= 2:
        answer += (
            (cycle_count - 1)
            * cycle_length
            * fixed_cycle_matchings(cycle_length, cycle_count - 2)
        )
    return answer


def fixed_matchings(permutation: tuple[int, ...]) -> int:
    return prod(
        fixed_cycle_matchings(length, multiplicity)
        for length, multiplicity in cycle_multiplicities(permutation).items()
    )


def conjugate_matching(
    partner: tuple[int, ...], permutation: tuple[int, ...]
) -> tuple[int, ...]:
    transported = [-1] * len(partner)
    for station, mate in enumerate(partner):
        transported[permutation[station]] = permutation[mate]
    return tuple(transported)


def matching_orbit(
    partner: tuple[int, ...], dihedral: list[tuple[int, ...]]
) -> set[tuple[int, ...]]:
    return {conjugate_matching(partner, permutation) for permutation in dihedral}


def partner_from_word(word: list[int]) -> tuple[int, ...]:
    positions: dict[int, list[int]] = defaultdict(list)
    for station, vertex in enumerate(word):
        positions[vertex].append(station)
    partner = [-1] * len(word)
    for occurrences in positions.values():
        assert len(occurrences) == 2
        first, second = occurrences
        partner[first], partner[second] = second, first
    assert all(mate >= 0 and mate != station for station, mate in enumerate(partner))
    return tuple(partner)


def connected_euler_words(face_mates: list[int]):
    """Fix outgoing dart zero; each connected transition has a 2N-site orbit."""
    vertices = len(face_mates) // 4
    stations = 2 * vertices
    original_edges = Counter(
        tuple(sorted((dart // 4, mate // 4)))
        for dart, mate in enumerate(face_mates)
        if dart < mate
    )
    for choices in product(range(3), repeat=vertices):
        transitions = [
            4 * vertex + local_mate
            for vertex, choice in enumerate(choices)
            for local_mate in LOCAL_MATES[choice]
        ]
        orbit: list[int] = []
        current = 0
        while not orbit or current != 0:
            orbit.append(current)
            current = transitions[face_mates[current]]
            assert len(orbit) <= stations
        if len(orbit) != stations:
            continue
        assert len(set(orbit)) == stations
        assert set(orbit).isdisjoint(face_mates[dart] for dart in orbit)
        assert set(orbit) | {face_mates[dart] for dart in orbit} == set(
            range(4 * vertices)
        )
        word = [dart // 4 for dart in orbit]
        assert Counter(word) == Counter({vertex: 2 for vertex in range(vertices)})
        assert (
            Counter(
                tuple(sorted((word[index], word[(index + 1) % stations])))
                for index in range(stations)
            )
            == original_edges
        )
        yield word


def digest(path: Path) -> str:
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
        default=directory / "euler-matching-dihedral-orbits-n8.json",
    )
    arguments = parser.parse_args()
    started = time.perf_counter()
    metadata = json.loads(arguments.pairings.read_text())
    records = metadata["pairings"]
    vertices = metadata["N"]
    stations = 2 * vertices
    dihedral = dihedral_permutations(stations)
    group_order = len(dihedral)
    assert len(set(dihedral)) == group_order == 2 * stations

    statuses: dict[int, str] = {}
    for line in arguments.checkpoints.read_text().splitlines():
        checkpoint = json.loads(line)
        pairing = checkpoint["pairing"]
        assert pairing not in statuses
        assert checkpoint["graph_sha256"] == records[pairing]["sha256"]
        assert checkpoint["status"] in {"supported", "exhausted"}
        statuses[pairing] = checkpoint["status"]
    assert set(statuses) == set(range(len(records)))

    burnside_total = [fixed_matchings(permutation) for permutation in dihedral]
    rooted_matching_count = prod(range(1, stations, 2))
    assert burnside_total[0] == rooted_matching_count == metadata["matching_mass"]
    assert sum(burnside_total) % group_order == 0
    all_orbits = sum(burnside_total) // group_order

    negative_representatives: set[tuple[int, ...]] = set()
    negative_labelled_matchings: set[tuple[int, ...]] = set()
    graph_checks: list[dict] = []
    for record in records:
        pairing = record["pairing"]
        if statuses[pairing] != "exhausted":
            continue
        representatives: set[tuple[int, ...]] = set()
        canonical_cache: dict[tuple[int, ...], tuple[int, ...]] = {}
        connected_transitions = 0
        for word in connected_euler_words(record["face_mates"]):
            connected_transitions += 1
            partner = partner_from_word(word)
            if partner not in canonical_cache:
                orbit = matching_orbit(partner, dihedral)
                representative = min(orbit)
                for member in orbit:
                    canonical_cache[member] = representative
            representatives.add(canonical_cache[partner])
        assert connected_transitions == record["euler_transitions"]
        assert negative_representatives.isdisjoint(representatives)

        orbit_sizes: Counter[int] = Counter()
        graph_labelled_matchings: set[tuple[int, ...]] = set()
        for representative in representatives:
            orbit = matching_orbit(representative, dihedral)
            assert group_order % len(orbit) == 0
            assert graph_labelled_matchings.isdisjoint(orbit)
            graph_labelled_matchings.update(orbit)
            orbit_sizes[len(orbit)] += 1
        orbit_mass = sum(size * count for size, count in orbit_sizes.items())
        assert orbit_mass == len(graph_labelled_matchings) == record["matching_mass"]
        assert negative_labelled_matchings.isdisjoint(graph_labelled_matchings)
        negative_representatives.update(representatives)
        negative_labelled_matchings.update(graph_labelled_matchings)
        graph_checks.append(
            {
                "pairing": pairing,
                "connected_euler_transitions": connected_transitions,
                "dihedral_orbits": len(representatives),
                "orbit_size_histogram": dict(sorted(orbit_sizes.items())),
                "orbit_size_sum": orbit_mass,
                "stored_matching_mass": record["matching_mass"],
            }
        )

    burnside_negative = [
        sum(
            all(
                partner[permutation[index]] == permutation[partner[index]]
                for index in range(stations)
            )
            for partner in negative_labelled_matchings
        )
        for permutation in dihedral
    ]
    negative_orbits = len(negative_representatives)
    assert sum(burnside_negative) == group_order * negative_orbits
    negative_mass = sum(
        record["matching_mass"]
        for record in records
        if statuses[record["pairing"]] == "exhausted"
    )
    assert burnside_negative[0] == len(negative_labelled_matchings) == negative_mass
    burnside_supported = [
        total - negative
        for total, negative in zip(burnside_total, burnside_negative, strict=True)
    ]
    assert all(count >= 0 for count in burnside_supported)
    supported_orbits = all_orbits - negative_orbits
    assert sum(burnside_supported) == group_order * supported_orbits

    fixed_point_table = [
        {
            "kind": "rotation" if index < stations else "reflection",
            "offset": index % stations,
            "station_cycle_multiplicities": dict(
                sorted(cycle_multiplicities(permutation).items())
            ),
            "all_fixed_matchings": burnside_total[index],
            "negative_fixed_matchings": burnside_negative[index],
            "supported_fixed_matchings": burnside_supported[index],
        }
        for index, permutation in enumerate(dihedral)
    ]
    summary = {
        "original_tetrahedra": vertices,
        "stations": stations,
        "dihedral_group_order": group_order,
        "all_labelled_station_matchings": rooted_matching_count,
        "negative_labelled_station_matchings": negative_mass,
        "supported_labelled_station_matchings": rooted_matching_count - negative_mass,
        "all_dihedral_orbits": all_orbits,
        "negative_dihedral_orbits": negative_orbits,
        "sphere_supported_dihedral_orbits": supported_orbits,
        "input_support_status_counts": dict(sorted(Counter(statuses.values()).items())),
        "enumerated_negative_transition_systems": len(graph_checks) * 3**vertices,
        "all_negative_graph_mass_checks_passed": True,
        "negative_burnside_check_passed": True,
        "negative_graph_checks": graph_checks,
        "burnside_fixed_point_table": fixed_point_table,
        "pairings_sha256": digest(arguments.pairings),
        "checkpoints_sha256": digest(arguments.checkpoints),
        "seconds": time.perf_counter() - started,
        "scope": (
            "Exact dihedral orbits of Euler matching diagrams using the completed "
            "support census. Only negative supports' local transitions are enumerated; "
            "no face-gluing search or manifold recognition."
        ),
    }
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                key: value
                for key, value in summary.items()
                if key not in {"negative_graph_checks", "burnside_fixed_point_table"}
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
