"""Check prescribed chord orders and projected tree-exchange prices."""

from collections import Counter
from itertools import combinations, permutations

from verify_adaptive_cycle_certificates import compose, first_return, length, protected_kruskal_cost
from verify_batched_rotation_faces import UnionFind, cyclic_reduce
from verify_clock_cycle_substitution import cycles, inverse


def matchings(sites):
    if not sites:
        yield ()
        return
    first, *rest = sites
    for i, partner in enumerate(rest):
        for tail in matchings(rest[:i] + rest[i + 1 :]):
            yield ((first, partner),) + tail


def toggle(permutation, chords):
    result = list(permutation)
    for i, j in chords:
        result[i], result[j] = result[j], result[i]
    return result


def complementary_order(circle, order):
    if not order:
        return ()
    first = order[0]
    daughters = cycles(toggle(circle, [first]))
    assert len(daughters) == 2
    side = set(daughters[0])
    partner = next(chord for chord in order[1:] if (chord[0] in side) != (chord[1] in side))
    rest = tuple(chord for chord in order[1:] if chord != partner)
    return (partner, first) + complementary_order(toggle(circle, (first, partner)), rest)


def relative_words(circle, order, signs):
    """Read the actual signed differences at the toggled sites of each snapshot."""
    current = circle
    toggled = set()
    words = []
    for chord in order:
        current = toggle(current, [chord])
        toggled.update(chord)
        for cycle in cycles(current):
            words.append(cyclic_reduce(signs[i] for i in cycle if i in toggled))
    return words


def eliminates(words, generators):
    """Try free-group Tietze pivots, keeping signs and the order of the other letters."""
    if not generators:
        return not any(words)
    for word in sorted(words, key=len):
        for index, pivot in enumerate(word):
            if sum(abs(x) == abs(pivot) for x in word) != 1:
                continue
            tail = word[index + 1 :] + word[:index]
            replacement = {pivot: [-x for x in reversed(tail)], -pivot: tail}
            new_words = [
                cyclic_reduce(y for x in row for y in replacement.get(x, [x]))
                for row in words if row != word
            ]
            if eliminates(new_words, generators - {abs(pivot)}):
                return True
    return False


def check_prescribed_orders():
    counts = {}
    for size in range(2, 9, 2):
        circle = list(range(1, size)) + [0]
        inputs = orders = 0
        for matching in matchings(range(size)):
            if len(cycles(toggle(circle, matching))) != 1:
                continue
            inputs += 1
            signs = {}
            for label, (i, j) in enumerate(matching, 1):
                signs[i], signs[j] = label, -label
            for first in permutations(matching):
                second = complementary_order(circle, first)
                assert sorted(first) == sorted(second)
                words = relative_words(circle, first, signs) + relative_words(circle, second, signs)
                assert eliminates(words, set(range(1, len(matching) + 1))), (first, second)
                orders += 1
        counts[size] = (inputs, orders)
    assert counts == {2: (0, 0), 4: (1, 2), 6: (0, 0), 8: (21, 504)}
    return counts


def site_tree_complements(matching):
    size = 2 * len(matching)
    orbit = {i: v for v, chord in enumerate(matching) for i in chord}
    for tree in combinations(range(size), len(matching) - 1):
        components = UnionFind(len(matching))
        if all(components.join(orbit[(i - 1) % size], orbit[i]) for i in tree):
            yield sorted(set(range(size)) - set(tree))


def batch_paths(midpoint, present, pending):
    """Enumerate monotone exchanges by actual contour and midpoint cycle tests."""
    if not pending:
        yield ()
        return
    for size in range(1, len(pending) + 1):
        for added in combinations(pending, size):
            middle = toggle(midpoint, present + added)
            if len(cycles(middle)) != size + 1:
                continue
            for removed in combinations(present, size):
                end = toggle(middle, removed)
                if len(cycles(end)) != 1:
                    continue
                remaining_a = tuple(e for e in present if e not in removed)
                remaining_b = tuple(e for e in pending if e not in added)
                # Installed B-edges now belong to the base and cannot be removed.
                for tail in batch_paths(toggle(midpoint, added), remaining_a, remaining_b):
                    yield ((added, removed),) + tail


def arm_snapshots(circle, order):
    result = [circle]
    for chord in order:
        result.append(toggle(result[-1], [chord]))
    return result


def check_price(circle, first, second, path, names):
    first_arm = arm_snapshots(circle, first + second)
    second_order = []
    for added, removed in path:
        second_order.extend(added)
        second_order.extend(reversed(removed))
    second_arm = arm_snapshots(circle, second_order)
    assert second_arm[-1] == first_arm[-1]
    midpoints = [first_arm[len(first)]]
    position = 0
    for added, removed in path:
        position += len(added)
        midpoints.append(second_arm[position])
        position += len(removed)

    projected_size = len(names)
    formula = 2 * projected_size
    for middle in midpoints:
        lengths = [len(set(cycle).intersection(names)) for cycle in cycles(middle)]
        assert min(lengths) > 0
        formula += projected_size - max(lengths)

    snapshots = [
        set(map(tuple, cycles(first_return(state, names))))
        for state in first_arm + list(reversed(second_arm[1:-1]))
    ]
    assert formula == protected_kruskal_cost(projected_size, snapshots, {0, len(first + second)})
    return formula


def check_prices():
    counts = Counter()
    profiles = set()
    for genus in (2, 3):
        size = 4 * genus
        circle = list(range(1, size)) + [0]
        shapes = (
            tuple((4 * i, 4 * i + 2) for i in range(genus)),
            tuple((2 * i, size - 2 - 2 * i) for i in range(genus)),
        )
        for first in shapes:
            midpoint = toggle(circle, first)
            free = sorted(set(range(size)) - {i for chord in first for i in chord})
            for second in matchings(free):
                if len(cycles(toggle(midpoint, second))) != 1:
                    continue
                counts["ordered tree pairs"] += 1
                complements = list(site_tree_complements(first + second))
                # At g=2 check every site tree and every accepted path. At g=3
                # sample five evenly spaced trees and the first path of each shape.
                if genus == 3:
                    complements = [complements[i * (len(complements) - 1) // 4] for i in range(5)]
                seen = set()
                for path in batch_paths(midpoint, first, second):
                    profile = tuple(len(added) for added, _ in path)
                    if genus == 3 and profile in seen:
                        continue
                    seen.add(profile)
                    profiles.add(profile)
                    counts["exchange paths"] += 1
                    prices = [check_price(circle, first, second, path, names) for names in complements]
                    counts["projected price checks"] += len(prices)
                    if min(prices) < max(prices):
                        counts["paths with tree-dependent price"] += 1
    assert profiles == {(2,), (1, 1), (3,), (1, 2), (2, 1), (1, 1, 1)}
    assert counts["paths with tree-dependent price"] > 0
    return counts, sorted(profiles)


def check_singleton_completion():
    """Test each induced pivot matching on every rooted seven-site circle."""
    bigons = ((1, 2), (3, 4), (5, 6))
    size = 2 * len(bigons) + 1
    midpoint = toggle(range(size), bigons)
    tested = accepted = 0
    for tail in permutations(range(1, size)):
        order = (0, *tail)
        initial = [0] * size
        for i, site in enumerate(order):
            initial[site] = order[(i + 1) % size]
        for pivot_count in range(len(bigons) + 1):
            for pivots in combinations(bigons, pivot_count):
                # On one full circle this is maximal splitting on the pivots.
                noncrossing = len(cycles(toggle(initial, pivots))) == 1 + pivot_count
                current = initial
                for dart, mate in bigons:
                    if (dart, mate) in pivots:
                        continue
                    predecessor = inverse(current)[dart]
                    current = toggle(current, [(predecessor, dart), (dart, mate)])
                    assert current[mate] == dart
                distance = length(compose(inverse(midpoint), current))
                assert (distance == len(cycles(midpoint)) - 1) == noncrossing
                accepted += noncrossing
                tested += 1
    return accepted, tested


if __name__ == "__main__":
    print("Sites and (one-face matchings, prescribed orders):", check_prescribed_orders())
    counts, profiles = check_prices()
    print("Tree-exchange checks:", dict(counts))
    print("Batch size sequences:", profiles)
    print("Closable pivot sets and total checked:", check_singleton_completion())
