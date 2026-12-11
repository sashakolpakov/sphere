"""Independently trace the actual frontier of the used portal ribbon subgraph."""

import argparse
from itertools import combinations, permutations, product
from math import comb


def rotate_to(row, element):
    pos = row.index(element)
    return row[pos:] + row[:pos]


def actual_rim(outer, used, include_passages=False, neutral=None):
    h = len(outer)
    if neutral is None:
        neutral = used
    positive = [("z", 0)] + [("b", i) for i in range(1, h + 1)] + [("g", 0)]
    for i in outer:
        positive.extend((("a", i), ("g", i)))
    negative = [("z", 0)]
    for i in range(1, h + 1):
        negative.extend((("a", i), ("b", i)))
    negative.reverse()
    next_item = {}
    for side, word in enumerate((positive, negative)):
        for i, (kind, label) in enumerate(word):
            next_item[side, kind, label] = (side, *word[(i + 1) % len(word)])

    # Boundary passage at a processed foot follows that band to its other shore.
    # Unprocessed apertures and guard ticks are just points of the old disk rim.
    current = (0, "z", 0)
    visited = set()
    output = []
    while current not in visited:
        visited.add(current)
        side, kind, label = current
        if (
            kind == "z"
            or (kind == "a" and label in used)
            or (kind == "b" and label in neutral)
        ):
            if include_passages:
                output.append(current)
            current = (1 - side, kind, label)
        else:
            output.append(current)
        current = next_item[current]
    assert len(visited) == len(next_item), "frontier is not a single circuit"
    return output


def gaps(order, used):
    previous = 0
    result = {}
    for pos, label in enumerate(order):
        if label == 0 or label in used:
            result[label] = order[previous:pos]
            previous = pos + 1
    return result


def check(outer, used):
    h = len(outer)
    outer = (*outer, 0)
    natural = (*range(1, h + 1), 0)
    pi_gaps = gaps(outer, used)
    natural_gaps = gaps(natural, used)
    rim = actual_rim(outer[:-1], used)
    guards = [label for _, kind, label in rim if kind == "g"]
    assert rotate_to(guards, 0) == [0, *outer[:-1]]
    remaining = [(side, kind, label) for side, kind, label in rim if kind != "g"]
    predicted = []
    for marker in pi_gaps:
        predicted.extend((0, "a", x) for x in pi_gaps[marker])
        for x in reversed(natural_gaps[marker]):
            predicted.extend(((1, "b", x), (1, "a", x)))
        predicted.extend((0, "b", x) for x in natural_gaps[marker])
    if remaining:
        assert rotate_to(remaining, predicted[0]) == predicted
    for destination in range(1, h + 1):
        if destination in used:
            continue
        parent = min((x for x in used if x > destination), default=0)
        start = (0, "a", destination)
        stop = (1, "a", destination)
        interval = rotate_to(rim, start)
        inside = [x for _, kind, x in interval[: interval.index(stop)] if kind == "g"]
        expected = rotate_to(list(outer), destination)
        assert inside == expected[: expected.index(parent)]
        if used == set(range(1, destination)):
            prefix = rotate_to(remaining, (1, "b", destination))
            assert prefix[:3] == [(1, "b", destination), stop, (0, "b", destination)]


def check_schedule_trees(h):
    from_schedules = set()
    for order in permutations(range(1, h + 1)):
        seen = {h + 1}
        parent = [0] * h
        for x in order:
            parent[x - 1] = min(y for y in seen if y > x)
            seen.add(x)
        from_schedules.add(tuple(parent))
    ordered = set()
    for row in product(*(range(i + 1, h + 2) for i in range(1, h + 1))):
        if not any(
            i < k < row[i - 1] < row[k - 1] for i, k in combinations(range(1, h + 1), 2)
        ):
            ordered.add(row)
    assert ordered == from_schedules
    return len(ordered)


def flexible_choices(h, active, neutral):
    for i in range(1, h + 1):
        if i in active:
            continue
        for p, right in zip(active, neutral):
            if i <= right:
                yield i, p, range(min(i, p), max(i, p))
                break
        else:
            yield i, h + 1, range(i, h + 1)


def check_flexible(outer, active, neutral):
    h = len(outer)
    rim = actual_rim(outer, set(active), neutral=set(neutral))
    guards = [j for _, kind, j in rim if kind == "g"]
    assert rotate_to(guards, 0) == [0, *outer]
    for i, p, _ in flexible_choices(h, active, neutral):
        interval = rotate_to(rim, (0, "a", i))
        actual = [
            j for _, kind, j in interval[: interval.index((1, "a", i))] if kind == "g"
        ]
        marks = rotate_to([*outer, 0], i)
        assert actual == marks[: marks.index(0 if p == h + 1 else p)]


def check_flexible_trees(h):
    trees = set()

    def grow(active, neutral, parents):
        if len(active) == h:
            trees.add(tuple(parents))
            return
        for i, p, choices in flexible_choices(h, active, neutral):
            parents[i - 1] = p
            for j in choices:
                grow(sorted((*active, i)), sorted((*neutral, j)), parents)
            parents[i - 1] = 0

    grow([], [], [0] * h)
    possible = [[j for j in range(1, h + 2) if j != i] for i in range(1, h + 1)]
    expected = set()
    for row in product(*possible):
        edges = [sorted((j, x)) for j, x in enumerate(row, 1)]
        if any(
            a < c < b < d or c < a < d < b for (a, b), (c, d) in combinations(edges, 2)
        ):
            continue
        reaches_root = {h + 1}
        for i in range(1, h + 1):
            path = set()
            while i not in reaches_root and i not in path:
                path.add(i)
                i = row[i - 1]
            if i not in reaches_root:
                break
            reaches_root.update(path)
        if len(reaches_root) == h + 1:
            expected.add(row)
    assert expected == trees and len(trees) == comb(3 * h, h) // (2 * h + 1)
    return len(trees)


def multiply(*words):
    stack = []
    for word in words:
        for x in word:
            if stack and stack[-1] == -x:
                stack.pop()
            else:
                stack.append(x)
    return tuple(stack)


def inverse(word):
    return tuple(-x for x in reversed(word))


def check_free_words(outer):
    # Use actual positive-to-negative band traversals as positive generators.
    # The bridge 0 is a tree edge, so its letter is empty in this basing.
    def read(trace):
        words = []
        for side, kind, j in trace:
            if j not in used or kind not in ("a", "b"):
                continue
            word = a_words[j] if kind == "a" else (j,)
            words.append(inverse(word) if side else word)
        return multiply(*words)

    def close_guards(trace):
        trace = rotate_to(trace, (0, "g", 0))
        return {
            j: read(trace[:i]) for i, (_, kind, j) in enumerate(trace) if kind == "g"
        }

    pos = {x: j for j, x in enumerate(outer)}
    used, a_words, factors = set(), {}, {}
    trace = actual_rim(outer, used, True)
    old = close_guards(trace)
    for i in range(1, len(outer) + 1):
        interval = rotate_to(trace, (0, "a", i))
        a_words[i] = read(interval[: interval.index((1, "a", i))])
        used.add(i)
        trace = actual_rim(outer, used, True)
        assert not read(trace), "the current disk cap must kill its entire rim"
        new = close_guards(trace)
        factors[i] = multiply(new[i], inverse(old[i]))
        previous_b = (i - 1,) if i > 1 else ()
        assert factors[i] == multiply((i,), inverse(previous_b))
        earlier = [factors[j] for j in range(i - 1, 0, -1) if pos[j] < pos[i]]
        assert a_words[i] == multiply(inverse(multiply(*earlier)), previous_b)
        for j in outer:
            expect = multiply(factors[i], old[j]) if pos[j] >= pos[i] else old[j]
            assert new[j] == expect
        old = new
    crossings = sum(
        min(pos[j], pos[j + 1]) < pos[i] < max(pos[j], pos[j + 1])
        for i in outer
        for j in range(1, i - 1)
    )
    descents = sum(pos[j] > pos[j + 1] for j in range(1, len(outer)))
    assert sum(map(len, a_words.values())) == crossings + descents
    prev = ()
    for i in outer:
        earlier = [factors[j] for j in range(i - 1, 0, -1) if pos[j] < pos[i]]
        w = multiply(*earlier)
        assert multiply(inverse(prev), old[i]) == multiply(inverse(w), factors[i], w)
        prev = old[i]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-handles", type=int, default=5)
    args = parser.parse_args()
    if args.max_handles < 1:
        parser.error("the maximum handle count must be positive")
    for h in range(1, args.max_handles + 1):
        labels = tuple(range(1, h + 1))
        states = 0
        flexible = [
            (a, b)
            for size in range(h + 1)
            for a in combinations(labels, size)
            for b in combinations(labels, size)
            if all(prev < i <= j for prev, i, j in zip((0, *b), a, b))
        ]
        for outer in permutations(labels):
            check_free_words(outer)
            for size in range(h + 1):
                for used in combinations(labels, size):
                    check(outer, set(used))
                    states += 1
            for a, b in flexible:
                check_flexible(outer, a, b)
        print(
            f"h={h}: {states} matched frontiers checked, {check_schedule_trees(h)} matched "
            f"schedule trees, {len(flexible)} flexible states per order and "
            f"{check_flexible_trees(h)} flexible schedule trees"
        )
