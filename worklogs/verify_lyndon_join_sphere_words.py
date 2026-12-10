#!/usr/bin/env python3
"""Verify the lossless stable-LF cycle join and inverse bijective BWT.

Dependencies: Python standard library only. No files are written.
Maps act on the left: compose(f, g) means f after g. Thus postcomposing
psi by the decreasing-root cycle means join = root_cycle o psi.

The checks use actual stable sorting, actual permutation cycles, Duval
factorization, and an independent periodic-rotation sort. They also check
the distinct-letter Foata specialization and the alphabet-prefix kernel.
A separate modest test constructs actual matched region trees T,U and
recovers the named word exactly after forgetting both vertex numberings,
edge names, tree order and path direction. This bare inverse requires a
nonempty data word, but permits unused declared alphabet letters.

The adjacent sphere-tree verifier supplies tree validation and its direct
Avvakumov realizability test. No ambient filled tetrahedra, tangle cost or
recognition algorithm for such triangulations is checked here.
"""

from __future__ import annotations

import argparse
from collections import Counter
from functools import cmp_to_key
from itertools import permutations, product
from random import Random
from time import perf_counter

from verify_two_sphere_chamber_ranks import Tree, direct_avvakumov_test, make_tree


Word = tuple[int, ...]


def compose(first: Word, second: Word) -> Word:
    return tuple(first[second[index]] for index in range(len(first)))


def inverse(permutation: Word) -> Word:
    result = [0] * len(permutation)
    for source, target in enumerate(permutation):
        result[target] = source
    return tuple(result)


def stable_lf(last: Word) -> Word:
    order = sorted(range(len(last)), key=last.__getitem__)
    return inverse(tuple(order))


def minimum_rooted_cycles(permutation: Word) -> tuple[Word, ...]:
    unseen = set(range(len(permutation)))
    cycles = []
    while unseen:
        current = min(unseen)
        cycle = []
        while current in unseen:
            cycle.append(current)
            unseen.remove(current)
            current = permutation[current]
        assert current == cycle[0]
        cycles.append(tuple(cycle))
    return tuple(cycles)


def rotations(word: Word) -> tuple[Word, ...]:
    return tuple(word[start:] + word[:start] for start in range(len(word)))


def is_primitive(word: Word) -> bool:
    return bool(word) and all(
        word != word[:period] * (len(word) // period)
        for period in range(1, len(word))
        if len(word) % period == 0
    )


def is_lyndon(word: Word) -> bool:
    return bool(word) and all(word < rotated for rotated in rotations(word)[1:])


def periodic_compare(first: Word, second: Word) -> int:
    """Compare first^infinity and second^infinity by first+second vs second+first."""
    assert first and second
    left, right = first + second, second + first
    return (left > right) - (left < right)


def lyndon_factors(word: Word) -> tuple[Word, ...]:
    """Duval's nonincreasing Lyndon factorization, with repetitions retained."""
    result = []
    start = 0
    while start < len(word):
        scan, compare = start + 1, start
        while scan < len(word) and word[compare] <= word[scan]:
            compare = start if word[compare] < word[scan] else compare + 1
            scan += 1
        width = scan - compare
        while start <= compare:
            result.append(word[start : start + width])
            start += width
    assert all(is_lyndon(factor) for factor in result)
    assert all(left >= right for left, right in zip(result, result[1:]))
    assert tuple(letter for factor in result for letter in factor) == word
    return tuple(result)


def inverse_join(word: Word) -> Word:
    """Bijective BWT: sort all factor conjugates by periodic lexicographic order."""
    rows = [row for factor in lyndon_factors(word) for row in rotations(factor)]
    rows.sort(key=cmp_to_key(periodic_compare))
    # Equal periodic rows are equal primitive conjugates, so their last
    # letters agree; sorting ties in any order gives the same last column.
    for left, right in zip(rows, rows[1:]):
        if periodic_compare(left, right) == 0:
            assert left == right
    return tuple(row[-1] for row in rows)


def join_last_column(last: Word) -> tuple[Word, tuple[Word, ...]]:
    if not last:
        return (), ()
    first = tuple(sorted(last))
    lf = stable_lf(last)
    psi = inverse(lf)
    cycles = minimum_rooted_cycles(psi)
    cycle_words = tuple(tuple(first[site] for site in cycle) for cycle in cycles)

    assert all(is_primitive(word) and is_lyndon(word) for word in cycle_words)
    assert all(left <= right for left, right in zip(cycle_words, cycle_words[1:]))
    assert all(
        periodic_compare(left, right) <= 0
        for left, right in zip(cycle_words, cycle_words[1:])
    )

    # Stronger independent row check: the original site order itself is
    # the periodic-rotation order, including ties from repeated cycles.
    site_rows = [()] * len(last)
    for cycle in cycles:
        for start, site in enumerate(cycle):
            cyclic_sites = cycle[start:] + cycle[:start]
            site_rows[site] = tuple(first[index] for index in cyclic_sites)
    assert all(
        periodic_compare(left, right) <= 0
        for left, right in zip(site_rows, site_rows[1:])
    )
    assert tuple(row[-1] for row in site_rows) == last

    roots = tuple(cycle[0] for cycle in reversed(cycles))
    root_cycle = list(range(len(last)))
    for index, root in enumerate(roots):
        root_cycle[root] = roots[(index + 1) % len(roots)]
    joined = compose(tuple(root_cycle), psi)
    assert len(minimum_rooted_cycles(joined)) == 1
    current = roots[0]
    result = []
    for _ in last:
        result.append(first[current])
        current = joined[current]
    assert current == roots[0]
    word = tuple(result)
    expected_factors = tuple(reversed(cycle_words))
    assert word == tuple(letter for factor in expected_factors for letter in factor)
    assert lyndon_factors(word) == expected_factors
    assert inverse_join(word) == last
    assert Counter(word) == Counter(last)
    return word, cycles


def first_occurrence_names(word: Word) -> Word:
    names = {}
    result = []
    for letter in word:
        if letter not in names:
            names[letter] = len(names)
        result.append(names[letter])
    return tuple(result)


def anonymous_linear_code(word: Word) -> Word:
    return min(first_occurrence_names(word), first_occurrence_names(word[::-1]))


def doubled_prefix_record(word: Word, alphabet_size: int) -> Word:
    # The diamond is disjoint from every declared symbol, even an unused one.
    linear = (-1,) + tuple(range(alphabet_size)) + word
    return tuple(letter for letter in linear for _ in range(2))


def decode_prefix_record(record: Word) -> set[Word]:
    """Try both path directions; names are declared by the alphabet prefix."""
    candidates = set()
    for direction in (record, record[::-1]):
        if len(direction) % 2 or direction[::2] != direction[1::2]:
            continue
        word = direction[::2]
        alphabet_size = len(set(word)) - 1
        if len(word) < alphabet_size + 1 or word.count(word[0]) != 1:
            continue
        prefix = word[1 : alphabet_size + 1]
        if len(set(prefix)) != alphabet_size or word[0] in prefix:
            continue
        names = {letter: index for index, letter in enumerate(prefix)}
        tail = word[alphabet_size + 1 :]
        if not all(letter in names for letter in tail):
            continue
        candidates.add(inverse_join(tuple(names[letter] for letter in tail)))
    return candidates


def doubled_region_trees(word: Word, alphabet_size: int) -> tuple[Tree, Tree]:
    """Actual doubled-circle trees; retain first component-joining transitions."""
    assert word and all(0 <= letter < alphabet_size for letter in word)
    linear = (-1,) + tuple(range(alphabet_size)) + word
    symbols = {letter: index for index, letter in enumerate(dict.fromkeys(linear))}
    parent = list(range(len(symbols)))

    def root(vertex: int) -> int:
        while parent[vertex] != vertex:
            vertex = parent[vertex]
        return vertex

    # Initially each circle has its own outer cap. A selected transition
    # merges the second cap of one doublet with the first of the next.
    caps = list(range(2 * len(linear)))
    joins = 0
    for index, (left, right) in enumerate(zip(linear, linear[1:])):
        first, second = root(symbols[left]), root(symbols[right])
        if first != second:
            parent[first] = second
            caps[2 * index + 2] = caps[2 * index + 1]
            joins += 1
    assert joins == len(symbols) - 1
    cap_names = {cap: len(symbols) + i for i, cap in enumerate(dict.fromkeys(caps))}
    edges = tuple(
        (symbols[linear[index // 2]], cap_names[cap])
        for index, cap in enumerate(caps)
    )
    patches = make_tree(edges)
    path = make_tree(tuple((index, index + 1) for index in range(len(edges))))
    assert len(patches.neighbours) == len(symbols) + len(cap_names)
    assert max(map(len, patches.neighbours)) >= 4
    assert direct_avvakumov_test(patches, path)
    assert direct_avvakumov_test(path, patches)
    return patches, path


def decode_bare_trees(first: Tree, second: Tree) -> tuple[Word, Word]:
    """Use only two unordered trees and their common physical edge matching."""
    is_path = [max(map(len, tree.neighbours)) <= 2 for tree in (first, second)]
    assert sum(is_path) == 1
    path, patches = (first, second) if is_path[0] else (second, first)
    high = [v for v, neighbours in enumerate(patches.neighbours) if len(neighbours) >= 4]
    assert high
    symbol_colour = patches.colours[high[0]]
    assert all(patches.colours[vertex] == symbol_colour for vertex in high)
    symbols = {v for v, colour in enumerate(patches.colours) if colour == symbol_colour}
    endpoints = [v for v, neighbours in enumerate(path.neighbours) if len(neighbours) == 1]
    assert len(endpoints) == 2
    readings = []
    for start in endpoints:
        previous, vertex, record = -1, start, []
        while True:
            onward = [(other, edge) for other, edge in path.neighbours[vertex] if other != previous]
            if not onward:
                break
            assert len(onward) == 1
            other, edge = onward[0]
            corners = [v for v in patches.edges[edge] if v in symbols]
            assert len(corners) == 1
            record.append(corners[0])
            previous, vertex = vertex, other
        assert len(record) == len(path.edges)
        assert record[::2] == record[1::2]
        linear = tuple(record[::2])
        # Unused letters may also be singleton symbols, but are INTERNAL
        # in the reference. Only the diamond is a singleton at a path end:
        # the other endpoint symbol occurs both in W and in the reference.
        if linear.count(linear[0]) != 1:
            continue
        alphabet_size = len(symbols) - 1
        reference = linear[1 : alphabet_size + 1]
        assert len(set(reference)) == alphabet_size and linear[0] not in reference
        names = {letter: index for index, letter in enumerate(reference)}
        tail = linear[alphabet_size + 1 :]
        assert tail and all(letter in names for letter in tail)
        word = tuple(names[letter] for letter in tail)
        readings.append((word, inverse_join(word)))
    assert len(readings) == 1
    return readings[0]


def check_bare_tree_inverse(max_length: int, max_alphabet: int) -> tuple[int, int]:
    """Independent vertex labels, common edge relabelling, endpoint flips, swap."""
    random = Random(20261210)
    cases = transformed = 0
    for alphabet_size in range(1, max_alphabet + 1):
        for length in range(1, max_length + 1):
            for last in product(range(alphabet_size), repeat=length):
                word, _ = join_last_column(last)
                patches, path = doubled_region_trees(word, alphabet_size)
                assert decode_bare_trees(patches, path) == (word, last)
                cases += 1
                for variant in range(3):
                    edge_order = list(range(len(path.edges)))
                    random.shuffle(edge_order)
                    copies = []
                    for tree in (patches, path):
                        names = list(range(len(tree.neighbours)))
                        if variant == 0:
                            names.reverse()  # Explicitly reverse the path numbering.
                        else:
                            random.shuffle(names)
                        edges = []
                        for edge in edge_order:
                            left, right = (names[v] for v in tree.edges[edge])
                            edges.append((right, left) if random.randrange(2) else (left, right))
                        copies.append(make_tree(tuple(edges)))
                    for first, second in (copies, copies[::-1]):
                        assert decode_bare_trees(first, second) == (word, last)
                        transformed += 1
    return cases, transformed


def check_foata(last: Word) -> None:
    word, cycles = join_last_column(last)
    if not last:
        return
    # With distinct symbols F=(0,...,n-1), LF is last itself and psi=last^-1.
    assert stable_lf(last) == last
    boundaries = [0]
    running_minimum = word[0]
    for index, letter in enumerate(word[1:], 1):
        if letter < running_minimum:
            boundaries.append(index)
            running_minimum = letter
    boundaries.append(len(word))
    record_blocks = tuple(
        word[left:right] for left, right in zip(boundaries, boundaries[1:])
    )
    assert record_blocks == tuple(reversed(cycles))
    recovered_psi = list(range(len(last)))
    for block in record_blocks:
        for index, site in enumerate(block):
            recovered_psi[site] = block[(index + 1) % len(block)]
    assert inverse(tuple(recovered_psi)) == last


def brute_factorizations(word: Word) -> tuple[tuple[Word, ...], ...]:
    if not word:
        return ((),)
    result = []
    for end in range(1, len(word) + 1):
        first = word[:end]
        if is_lyndon(first):
            for tail in brute_factorizations(word[end:]):
                if not tail or first >= tail[0]:
                    result.append((first,) + tail)
    return tuple(result)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-length", type=int, default=8)
    parser.add_argument("--max-alphabet", type=int, default=3)
    parser.add_argument("--max-permutation-size", type=int, default=8)
    parser.add_argument("--tree-max-length", type=int, default=5)
    args = parser.parse_args()
    assert args.max_length >= 0 and args.max_alphabet >= 1
    assert args.max_permutation_size >= 0
    assert args.tree_max_length >= 1
    started = perf_counter()

    column_cases = prefix_cases = 0
    for alphabet_size in range(1, args.max_alphabet + 1):
        for length in range(args.max_length + 1):
            joined_words = set()
            records = {}
            for last in product(range(alphabet_size), repeat=length):
                word, _ = join_last_column(last)
                assert word not in joined_words
                joined_words.add(word)
                record = anonymous_linear_code(doubled_prefix_record(word, alphabet_size))
                assert decode_prefix_record(record) == {last}
                assert record not in records
                records[record] = last
                column_cases += 1
                prefix_cases += 1
            # There are exactly a^n words, so this proves the tested map
            # is onto the entire word population, not just its own image.
            assert len(joined_words) == alphabet_size**length
    print(f"all-last-column join and periodic-sort inverse: {column_cases} cases PASS")
    print(f"anonymous doubled linear alphabet-prefix kernel: {prefix_cases} cases, fibre 1 PASS")

    foata_cases = 0
    for size in range(args.max_permutation_size + 1):
        for last in permutations(range(size)):
            check_foata(last)
            foata_cases += 1
    print(f"permutation/minimum-record Foata specialization: {foata_cases} cases PASS")

    factor_cases = 0
    for length in range(8):
        for word in product(range(2), repeat=length):
            assert brute_factorizations(word) == (lyndon_factors(word),)
            factor_cases += 1
    print(f"independent binary factorization uniqueness: {factor_cases} cases PASS")

    for repeats in (1, 2, 3, 7):
        last = (1,) * repeats + (0,) * repeats
        word, cycles = join_last_column(last)
        assert word == (0, 1) * repeats
        assert len(cycles) == repeats
        assert all(cycle[0] == min(cycle) for cycle in cycles)
    print("repeated identical primitive cycles and minimum roots: PASS")
    tree_cases, transformed_cases = check_bare_tree_inverse(
        args.tree_max_length, min(args.max_alphabet, 3)
    )
    print(
        f"actual matched T,U bare inverse: {tree_cases} realizable tables, "
        f"{transformed_cases} relabelled/swapped readings, fibre 1 PASS"
    )
    print(
        "PASS: algebra and actual tree-pair inverse; no ambient filled-tetrahedron "
        f"recognition or mesh-cost check. {perf_counter() - started:.3f}s"
    )


if __name__ == "__main__":
    main()
