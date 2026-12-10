#!/usr/bin/env python3
"""Verify fixed-power boundary repairs and their restricted-page fibres.

Dependencies: Python standard library only. Wall regions are read from the
actual bottom e_i=(t_i,b_ci) and top e_i=(t_i,b_ai) bank endpoints. Free-group
checks use literal reduction in both substitution directions. This verifies
the combinatorial and group inputs to the boundary-product proof, not a
triangulation census or a three-manifold recognition claim.
"""

from __future__ import annotations

import argparse
from collections import Counter, deque
from itertools import chain, permutations, product
import json
from math import factorial
from pathlib import Path
from random import Random

Permutation = tuple[int, ...]
Word = tuple[int, ...]
WallWord = list[tuple[str, int]]


def compose(left: Permutation, right: Permutation) -> Permutation:
    return tuple(left[image] for image in right)


def inverse_permutation(permutation: Permutation) -> Permutation:
    result = [0] * len(permutation)
    for source, target in enumerate(permutation):
        result[target] = source
    return tuple(result)


def power(permutation: Permutation, exponent: int) -> Permutation:
    result = tuple(range(len(permutation)))
    for _ in range(exponent):
        result = compose(permutation, result)
    return result


def orbit(permutation: Permutation, start: int) -> tuple[int, ...]:
    result = [start]
    current = permutation[start]
    while current != start:
        assert current not in result
        result.append(current)
        current = permutation[current]
    return tuple(result)


def reduce_word(letters) -> Word:
    result = []
    for letter in letters:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def inverse_word(word: Word) -> Word:
    return tuple(-letter for letter in reversed(word))


def multiply(*words: Word) -> Word:
    return reduce_word(chain.from_iterable(words))


def substitute(word: Word, images: dict[int, Word]) -> Word:
    return multiply(
        *(images[letter] if letter > 0 else inverse_word(images[-letter])
          for letter in word)
    )


def fixed_power(number_of_cycles: int, cycle_length: int) -> Permutation:
    size = number_of_cycles * cycle_length
    return tuple(
        (tag // cycle_length) * cycle_length + (tag + 1) % cycle_length
        for tag in range(size)
    )


def full_roots(number_of_cycles: int, cycle_length: int):
    """List every full Y with Y^d=P using its first transversal from tag 0."""
    d, length = number_of_cycles, cycle_length
    permutation = fixed_power(d, length)
    for cycle_order in permutations(range(1, d)):
        for phases in product(range(length), repeat=d - 1):
            samples = (0,) + tuple(
                component * length + phase
                for component, phase in zip(cycle_order, phases)
            )
            sample_chain = samples + (permutation[0],)
            root = [-1] * (d * length)
            for source, target in zip(sample_chain, sample_chain[1:]):
                for _ in range(length):
                    assert root[source] == -1
                    root[source] = target
                    source, target = permutation[source], permutation[target]
            root = tuple(root)
            assert power(root, d) == permutation
            assert len(orbit(root, 0)) == d * length
            assert orbit(root, 0)[:d] == samples
            yield root, samples


def independent_full_cycle_check(permutation: Permutation, d: int, roots) -> None:
    """For small k, filter all rooted cyclic orders independently."""
    size = len(permutation)
    observed = set()
    for tail in permutations(range(1, size)):
        cyclic_order = (0,) + tail
        candidate = [0] * size
        for source, target in zip(cyclic_order, cyclic_order[1:] + cyclic_order[:1]):
            candidate[source] = target
        candidate = tuple(candidate)
        if power(candidate, d) == permutation:
            observed.add(candidate)
    assert observed == {root for root, _ in roots}


def extend(permutation: Permutation, sites: dict[int, int]) -> Permutation:
    result = list(range(2 * len(permutation) + 1))
    for source, target in enumerate(permutation):
        result[sites[source]] = sites[target]
    return tuple(result)


def trace_wall(clock: Permutation, top_first: Permutation, start: int) -> WallWord:
    """Follow banks, rather than assuming the resulting Y or Y^-1 order.

    From bottom e_i go along its b_ci bank. The unique top slot with that
    same b bank has index a^-1(ci); its other bank is t_(a^-1(ci)), which
    leads to the bottom slot with that index.
    """
    top_inverse = inverse_permutation(top_first)
    word: WallWord = []
    current = start
    while not word or current != start:
        assert ("bottom", current) not in word
        b_bank = clock[current]
        top_slot = top_inverse[b_bank]
        assert top_first[top_slot] == b_bank
        word.extend([
            ("bottom", current), ("b", b_bank),
            ("top", top_slot), ("t", top_slot),
        ])
        current = top_slot
    return word


def region_labels(word: WallWord, separating_rail: str, bottom_tags):
    """Read the bottom/top slot in each gap between the specified rails.

    The disk-tree lemma identifies these gaps with the chord regions.
    This routine checks that each actual gap has exactly one slot of each
    time end, and names its region by its bottom slot's tag.
    """
    rail_positions = [i for i, (role, _) in enumerate(word) if role == separating_rail]
    bottom_regions, top_regions = {}, {}
    for position in rail_positions:
        index = (position + 1) % len(word)
        slots = {}
        while word[index][0] != separating_rail:
            role, value = word[index]
            if role in {"bottom", "top"}:
                assert role not in slots
                slots[role] = value
            index = (index + 1) % len(word)
        assert set(slots) == {"bottom", "top"}
        label = bottom_tags[slots["bottom"]]
        bottom_regions[slots["bottom"]] = label
        top_regions[slots["top"]] = label
    assert len(bottom_regions) == len(top_regions) == len(rail_positions)
    return bottom_regions, top_regions


def restricted_order(rotation: Permutation, sites: set[int], root: int) -> tuple[int, ...]:
    return tuple(site for site in orbit(rotation, root)[1:] if site in sites)


def read_geometry(root: Permutation, permutation: Permutation, d: int, placement):
    """Build the full row monodromies and read both wall-region pairs."""
    size = len(root)
    sheet_count = 2 * size + 1
    spare = 2 * size
    clock = tuple((i + 1) % sheet_count for i in range(sheet_count))
    clock_inverse = inverse_permutation(clock)
    sites = {tag: 2 * position + 1 for position, tag in enumerate(placement)}
    even_sites = {tag: clock_inverse[site] for tag, site in sites.items()}
    full_root, full_power = extend(root, sites), extend(permutation, sites)
    shifted_root = compose(clock_inverse, compose(full_root, clock))
    first = compose(inverse_permutation(full_root), compose(clock, full_root))
    second = compose(shifted_root, compose(clock, inverse_permutation(shifted_root)))
    wall_rotation = compose(clock_inverse, compose(full_power, clock))
    rotated_bottom = compose(inverse_permutation(wall_rotation), compose(clock, wall_rotation))
    rotated_top = compose(inverse_permutation(wall_rotation), compose(second, wall_rotation))
    assert compose(clock, rotated_bottom) == compose(first, rotated_top)

    x_wall = trace_wall(clock, first, sites[0])
    e_wall = trace_wall(clock, first, even_sites[0])
    assert len(x_wall) == len(e_wall) == 4 * size
    x_tags = {site: tag for tag, site in sites.items()}
    e_tags = {site: tag for tag, site in even_sites.items()}
    x_a = region_labels(x_wall, "t", x_tags)
    x_b = region_labels(x_wall, "b", x_tags)
    e_a = region_labels(e_wall, "b", e_tags)
    e_b = region_labels(e_wall, "t", e_tags)

    # The B half is rotated by d complete boundary blocks on D_E.
    shifted_slots = {}
    offset = 4 * d % len(e_wall)
    for index, (role, value) in enumerate(e_wall):
        next_role, next_value = e_wall[(index + offset) % len(e_wall)]
        assert role == next_role
        expected = full_power[value] if role == "b" else wall_rotation[value]
        assert next_value == expected
        if role in {"bottom", "top"}:
            shifted_slots[role, value] = next_value

    bottom_pairs, top_pairs = {}, {}
    for tag in range(size):
        x_slot, e_slot = sites[tag], even_sites[tag]
        bottom_pairs["f", tag] = (x_a[0][x_slot], x_b[0][x_slot], "s")
        top_pairs["f", tag] = (x_a[1][x_slot], x_b[1][x_slot], "s")
        bottom_pairs["g", tag] = (
            e_a[0][e_slot], e_b[0][shifted_slots["bottom", e_slot]], "t"
        )
        top_pairs["g", tag] = (
            e_a[1][e_slot], e_b[1][shifted_slots["top", e_slot]], "t"
        )
        assert bottom_pairs["f", tag] == (tag, tag, "s")
        assert top_pairs["f", tag] == (root[tag], tag, "s")
        assert bottom_pairs["g", tag] == (tag, permutation[tag], "t")
        assert top_pairs["g", tag] == (
            tag, permutation[inverse_permutation(root)[tag]], "t"
        )

    samples = orbit(root, 0)[:d]
    retained = {sites[tag] for tag in samples} | {spare}
    top_a_order = restricted_order(first, retained, spare)
    top_b_order = restricted_order(rotated_top, retained, spare)
    assert top_b_order == restricted_order(clock, retained, spare)
    positions = {site: index for index, site in enumerate(top_b_order)}
    top_chart = tuple(positions[site] for site in top_a_order)
    return bottom_pairs, top_pairs, top_chart, (clock, rotated_bottom, sites, even_sites, spare)


def recover_root_from_chart(permutation, samples, chart, placement) -> Permutation:
    """Use a transversal and the anonymous rooted top chart, without Y."""
    selected = set(samples)
    targets = (selected - {0}) | {permutation[0]}
    b_order = [tag for tag in placement if tag in selected]
    target_order = [tag for tag in placement if tag in targets]
    a_order = [b_order[index] for index in chart]
    recovered = [-1] * len(permutation)
    for source, target in zip(a_order, target_order):
        start = source
        while True:
            assert recovered[source] == -1
            recovered[source] = target
            source, target = permutation[source], permutation[target]
            if source == start:
                break
    assert -1 not in recovered
    return tuple(recovered)


def check_free_repair(root, permutation, samples, omitted, bottom_pairs, top_pairs) -> int:
    size = len(root)
    assert 0 not in omitted
    old_a = [()] + [(tag,) for tag in range(1, size)]
    old_b = [()] + [(size - 1 + tag,) for tag in range(1, size)]
    old_stable = {"s": (2 * size - 1,), "t": (2 * size,)}

    def pair_word(pair):
        a_tag, b_tag, stable = pair
        return multiply(old_a[a_tag], old_stable[stable], inverse_word(old_b[b_tag]))

    basis = [(("f", tag), pair_word(bottom_pairs["f", tag])) for tag in range(size)]
    basis.extend(
        (("g", tag), pair_word(bottom_pairs["g", tag]))
        for tag in range(size) if tag not in omitted
    )
    basis.extend((("top", tag), pair_word(top_pairs["f", tag])) for tag in samples)
    assert len(basis) == 2 * size
    new_letters = {name: (index + 1,) for index, (name, _) in enumerate(basis)}
    new_to_old = {index + 1: word for index, (_, word) in enumerate(basis)}
    new_s = new_letters["f", 0]

    # Read the d top differences consecutively, ending at P(0).
    expressions = {("A", 0): (), ("B", 0): ()}
    for tag in samples:
        next_tag = root[tag]
        difference = multiply(new_letters["top", tag], inverse_word(new_letters["f", tag]))
        expressions["A", next_tag] = multiply(difference, expressions["A", tag])
    endpoint = permutation[0]
    assert endpoint == root[samples[-1]]
    endpoint_b = multiply(
        inverse_word(new_letters["f", endpoint]), expressions["A", endpoint], new_s
    )
    new_t = multiply(new_letters["g", 0], endpoint_b)

    adjacency = {(side, tag): [] for side in ("A", "B") for tag in range(size)}
    for tag in range(size):
        relations = [(tag, new_letters["f", tag], new_s)]
        if tag not in omitted:
            relations.append((permutation[tag], new_letters["g", tag], new_t))
        for b_tag, relation, stable in relations:
            adjacency["A", tag].append((("B", b_tag), relation, stable, True))
            adjacency["B", b_tag].append((("A", tag), relation, stable, False))

    queue = deque(expressions)
    while queue:
        node = queue.popleft()
        for target, relation, stable, forward in adjacency[node]:
            value = expressions[node]
            candidate = (
                multiply(inverse_word(relation), value, stable) if forward
                else multiply(relation, value, inverse_word(stable))
            )
            if target in expressions:
                assert expressions[target] == candidate
            else:
                expressions[target] = candidate
                queue.append(target)
    assert len(expressions) == 2 * size

    old_to_new = {old_stable["s"][0]: new_s, old_stable["t"][0]: new_t}
    for tag in range(1, size):
        old_to_new[old_a[tag][0]] = expressions["A", tag]
        old_to_new[old_b[tag][0]] = expressions["B", tag]
    for letter in range(1, 2 * size + 1):
        assert substitute(old_to_new[letter], new_to_old) == (letter,)
        assert substitute(new_to_old[letter], old_to_new) == (letter,)
    return max(map(len, old_to_new.values()))


def omission_choices(d: int, length: int, exhaustive: bool):
    if not exhaustive:
        return [tuple((component + 1) * length - 1 for component in range(d))]
    options = [range(1, length)] + [
        range(component * length, (component + 1) * length)
        for component in range(1, d)
    ]
    return list(product(*options))


def check_case(d: int, length: int, max_small_k: int, shuffle_count: int) -> dict:
    size = d * length
    permutation = fixed_power(d, length)
    roots = list(full_roots(d, length))
    expected_roots = factorial(d - 1) * length ** (d - 1)
    assert len(roots) == expected_roots
    if size <= max_small_k:
        independent_full_cycle_check(permutation, d, roots)
    omissions = omission_choices(d, length, size <= max_small_k)
    placements = [list(range(size))]
    for seed in range(shuffle_count):
        placement = list(range(size))
        Random(seed + 710 * size).shuffle(placement)
        if placement not in placements:
            placements.append(placement)

    geometry_checks = repairs = longest = 0
    placement_results = []
    fixed_bottom_orders = {}
    for placement_index, placement in enumerate(placements):
        histogram = Counter()
        chart_transversals = set()
        for root, samples in roots:
            bottom, top, chart, geometry = read_geometry(root, permutation, d, placement)
            geometry_checks += 1
            assert recover_root_from_chart(permutation, samples, chart, placement) == root
            chart_and_set = (chart, frozenset(samples))
            assert chart_and_set not in chart_transversals
            chart_transversals.add(chart_and_set)
            histogram[chart] += 1
            if placement_index == 0:
                clock, second, sites, even_sites, spare = geometry
                for omitted in omissions:
                    retained_bottom = set(sites.values()) | {spare} | {
                        even_sites[tag] for tag in range(size) if tag not in omitted
                    }
                    orders = (
                        restricted_order(clock, retained_bottom, spare),
                        restricted_order(second, retained_bottom, spare),
                    )
                    if omitted in fixed_bottom_orders:
                        assert fixed_bottom_orders[omitted] == orders
                    else:
                        fixed_bottom_orders[omitted] = orders
                    longest = max(
                        longest,
                        check_free_repair(root, permutation, samples, omitted, bottom, top),
                    )
                    repairs += 1
        assert max(histogram.values()) <= length ** (d - 1)
        if placement_index == 0:
            assert len(histogram) == factorial(d - 1)
            assert set(histogram.values()) == {length ** (d - 1)}
        placement_results.append({
            "kind": "contiguous" if placement_index == 0 else "shuffled",
            "distinct_rooted_top_charts": len(histogram),
            "maximum_fibre": max(histogram.values()),
        })
    print(
        f"d={d}, l={length}, k={size}: {len(roots)} roots; {geometry_checks} wall checks; "
        f"{repairs} two-way repairs; sharp fibre {length ** (d - 1)}",
        flush=True,
    )
    return {
        "d": d, "cycle_length": length, "k": size,
        "full_roots": len(roots), "expected_full_roots": expected_roots,
        "independent_full_cycle_filter": size <= max_small_k,
        "deletions_per_root": len(omissions),
        "all_admissible_deletions_checked": size <= max_small_k,
        "wall_bank_and_region_checks": geometry_checks,
        "two_way_free_substitution_checks": repairs,
        "maximum_inverse_word_length": longest,
        "fibre_bound": length ** (d - 1),
        "placements": placement_results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-small-k", type=int, default=8)
    parser.add_argument("--shuffle-count", type=int, default=2)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    if not 2 <= arguments.max_small_k <= 9:
        parser.error("--max-small-k must be between 2 and 9")
    if arguments.shuffle_count < 0:
        parser.error("--shuffle-count must be nonnegative")
    cases = {
        (size // length, length)
        for size in range(2, arguments.max_small_k + 1)
        for length in range(2, size + 1) if size % length == 0
    } | {(3, 3), (4, 3), (4, 4)}
    results = [
        check_case(d, length, arguments.max_small_k, arguments.shuffle_count)
        for d, length in sorted(cases, key=lambda item: (item[0] * item[1], item))
    ]
    report = {
        "scope": "Actual wall banks, exact free groups, and induced ribbon orders; no manifold census",
        "status": "pass",
        "cases": len(results),
        "roots": sum(item["full_roots"] for item in results),
        "wall_bank_and_region_checks": sum(item["wall_bank_and_region_checks"] for item in results),
        "two_way_free_substitution_checks": sum(item["two_way_free_substitution_checks"] for item in results),
        "details": results,
    }
    if arguments.output is not None:
        arguments.output.parent.mkdir(parents=True, exist_ok=True)
        arguments.output.write_text(json.dumps(report, indent=2) + "\n")
    print(
        f"PASS: {report['roots']} roots, {report['wall_bank_and_region_checks']} wall checks, "
        f"{report['two_way_free_substitution_checks']} two-way repairs.",
    )


if __name__ == "__main__":
    main()
