#!/usr/bin/env python3
"""Independently verify the pinned-edge two-site bijection, without geometry."""

import argparse
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path


def full_cycles(sites):
    """Enumerate each directed full cycle once, fixing its first site."""
    root, *remaining = sites
    for tail in itertools.permutations(remaining):
        word = (root,) + tail
        yield {site: word[(index + 1) % len(word)] for index, site in enumerate(word)}


def is_full(permutation, sites):
    root = sites[0]
    visited = {root}
    current = permutation[root]
    while current not in visited:
        visited.add(current)
        current = permutation[current]
    return current == root and visited == set(sites)


def first_return(permutation, retained_sites):
    retained = set(retained_sites)
    result = {}
    for site in retained_sites:
        current = permutation[site]
        while current not in retained:
            current = permutation[current]
        result[site] = current
    return result


def successor(sites):
    return {site: sites[(index + 1) % len(sites)] for index, site in enumerate(sites)}


def has_two_full_returns(permutation, reference, sites):
    inverse_reference = {target: source for source, target in reference.items()}
    relative = {site: inverse_reference[permutation[site]] for site in sites}
    return is_full(permutation, sites) and is_full(relative, sites)


def extend_at_site(data_cycle, selected_site):
    result = dict(data_cycle)
    result[0] = 2
    if selected_site == 0:
        result[2] = 1
        result[1] = data_cycle[0]
    else:
        result[2] = data_cycle[0]
        result[selected_site] = 1
        result[1] = data_cycle[selected_site]
    return result


def decode_pinned(output, old_sites):
    recovered_cycle = first_return(output, old_sites)
    without_two = first_return(output, [site for site in output if site != 2])
    recovered_site = next(site for site, target in without_two.items() if target == 1)
    return recovered_cycle, recovered_site


def full_return_population(degree):
    return 2 * math.factorial(degree - 1) // (degree + 1)


def check_degree(degree):
    sites = list(range(degree))
    reference = successor(sites)
    old_sites = [0] + list(range(3, degree))
    old_reference = successor(old_sites)
    images = {}
    auxiliary_count = 0

    for data_cycle in full_cycles(old_sites):
        if not has_two_full_returns(data_cycle, old_reference, old_sites):
            continue
        auxiliary_count += 1
        source_key = tuple(data_cycle[site] for site in old_sites)
        for selected_site in old_sites:
            output = extend_at_site(data_cycle, selected_site)
            assert output[0] == 2
            assert has_two_full_returns(output, reference, sites)
            recovered_cycle, recovered_site = decode_pinned(output, old_sites)
            assert recovered_cycle == data_cycle
            assert recovered_site == selected_site
            output_key = tuple(output[site] for site in sites)
            assert output_key not in images, "Two source records collided"
            images[output_key] = (source_key, selected_site)

    global_count = 0
    pinned_count = 0
    for output in full_cycles(sites):
        if not has_two_full_returns(output, reference, sites):
            continue
        global_count += 1
        if output[0] != 2:
            continue
        pinned_count += 1
        output_key = tuple(output[site] for site in sites)
        assert output_key in images, "A pinned output has no constructed preimage"
        recovered_cycle, recovered_site = decode_pinned(output, old_sites)
        assert has_two_full_returns(recovered_cycle, old_reference, old_sites)
        assert extend_at_site(recovered_cycle, recovered_site) == output

    assert auxiliary_count == full_return_population(degree - 2)
    assert global_count == full_return_population(degree)
    assert pinned_count == len(images) == (degree - 2) * auxiliary_count
    exact_fraction = Fraction(pinned_count, global_count)
    assert exact_fraction == Fraction(degree + 1, (degree - 1) ** 2)
    return {
        "degree": degree,
        "auxiliary_degree": degree - 2,
        "auxiliary_population": auxiliary_count,
        "global_population": global_count,
        "constructed_outputs": len(images),
        "independently_enumerated_pinned_outputs": pinned_count,
        "pinned_fraction": str(exact_fraction),
        "inverse_and_surjectivity_passed": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-degree", type=int, default=9)
    parser.add_argument(
        "--output-dir", type=Path, default=Path(__file__).resolve().parent
    )
    arguments = parser.parse_args()
    if arguments.max_degree < 3 or arguments.max_degree % 2 == 0:
        parser.error("--max-degree must be odd and at least 3")

    checks = []
    for degree in range(3, arguments.max_degree + 1, 2):
        check = check_degree(degree)
        checks.append(check)
        print(
            f"L={degree}: {check['constructed_outputs']} pinned outputs; "
            f"inverse, surjectivity and fraction {check['pinned_fraction']} pass"
        )

    arguments.output_dir.mkdir(parents=True, exist_ok=True)
    summary_path = (
        arguments.output_dir / "pinned-edge-two-site-extension-verification.json"
    )
    summary = {
        "scope": "Named permutations; no geometric host bound is tested",
        "pinned_condition": "b(0)=2, with no additional condition inside U_L",
        "maximum_degree": arguments.max_degree,
        "all_checks_passed": True,
        "checks": checks,
    }
    summary_path.write_text(json.dumps(summary, indent=2) + "\n")
    print(f"Saved {summary_path}")


if __name__ == "__main__":
    main()
