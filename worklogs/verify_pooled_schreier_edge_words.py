#!/usr/bin/env python3
"""Check the anonymous pooled-cycle readout for named permutations.

Standard library only; no files are written. For generator j=1,...,k,
repeat every sheet j times in each oriented cycle. The data length is
b=d*k*(k+1)/2. Insert copies of one new delimiter into the component
gaps, each gap nonempty. The budget may be b+1, or the sharper
max(r,k*(k+1)/2+1), where r is the number of cycle components. For
transitive actions the uniform budget max((k-1)*d+1,k*(k+1)/2+1) works.
Component order, their cyclic cuts, and the global cyclic cut may all
vary. The delimiter is uniquely most frequent, even without a majority.
Cyclic runs recover j and its cycle, including fixed points. Global
reversal inverts every named generator simultaneously.

No geometric, sphere, Regina, or tetrahedron claim is checked here.
"""

from __future__ import annotations

from collections import Counter
from itertools import groupby, permutations, product
from random import Random
from time import perf_counter


Word = tuple[int, ...]
Action = tuple[Word, ...]


def inverse(permutation: Word) -> Word:
    result = [0] * len(permutation)
    for source, target in enumerate(permutation):
        result[target] = source
    return tuple(result)


def cycles(permutation: Word) -> tuple[Word, ...]:
    unused = set(range(len(permutation)))
    result = []
    while unused:
        start = min(unused)
        current, cycle = start, []
        while current in unused:
            cycle.append(current)
            unused.remove(current)
            current = permutation[current]
        assert current == start
        result.append(tuple(cycle))
    return tuple(result)


def rotate(word: Word, start: int) -> Word:
    return word[start:] + word[:start]


def anonymize(word: Word) -> tuple[Word, dict[int, int]]:
    names = {}
    result = []
    for letter in word:
        if letter not in names:
            names[letter] = len(names)
        result.append(names[letter])
    return tuple(result), names


def cyclic_runs(word: Word) -> tuple[tuple[int, int], ...]:
    assert word
    if len(set(word)) == 1:
        return ((word[0], len(word)),)
    start = next(index for index in range(len(word)) if word[index] != word[index - 1])
    return tuple((letter, len(tuple(run))) for letter, run in groupby(rotate(word, start)))


def split_pool(word: Word) -> tuple[int, tuple[Word, ...]]:
    counts = Counter(word)
    delimiter, multiplicity = counts.most_common(1)[0]
    assert all(count < multiplicity for letter, count in counts.items() if letter != delimiter)
    start = word.index(delimiter)
    opened = rotate(word, start)
    components = []
    current = []
    for letter in opened + (delimiter,):
        if letter == delimiter:
            if current:
                components.append(tuple(current))
                current = []
        else:
            current.append(letter)
    assert components
    return delimiter, tuple(components)


def pool_components(
    components: list[Word],
    delimiter: int,
    mode: int,
    rng: Random,
    delimiter_copies: int | None = None,
) -> Word:
    data_length = sum(map(len, components))
    count = len(components)
    assert 1 <= count <= data_length
    if mode == 1:
        components = [rotate(word, 1 % len(word)) for word in reversed(components)]
    elif mode == 2:
        rng.shuffle(components)
        components = [rotate(word, rng.randrange(len(word))) for word in components]
    gap_sum = data_length + 1 if delimiter_copies is None else delimiter_copies
    assert gap_sum >= count
    data_counts = Counter(letter for component in components for letter in component)
    assert gap_sum > max(data_counts.values())
    if mode == 2:
        cuts = [0] + sorted(rng.sample(range(1, gap_sum), count - 1)) + [gap_sum]
        gaps = [right - left for left, right in zip(cuts, cuts[1:])]
    else:
        gaps = [1] * count
        gaps[0 if mode == 0 else -1] += gap_sum - count
    assert all(gap > 0 for gap in gaps) and sum(gaps) == gap_sum
    return tuple(
        letter
        for component, gap in zip(components, gaps)
        for letter in component + (delimiter,) * gap
    )


def transitive(action: Action) -> bool:
    reached = {0}
    frontier = [0]
    while frontier:
        source = frontier.pop()
        for permutation in action:
            target = permutation[source]
            if target not in reached:
                reached.add(target)
                frontier.append(target)
    return len(reached) == len(action[0])


def encode(action: Action, mode: int, rng: Random, budget: str) -> Word:
    degree = len(action[0])
    components = [
        tuple(sheet for sheet in cycle for _ in range(generator))
        for generator, permutation in enumerate(action, 1)
        for cycle in cycles(permutation)
    ]
    total_width = len(action) * (len(action) + 1) // 2
    data_length = degree * total_width
    if budget == "majority":
        delimiter_copies = data_length + 1
    elif budget == "minimum":
        delimiter_copies = max(len(components), total_width + 1)
    else:
        assert budget == "uniform" and transitive(action)
        assert len(components) <= (len(action) - 1) * degree + 1
        delimiter_copies = max((len(action) - 1) * degree + 1, total_width + 1)
    word = pool_components(components, degree, mode, rng, delimiter_copies)
    assert len(word) == data_length + delimiter_copies
    if budget == "uniform" and len(action) == 2 and degree >= 3:
        assert len(word) == 4 * degree + 1
    return word


def decode(word: Word) -> tuple[tuple[int, ...], Action]:
    delimiter, components = split_pool(word)
    sheets = tuple(sorted(set(word) - {delimiter}))
    names = {sheet: index for index, sheet in enumerate(sheets)}
    generators = {}
    for component in components:
        runs = cyclic_runs(component)
        widths = {width for _, width in runs}
        assert len(widths) == 1
        generator = widths.pop()
        cycle = tuple(letter for letter, _ in runs)
        assert len(set(cycle)) == len(cycle)
        table = generators.setdefault(generator, {})
        for index, source in enumerate(cycle):
            assert source not in table
            table[source] = cycle[(index + 1) % len(cycle)]
    assert set(generators) == set(range(1, max(generators) + 1))
    action = []
    for generator in range(1, len(generators) + 1):
        table = generators[generator]
        assert set(table) == set(sheets) == set(table.values())
        action.append(tuple(names[table[sheet]] for sheet in sheets))
    total_width = len(action) * (len(action) + 1) // 2
    counts = Counter(word)
    assert all(counts[sheet] == total_width for sheet in sheets)
    return sheets, tuple(action)


def transported_action(action: Action, names: dict[int, int], sheets: Word) -> Action:
    positions = {sheet: index for index, sheet in enumerate(sheets)}
    source_to_new = {old: positions[names[old]] for old in range(len(action[0]))}
    result = []
    for permutation in action:
        table = [0] * len(permutation)
        for source, target in enumerate(permutation):
            table[source_to_new[source]] = source_to_new[target]
        result.append(tuple(table))
    return tuple(result)


def canonical_action(action: Action, unoriented: bool = False) -> Action:
    degree = len(action[0])
    candidates = []
    orientations = (action, tuple(map(inverse, action))) if unoriented else (action,)
    for orientation in orientations:
        for labels in permutations(range(degree)):
            candidates.append(
                transported_action(orientation, dict(enumerate(labels)), tuple(range(degree)))
            )
    return min(candidates)


def canonical_pool(word: Word, unoriented: bool = False) -> Word:
    orientations = (word, word[::-1]) if unoriented else (word,)
    return min(
        anonymize(rotate(direction, start))[0]
        for direction in orientations
        for start in range(len(direction))
    )


def check_action(action: Action, rng: Random, collision_tables=None) -> int:
    count = 0
    budgets = ("majority", "minimum", "uniform") if transitive(action) else ("majority", "minimum")
    for budget in budgets:
        for mode in range(3):
            pooled = encode(action, mode, rng, budget)
            for start in {0, 1 % len(pooled), rng.randrange(len(pooled))}:
                for reverse in (False, True):
                    direction = pooled[::-1] if reverse else pooled
                    anonymous, names = anonymize(rotate(direction, start))
                    sheets, recovered = decode(anonymous)
                    expected = tuple(map(inverse, action)) if reverse else action
                    assert recovered == transported_action(expected, names, sheets)
                    count += 1
            if collision_tables is not None:
                for unoriented in (False, True):
                    code = canonical_pool(pooled, unoriented)
                    value = canonical_action(action, unoriented)
                    table = collision_tables[unoriented]
                    assert code not in table or table[code] == value
                    table[code] = value
    return count


def check_latin(rng: Random) -> int:
    cases = 0
    for order in range(1, 7):
        a, b, c = [list(range(order)) for _ in range(3)]
        for symbols in (a, b, c):
            rng.shuffle(symbols)
        triples = [
            (a[row], order + b[column], 2 * order + c[(row + column) % order])
            for row in range(order)
            for column in range(order)
        ]
        for mode in range(3):
            components = [(x, y, y, z, z, z) for x, y, z in triples]
            pooled = pool_components(components, 3 * order, mode, rng)
            for direction in (pooled, pooled[::-1]):
                anonymous, names = anonymize(rotate(direction, rng.randrange(len(direction))))
                _, pieces = split_pool(anonymous)
                recovered = []
                roles = {}
                for piece in pieces:
                    runs = cyclic_runs(piece)
                    assert len(runs) == 3 and {width for _, width in runs} == {1, 2, 3}
                    by_role = {width: letter for letter, width in runs}
                    for width, letter in by_role.items():
                        assert letter not in roles or roles[letter] == width
                        roles[letter] = width
                    recovered.append(tuple(by_role[width] for width in (1, 2, 3)))
                assert Counter(recovered) == Counter(
                    tuple(names[letter] for letter in triple) for triple in triples
                )
                cases += 1
    return cases


def main() -> None:
    started = perf_counter()
    rng = Random(20261210)
    action_count = reading_count = transitive_count = 0
    collision_tables = ({}, {})
    for degree in range(1, 5):
        library = tuple(permutations(range(degree)))
        for generator_count in (1, 2):
            for action in product(library, repeat=generator_count):
                reading_count += check_action(action, rng, collision_tables)
                action_count += 1
                transitive_count += transitive(action)
    print(f"exhaustive actions: {action_count}; decoded layout/orientation readings: {reading_count} PASS")
    print("anonymous cyclic collisions: simultaneous conjugacy only; reversal adds common inversion PASS")
    print(
        f"majority and sharp per-action delimiter budgets: PASS; "
        f"uniform budget on {transitive_count} transitive actions, k=2 gives 4d+1: PASS"
    )

    random_count = 0
    for _ in range(72):
        degree, generator_count = rng.randrange(1, 13), rng.randrange(1, 7)
        action = []
        for _ in range(generator_count):
            permutation = list(range(degree))
            rng.shuffle(permutation)
            action.append(tuple(permutation))
        reading_count += check_action(tuple(action), rng)
        random_count += 1
    for degree in (1, 2, 5, 11):
        identity = tuple(range(degree))
        full_cycle = tuple((index + 1) % degree for index in range(degree))
        for action in ((identity,) * 6, (full_cycle,) * 6, (identity, full_cycle) * 3):
            reading_count += check_action(action, rng)
            random_count += 1
    print(f"larger random/fixed-point/duplicate-cycle actions: {random_count} PASS")

    cut_cases = 0
    for width in range(1, 7):
        for length in range(1, 7):
            word = tuple(letter for letter in range(length) for _ in range(width))
            for start in range(len(word)):
                runs = cyclic_runs(rotate(word, start))
                assert all(run_width == width for _, run_width in runs)
                assert len(runs) == length
                cut_cases += 1
    print(f"all cuts, including inside repeated-letter runs: {cut_cases} PASS")
    print(f"Latin triples a b b c c c, anonymous/reversed: {check_latin(rng)} cases PASS")
    print(f"PASS: purely combinatorial decoder checks; {perf_counter() - started:.3f}s")


if __name__ == "__main__":
    main()
