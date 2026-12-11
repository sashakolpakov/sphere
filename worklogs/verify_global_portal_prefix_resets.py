"""Check exact gap traffic and native certificates after full prefix rebasing."""

from collections import Counter
from itertools import combinations_with_replacement, permutations

from verify_portal_inflation_words import assemble


def state(outer):
    traffic = [0] * (len(outer) + 1)
    runs = 0
    for i in range(1, len(outer)):
        left, right = outer.index(i), outer.index(i + 1)
        chosen = [
            min(left, right) < p < max(left, right) and x > i + 1
            for p, x in enumerate(outer)
        ]
        if left > right:
            chosen[right] = True
        runs += sum(
            bit and (p == 0 or not chosen[p - 1]) for p, bit in enumerate(chosen)
        )
        for g in range(1, len(outer)):
            traffic[g] += chosen[g - 1] and chosen[g]
    return 4 * len(outer) - 1 + 2 * runs, traffic, outer.index(1)


def insert(outer, gaps, original):
    old_cost, traffic, u = original
    sizes = Counter(gaps)
    m = len(gaps)
    first, last = min(sizes), max(sizes)
    if last <= u:
        junction = int(last < u)
    else:
        junction = 1 + sum(u < g < last for g in sizes)
    runs = len(sizes) - 1 + junction + sum(traffic[g] for g in sizes)
    cost = old_cost + 4 * m + 2 * runs
    out = []
    new_traffic = []
    next_low = 1
    for g, q in enumerate(traffic):
        if g in sizes:
            new_traffic.extend([0] * (sizes[g] + 1))
            out.extend(range(next_low, next_low + sizes[g]))
            next_low += sizes[g]
        else:
            new_traffic.append(
                q + (first < g < last) + (min(last, u) < g < max(last, u))
            )
        if g < len(outer):
            out.append(outer[g] + m)
    new_state = cost, new_traffic, first
    assert state(out) == new_state
    return tuple(out), new_state


def main():
    distributions = 0
    for h in range(1, 6):
        for outer in permutations(range(1, h + 1)):
            original = state(outer)
            for m in (1, 2, 3):
                for gaps in combinations_with_replacement(range(h + 1), m):
                    insert(outer, gaps, original)
                    distributions += 1
    outer = (4, 2, 6, 1, 5, 3)
    original = state(outer)
    for gaps in [(0, 2, 2), (7,), (2, 5, 8), (1, 1, 7), (5, 9), (3, 12, 16)]:
        outer, original = insert(outer, gaps, original)
        tree = (outer, (None,) * len(outer))
        literal, retained = assemble(tree)
        assert original[0] == literal and retained <= literal
    print(
        f"{distributions} complete traffic updates; six physical compiles, final h={len(outer)}"
    )


if __name__ == "__main__":
    main()
