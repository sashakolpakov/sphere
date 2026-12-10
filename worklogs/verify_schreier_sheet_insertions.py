#!/usr/bin/env python3
"""Verify first-return sheet insertions for a connected named pair.

Standard library only; no files are written and no geometry is tested.

Fix a transitive pair on m old sheets and add s named sheets, d=m+s.
Each generator has d!/m! first-return extensions. Write A(m,s)=(d!/m!)^2
and T(m,s) for the number of transitive extension pairs. The complement
of the old-sheet orbit is a uniquely determined k-subset of new sheets:

 A(m,s) = sum_{k=0}^s C(s,k) (k!)^2 T(m,s-k).

Thus P=T/A obeys
 P(m,s)=1-sum_{k=1}^s C(s,k)/C(d,k)^2 * P(m,s-k).
In particular it is independent of the fixed connected old pair.

Uniformly for m>=1, d>=2:
 1-s/d^2-6/d^2 <= P <= 1-s/d^2+C(s,2)/(d^2*(d-1)^2).
The upper bound is Bonferroni for new common fixed points. The lower
bound sums probabilities of invariant new-only subsets; the k>=2 tail
is at most 6/d^2. One generator having no new-only cycle already suffices
for transitivity, giving P>=1-(1-m/d)^2, stronger than (m/d)^2.

For s<=m, put each new sheet alone on distinct old arcs in each generator.
There are ((m)_s)^2 pairs, with probability ((m)_s/(d!/m!))^2. Given the
two old gap sets, their relative matching is uniform: each bijection is
realized by exactly s! pairs of assignments of the named new sheets.

The additional one-mask check fixes a b-subset B of new sigma positions:
Pr(no sigma cycle lies in B)=(d-b)/d. Averaging over the new points in
tau cycles disjoint from old gives 1-s/(d*(m+1)). The sampled-cycle check
marks min(length,L) points on each detached tau cycle, L=1,2. For every
placement of these marks, it exhausts all remaining relative matchings.
If each long detached cycle has a mark on an old-meeting sigma cycle,
transitivity is constant on all completions. The tests include certified
disconnected completions and noncertified placements with mixed outcomes.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial
from time import perf_counter


Permutation = tuple[int, ...]


def first_return(permutation: Permutation, old: int) -> Permutation:
    result = []
    for source in range(old):
        target = permutation[source]
        while target >= old:
            target = permutation[target]
        result.append(target)
    return tuple(result)


def inverse(permutation: Permutation) -> Permutation:
    result = [0] * len(permutation)
    for source, target in enumerate(permutation):
        result[target] = source
    return tuple(result)


def reached(first: Permutation, second: Permutation, seeds=(0,)) -> set[int]:
    seen = set(seeds)
    frontier = list(seeds)
    while frontier:
        source = frontier.pop()
        for permutation in (first, second):
            target = permutation[source]
            if target not in seen:
                seen.add(target)
                frontier.append(target)
    return seen


def no_new_only_cycle(permutation: Permutation, old: int) -> bool:
    return len(reached(permutation, permutation, tuple(range(old)))) == len(permutation)


def cycles(permutation: Permutation) -> tuple[Permutation, ...]:
    unused = set(range(len(permutation)))
    result = []
    while unused:
        start = min(unused)
        current, cycle = start, []
        while current in unused:
            unused.remove(current)
            cycle.append(current)
            current = permutation[current]
        assert current == start
        result.append(tuple(cycle))
    return tuple(result)


def sparse(permutation: Permutation, old: int) -> bool:
    backward = inverse(permutation)
    return all(
        permutation[new] < old and backward[new] < old
        for new in range(old, len(permutation))
    )


def insert_separately(base: Permutation, gaps: Permutation) -> Permutation:
    old = len(base)
    assert len(set(gaps)) == len(gaps) and all(gap < old for gap in gaps)
    result = list(base) + list(range(old, old + len(gaps)))
    for offset, source in enumerate(gaps):
        new = old + offset
        result[source], result[new] = new, base[source]
    return tuple(result)


def transitive_counts(max_degree: int) -> dict[tuple[int, int], int]:
    result = {}
    for old in range(1, max_degree + 1):
        for added in range(max_degree - old + 1):
            degree = old + added
            total = (factorial(degree) // factorial(old)) ** 2
            result[old, added] = total - sum(
                comb(added, detached) * factorial(detached) ** 2
                * result[old, added - detached]
                for detached in range(1, added + 1)
            )
            assert 0 < result[old, added] <= total
    return result


def check_numeric_bounds(counts, max_degree: int) -> tuple[int, Fraction]:
    cases = 0
    largest_scaled_second_order_error = Fraction(0)
    for (old, added), connected in counts.items():
        degree = old + added
        total = (factorial(degree) // factorial(old)) ** 2
        probability = Fraction(connected, total)
        normalized_recurrence = 1 - sum(
            Fraction(comb(added, detached), comb(degree, detached) ** 2)
            * Fraction(
                counts[old, added - detached],
                (factorial(degree - detached) // factorial(old)) ** 2,
            )
            for detached in range(1, added + 1)
        )
        assert probability == normalized_recurrence
        assert probability >= Fraction(old, degree) ** 2
        assert probability >= 1 - Fraction(added, degree) ** 2
        if degree >= 2:
            leading = 1 - Fraction(added, degree**2)
            assert probability >= leading - Fraction(6, degree**2)
            assert probability <= leading + Fraction(
                comb(added, 2), degree**2 * (degree - 1) ** 2
            )
            second_order = (
                leading
                - Fraction(added * (added - 1), degree**2 * (degree - 1) ** 2)
                - Fraction(int(old == 1), degree**2)
            )
            largest_scaled_second_order_error = max(
                largest_scaled_second_order_error,
                abs(probability - second_order) * degree**3,
            )
        cases += 1
    # Independent coefficient-tail check, not using any transitivity count.
    for degree in range(2, max_degree + 1):
        worst_tail = sum(
            Fraction(degree - index, degree * comb(degree, index))
            for index in range(2, degree)
        )
        assert worst_tail <= Fraction(6, degree**2)
    return cases, largest_scaled_second_order_error


def check_sparse_distribution(base_first, base_second, added: int) -> int:
    old = len(base_first)
    assignments = tuple(permutations(range(old), added))
    by_gap_sets = defaultdict(Counter)
    encoded_pairs = set()
    for first_gaps, second_gaps in product(assignments, repeat=2):
        first = insert_separately(base_first, first_gaps)
        second = insert_separately(base_second, second_gaps)
        assert first_return(first, old) == base_first
        assert first_return(second, old) == base_second
        assert sparse(first, old) and sparse(second, old)
        assert len(reached(first, second)) == old + added
        encoded_pairs.add((first, second))
        left, right = tuple(sorted(first_gaps)), tuple(sorted(second_gaps))
        matching = dict(zip(first_gaps, second_gaps))
        by_gap_sets[left, right][tuple(matching[source] for source in left)] += 1
    falling = factorial(old) // factorial(old - added)
    assert len(encoded_pairs) == falling**2
    for (left, right), distribution in by_gap_sets.items():
        assert len(left) == len(right) == added
        assert set(distribution) == set(permutations(right))
        assert set(distribution.values()) == {factorial(added)}
    assert len(by_gap_sets) == comb(old, added) ** 2
    return len(encoded_pairs)


def check_enumeration(max_degree: int, counts) -> tuple[int, int, int]:
    base_cases = extension_pairs = sparse_pairs = 0
    for degree in range(1, max_degree + 1):
        all_permutations = tuple(permutations(range(degree)))
        for old in range(1, degree + 1):
            added = degree - old
            groups = defaultdict(list)
            for permutation in all_permutations:
                groups[first_return(permutation, old)].append(permutation)
            expected_extensions = factorial(degree) // factorial(old)
            assert len(groups) == factorial(old)
            for extensions in groups.values():
                assert len(extensions) == expected_extensions
                assert sum(no_new_only_cycle(p, old) for p in extensions) == (
                    factorial(degree - 1) // factorial(old - 1)
                )
                expected_sparse = factorial(old) // factorial(old - added) if added <= old else 0
                assert sum(sparse(p, old) for p in extensions) == expected_sparse
            for base_first, base_second in product(groups, repeat=2):
                if len(reached(base_first, base_second)) != old:
                    continue
                orbit_complements = Counter()
                actual_sparse = 0
                for first, second in product(groups[base_first], groups[base_second]):
                    old_orbit = reached(first, second, tuple(range(old)))
                    detached = degree - len(old_orbit)
                    orbit_complements[detached] += 1
                    if no_new_only_cycle(first, old) or no_new_only_cycle(second, old):
                        assert detached == 0
                    actual_sparse += sparse(first, old) and sparse(second, old)
                    extension_pairs += 1
                for detached in range(added + 1):
                    assert orbit_complements[detached] == (
                        comb(added, detached) * factorial(detached) ** 2
                        * counts[old, added - detached]
                    )
                if added <= old:
                    constructed = check_sparse_distribution(base_first, base_second, added)
                    assert actual_sparse == constructed
                    assert Fraction(constructed, expected_extensions**2) == Fraction(
                        factorial(old) // factorial(old - added), expected_extensions
                    ) ** 2
                    sparse_pairs += constructed
                else:
                    assert actual_sparse == 0
                base_cases += 1
    return base_cases, extension_pairs, sparse_pairs


def check_one_mask(max_degree: int) -> tuple[int, int]:
    mask_cases = average_cases = 0
    for degree in range(1, max_degree + 1):
        all_permutations = tuple(permutations(range(degree)))
        cycle_tables = {p: tuple(map(frozenset, cycles(p))) for p in all_permutations}
        for old in range(1, degree + 1):
            groups = defaultdict(list)
            for permutation in all_permutations:
                groups[first_return(permutation, old)].append(permutation)
            new = tuple(range(old, degree))
            for extensions in groups.values():
                for size in range(len(new) + 1):
                    for chosen in combinations(new, size):
                        mask = frozenset(chosen)
                        successes = sum(
                            not any(cycle <= mask for cycle in cycle_tables[p])
                            for p in extensions
                        )
                        assert Fraction(successes, len(extensions)) == Fraction(degree - size, degree)
                        mask_cases += 1
                detached_sizes = Counter(
                    sum(len(cycle) for cycle in cycle_tables[p] if min(cycle) >= old)
                    for p in extensions
                )
                mean_detached = Fraction(
                    sum(size * number for size, number in detached_sizes.items()), len(extensions)
                )
                assert mean_detached == Fraction(degree - old, old + 1)
                average_success = sum(
                    Fraction(number * (degree - size), len(extensions) * degree)
                    for size, number in detached_sizes.items()
                )
                assert average_success == 1 - Fraction(degree - old, degree * (old + 1))
                average_cases += 1
    return mask_cases, average_cases


def marked_prediction(first, old, detached, marks, placement) -> bool:
    """Fold known sigma cycles; all unmarked sigma positions are anchored."""
    parent = list(range(len(first)))

    def find(site):
        while parent[site] != site:
            parent[site] = parent[parent[site]]
            site = parent[site]
        return site

    def join(left, right):
        parent[find(left)] = find(right)

    for source, target in enumerate(first):
        join(source, target)
    for site in range(old):
        join(0, site)
    images = dict(zip(marks, placement))
    for site in set(range(old, len(first))) - set(placement):
        join(0, site)
    for cycle in detached:
        known = [images[site] for site in cycle if site in images]
        assert known
        for site in known[1:]:
            join(known[0], site)
    return all(find(site) == find(0) for site in range(len(first)))


def sampled_pair(first, second, old: int, cap: int) -> Counter:
    degree = len(first)
    new = tuple(range(old, degree))
    detached = tuple(cycle for cycle in cycles(second) if min(cycle) >= old)
    marks = tuple(sorted(site for cycle in detached for site in cycle[:cap]))
    old_sigma = reached(first, first, tuple(range(old)))
    sigma_cycles = tuple(map(frozenset, cycles(first)))
    detached_points = {site for cycle in detached for site in cycle}
    outcomes = defaultdict(set)
    multiplicities = Counter()
    for new_images in permutations(new):
        change = tuple(range(old)) + new_images  # private tau positions -> sigma positions
        backward = inverse(change)
        pulled_second = tuple(change[second[backward[site]]] for site in range(degree))
        is_connected = len(reached(first, pulled_second)) == degree
        placement = tuple(change[site] for site in marks)
        outcomes[placement].add(is_connected)
        multiplicities[placement] += 1
        mask = frozenset(change[site] for site in detached_points)
        if not any(cycle <= mask for cycle in sigma_cycles):
            assert is_connected
    stats = Counter(private_pairs=1, completions=factorial(len(new)))
    for placement, actual in outcomes.items():
        assert multiplicities[placement] == factorial(len(new) - len(marks))
        images = dict(zip(marks, placement))
        certified = all(
            len(cycle) <= cap
            or any(images[site] in old_sigma for site in cycle if site in images)
            for cycle in detached
        )
        if certified:
            predicted = marked_prediction(first, old, detached, marks, placement)
            assert actual == {predicted}
            stats["certified_placements"] += 1
            if multiplicities[placement] > 1:
                stats["certified_multi_connected" if predicted else "certified_multi_disconnected"] += 1
        elif len(actual) > 1:
            stats["uncertified_mixed"] += 1
    return stats


def check_sampled_cycles(max_degree: int) -> dict[int, Counter]:
    result = {1: Counter(), 2: Counter()}
    for degree in range(1, max_degree + 1):
        library = tuple(permutations(range(degree)))
        for old in range(1, degree + 1):
            returns = {p: first_return(p, old) for p in library}
            for first, second in product(library, repeat=2):
                if len(reached(returns[first], returns[second])) != old:
                    continue
                for cap in result:
                    result[cap].update(sampled_pair(first, second, old, cap))
    # These larger fixtures exercise multiple completions that remain
    # disconnected despite certification, and mixed outcomes without it.
    fixtures = (
        ((1, 2, 3, 0, 4), (0, 2, 3, 1, 4)),
        ((1, 2, 3, 4, 0, 5), (0, 2, 3, 4, 1, 5)),
        ((1, 0, 2, 4, 3), (0, 2, 1, 4, 3)),
    )
    for first, second in fixtures:
        for cap in result:
            result[cap].update(sampled_pair(first, second, 1, cap))
    assert result[1]["uncertified_mixed"] > 0
    for stats in result.values():
        assert stats["certified_multi_connected"] > 0
        assert stats["certified_multi_disconnected"] > 0
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-enumeration-degree", type=int, default=5)
    parser.add_argument("--max-recurrence-degree", type=int, default=60)
    parser.add_argument("--max-mask-degree", type=int, default=5)
    parser.add_argument("--max-sampled-degree", type=int, default=4)
    args = parser.parse_args()
    assert 1 <= args.max_enumeration_degree <= args.max_recurrence_degree
    assert min(args.max_mask_degree, args.max_sampled_degree) >= 1
    started = perf_counter()
    counts = transitive_counts(args.max_recurrence_degree)
    numeric, error = check_numeric_bounds(counts, args.max_recurrence_degree)
    print(f"exact recurrence and uniform probability bounds: {numeric} (m,s) cases PASS")
    print(f"second-order diagnostic: maximum d^3-scaled error = {float(error):.6f}")
    bases, extensions, sparse_count = check_enumeration(args.max_enumeration_degree, counts)
    print(f"connected old pairs (including loops/duplicate generators): {bases} PASS")
    print(f"first-return extension pairs and old-orbit recurrence: {extensions} PASS")
    print(f"collision-free pairs and uniform conditional relative matchings: {sparse_count} PASS")
    mask_cases, averages = check_one_mask(args.max_mask_degree)
    print(f"one-mask probability: {mask_cases} fixed-subset cases; {averages} tau averages PASS")
    for cap, stats in check_sampled_cycles(args.max_sampled_degree).items():
        print(
            f"sampled cycles L={cap}: {stats['private_pairs']} private pairs, "
            f"{stats['completions']} matchings, {stats['certified_placements']} certified placements; "
            f"multi-completion disconnected={stats['certified_multi_disconnected']}, "
            f"uncertified mixed={stats['uncertified_mixed']} PASS"
        )
    print(f"PASS: finite combinatorial checks only; {perf_counter() - started:.3f}s")


if __name__ == "__main__":
    main()
