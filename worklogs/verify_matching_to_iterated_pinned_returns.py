#!/usr/bin/env python3
"""Check the direct matching/pinned-return bijection and Catalan fibres.

Dependencies: Python standard library only. Positive i means a_i, negative
i means d_i, and zero is the root. Geometry is outside this verifier's scope.
"""

import argparse
import itertools
import json
import math
from collections import Counter
from pathlib import Path


def perfect_matchings(slot_count):
    partners = [-1] * slot_count

    def extend(remaining):
        if not remaining:
            yield tuple(partners)
            return
        first = remaining[0]
        for offset in range(1, len(remaining)):
            second = remaining[offset]
            partners[first] = second
            partners[second] = first
            unused = remaining[1:offset] + remaining[offset + 1 :]
            yield from extend(unused)

    yield from extend(tuple(range(slot_count)))


def encode_matching(partners):
    pair_count = len(partners) // 2
    labels = [None] * len(partners)
    next_index = pair_count
    for slot, partner in enumerate(partners):
        if labels[slot] is not None:
            continue
        assert slot < partner
        labels[slot] = -next_index
        labels[partner] = next_index
        next_index -= 1
    assert next_index == 0
    return (0,) + tuple(labels)


def decode_word(word):
    locations = {label: slot for slot, label in enumerate(word[1:])}
    partners = [-1] * (len(word) - 1)
    for index in range(1, (len(word) + 1) // 2):
        first, second = locations[-index], locations[index]
        assert first < second
        partners[first] = second
        partners[second] = first
    return tuple(partners)


def cycle_permutation(word):
    return {
        label: word[(position + 1) % len(word)] for position, label in enumerate(word)
    }


def is_full(permutation):
    visited = {0}
    current = permutation[0]
    while current not in visited:
        visited.add(current)
        current = permutation[current]
    return current == 0 and visited == set(permutation)


def check_full_returns(word, pair_count):
    reference_word = (0,) + tuple(
        label for index in range(pair_count, 0, -1) for label in (index, -index)
    )
    reference = cycle_permutation(reference_word)
    inverse_reference = {target: source for source, target in reference.items()}
    data = cycle_permutation(word)
    relative = {label: inverse_reference[data[label]] for label in word}
    assert is_full(data)
    assert is_full(relative)
    assert data[0] == -pair_count


def pinned_extensions(old_words, new_index):
    """Generate independently by insertion in a rooted cycle word."""
    outputs = set()
    for old_word in old_words:
        with_first_endpoint = (0, -new_index) + old_word[1:]
        for selected_old_site in old_word:
            if selected_old_site == 0:
                insertion_position = 2
            else:
                insertion_position = with_first_endpoint.index(selected_old_site) + 1
            output = (
                with_first_endpoint[:insertion_position]
                + (new_index,)
                + with_first_endpoint[insertion_position:]
            )
            assert output not in outputs, "Pinned extension collided"
            outputs.add(output)
    return outputs


def interleaving_count(positive_word):
    """Count valid two-chain shuffles without enumerating matchings."""
    pair_count = len(positive_word)
    counts = [[0] * (pair_count + 1) for _ in range(pair_count + 1)]
    counts[0][0] = 1
    for opened in range(pair_count + 1):
        for closed in range(pair_count + 1):
            count = counts[opened][closed]
            if opened < pair_count:
                counts[opened + 1][closed] += count
            if closed < pair_count:
                next_label = positive_word[closed]
                required_openings = pair_count - next_label + 1
                if opened >= required_openings:
                    counts[opened][closed + 1] += count
    return counts[pair_count][pair_count]


def check_size(pair_count, old_pinned_words):
    encoded_words = set()
    projected_fibres = Counter()
    for partners in perfect_matchings(2 * pair_count):
        word = encode_matching(partners)
        assert decode_word(word) == partners
        check_full_returns(word, pair_count)
        assert word not in encoded_words, "Direct encoding collided"
        encoded_words.add(word)
        projected_fibres[tuple(label for label in word if label > 0)] += 1

    independent_pinned_words = pinned_extensions(old_pinned_words, pair_count)
    assert encoded_words == independent_pinned_words
    expected_matchings = math.prod(range(1, 2 * pair_count, 2))
    assert len(encoded_words) == expected_matchings
    assert len(projected_fibres) == math.factorial(pair_count)

    for positive_word in itertools.permutations(range(1, pair_count + 1)):
        assert projected_fibres[positive_word] == interleaving_count(positive_word)
    catalan = math.comb(2 * pair_count, pair_count) // (pair_count + 1)
    assert min(projected_fibres.values()) == 1
    assert max(projected_fibres.values()) == catalan
    assert projected_fibres[tuple(range(1, pair_count + 1))] == 1
    assert projected_fibres[tuple(range(pair_count, 0, -1))] == catalan
    return encoded_words, {
        "matching_pairs": pair_count,
        "slots": 2 * pair_count,
        "schreier_degree": 2 * pair_count + 1,
        "matchings": expected_matchings,
        "distinct_full_return_records": len(encoded_words),
        "independently_generated_pinned_records": len(independent_pinned_words),
        "projected_positive_words": len(projected_fibres),
        "minimum_projection_fibre": 1,
        "maximum_projection_fibre": catalan,
        "catalan_number": catalan,
        "all_fibres_equal_independent_shuffle_counts": True,
        "inverse_and_two_full_returns_passed": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-pairs", type=int, default=7)
    parser.add_argument(
        "--output-dir", type=Path, default=Path(__file__).resolve().parent
    )
    arguments = parser.parse_args()
    if arguments.max_pairs < 1:
        parser.error("--max-pairs must be positive")

    previous_words = {(0,)}
    checks = []
    for pair_count in range(1, arguments.max_pairs + 1):
        previous_words, check = check_size(pair_count, previous_words)
        checks.append(check)
        print(
            f"m={pair_count}: {check['matchings']} matchings/records, "
            f"{check['projected_positive_words']} projected words, "
            f"fibres 1..{check['catalan_number']}; all checks pass"
        )

    summary = {
        "scope": "Named cyclic records and combinatorial fibres; no geometry",
        "maximum_pairs": arguments.max_pairs,
        "total_matchings_checked": sum(check["matchings"] for check in checks),
        "all_checks_passed": True,
        "checks": checks,
    }
    arguments.output_dir.mkdir(parents=True, exist_ok=True)
    summary_path = (
        arguments.output_dir / "matching-to-iterated-pinned-returns-verification.json"
    )
    summary_path.write_text(json.dumps(summary, indent=2) + "\n")
    print(f"Saved {summary_path}")


if __name__ == "__main__":
    main()
