"""Check cycle merging for the one-knot time records, including opaque slot orders."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb


def words_with_counts(counts):
    if not any(counts):
        yield ()
        return
    for name, count in enumerate(counts):
        if count:
            remaining = list(counts)
            remaining[name] -= 1
            for tail in words_with_counts(remaining):
                yield (name, *tail)


def time_cycles(successor):
    assert sorted(successor) == list(range(len(successor)))
    seen = set()
    cycles = []
    for start in range(len(successor)):
        if start in seen:
            continue
        cycle = []
        time = start
        while time not in seen:
            seen.add(time)
            cycle.append(time)
            time = successor[time]
        assert time == start
        cycles.append(cycle)
    return cycles


def connected_time_sets(outgoing, incoming):
    # Flood the undirected name graph, treating event times as distinct edges.
    unused = set(range(len(outgoing)))
    components = set()
    while unused:
        first = next(iter(unused))
        names = {outgoing[first], incoming[first]}
        old_names = set()
        while names != old_names:
            old_names = names.copy()
            for time in unused:
                if outgoing[time] in names or incoming[time] in names:
                    names.update((outgoing[time], incoming[time]))
        component = frozenset(time for time in unused if outgoing[time] in names)
        components.add(component)
        unused -= component
    return components


def check_merges(outgoing, incoming, opaque_slots=False):
    assert Counter(outgoing) == Counter(incoming)
    names = sorted(set(outgoing), reverse=opaque_slots)
    slots = {name: [j for j, letter in enumerate(outgoing) if letter == name]
             for name in names}
    successor = list(range(len(outgoing)))
    for name in names:
        destinations = [j for j, letter in enumerate(incoming) if letter == name]
        if opaque_slots:
            # Reorder true slots and add an independent destination permutation.
            slots[name] = slots[name][1::2] + slots[name][::2]
            destinations.reverse()
        for source, target in zip(slots[name], destinations):
            successor[source] = target

    for name in names:
        before = time_cycles(successor)
        cycle_of = {time: i for i, cycle in enumerate(before) for time in cycle}
        selected = []
        visited = set()
        for source in slots[name]:
            cycle = cycle_of[source]
            if cycle not in visited:
                selected.append(source)
                visited.add(cycle)

        # The selected subrow rotates one step. All bypassed ribbons stay put.
        destinations = [successor[source] for source in selected]
        for source, target in zip(selected, destinations[1:] + destinations[:1]):
            successor[source] = target
        merged = frozenset(time for i in visited for time in before[i])
        expected = {frozenset(cycle) for i, cycle in enumerate(before) if i not in visited}
        assert {frozenset(cycle) for cycle in time_cycles(successor)} == expected | {merged}

    assert all(outgoing[j] == incoming[target] for j, target in enumerate(successor))
    cycles = {frozenset(cycle) for cycle in time_cycles(successor)}
    assert cycles == connected_time_sets(outgoing, incoming)
    return len(cycles)


def connected_probability(m, d):
    probabilities = [Fraction(0)]
    for width in range(1, m + 1):
        disconnected = sum(
            Fraction(comb(width - 1, s - 1), comb(width * d, s * d)) * probabilities[s]
            for s in range(1, width)
        )
        probabilities.append(1 - disconnected)
    return probabilities[m]


def check_uniform_probability(m, d):
    # A common relabelling of event times groups the first word without changing
    # connectivity. Conditional on this word the other word is still uniform.
    outgoing = tuple(name for name in range(m) for _ in range(d))
    total = disconnected = 0
    subsets = [frozenset(names) for s in range(1, m // 2 + 1)
               for names in combinations(range(m), s)]
    invariant_count = Counter()
    for incoming in words_with_counts([d] * m):
        total += 1
        disconnected += len(connected_time_sets(outgoing, incoming)) > 1
        for subset in subsets:
            if all((u in subset) == (v in subset) for u, v in zip(outgoing, incoming)):
                invariant_count[subset] += 1
    for subset in subsets:
        assert Fraction(invariant_count[subset], total) == Fraction(1, comb(m * d, len(subset) * d))
    bound = sum((Fraction(comb(m, s), comb(m * d, s * d)) for s in range(1, m // 2 + 1)),
                Fraction(0))
    probability = Fraction(disconnected, total)
    assert probability <= bound
    assert probability == 1 - connected_probability(m, d)
    return probability, bound


if __name__ == "__main__":
    cases = ((1,), (3,), (1, 1), (2, 2), (4, 4), (1, 1, 1, 1), (2, 2, 2), (1, 2, 3))
    for counts in cases:
        words = list(words_with_counts(counts))
        for outgoing, incoming in product(words, repeat=2):
            first = check_merges(outgoing, incoming)
            assert check_merges(outgoing, incoming, opaque_slots=True) == first
            names = tuple(range(len(counts)))
            guard_outgoing = names[1:] + names[:1]
            assert check_merges(outgoing + guard_outgoing, incoming + names, opaque_slots=True) == 1
        print(f"{counts}: {len(words)**2} ordered word pairs, both slot conventions verified")
    for m, d in ((2, 4), (3, 2), (4, 2), (5, 1), (3, 3)):
        failure, bound = check_uniform_probability(m, d)
        print(f"m={m}, d={d}: failure {failure}, union bound {bound}")
