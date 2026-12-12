"""Enumerate both banks and the actual forest bridges for even widths through eight."""

from collections import Counter
from itertools import permutations
from math import factorial, prod


def partitions(total, least=1):
    if total == 0:
        yield ()
    for part in range(least, total + 1):
        for tail in partitions(total - part, part):
            yield (part,) + tail


def predicted_count(half_width, profile):
    divisor = prod(
        (2 * length) ** count * factorial(count)
        for length, count in Counter(profile).items()
    )
    quotient, remainder = divmod(4**half_width * factorial(half_width) ** 2, divisor)
    assert remainder == 0
    return quotient


def components(neighbours):
    unseen = set(range(len(neighbours)))
    result = []
    while unseen:
        group = {unseen.pop()}
        pending = list(group)
        while pending:
            fresh = unseen.intersection(neighbours[pending.pop()])
            unseen.difference_update(fresh)
            group.update(fresh)
            pending.extend(fresh)
        result.append(group)
    return result


def check_matching(matching):
    width = len(matching)
    # The two banks are [0,width) and [width,2*width). Every vertex has one
    # original bank edge and one mating edge. A cycle of length 4*l uses l pairs.
    neighbours = [[i ^ 1] for i in range(2 * width)]
    for source, target in enumerate(matching):
        neighbours[source].append(width + target)
        neighbours[width + target].append(source)
    cycles = components(neighbours)
    assert all(len(cycle) % 4 == 0 for cycle in cycles)
    profile = tuple(sorted(len(cycle) // 4 for cycle in cycles))

    quota = (len(cycles) - 1) // 2
    parts = [cycle.copy() for cycle in cycles]
    for shore in (0, width):
        added = 0
        for vertex in range(shore + 1, shore + width - 1, 2):
            if added == quota:
                break
            left = next(group for group in parts if vertex in group)
            right = next(group for group in parts if vertex + 1 in group)
            if left is not right:
                neighbours[vertex].append(vertex + 1)
                neighbours[vertex + 1].append(vertex)
                parts.remove(right)
                left.update(right)
                added += 1
        assert added == quota
    # Recompute from the expanded, still numbered graph, independently of the
    # contracted partition used to pick edges. Each new edge joined two components.
    assert len(components(neighbours)) == len(cycles) - 2 * quota
    return profile


def main():
    for width in range(2, 9, 2):
        counts = Counter(
            check_matching(matching) for matching in permutations(range(width))
        )
        expected = {p: predicted_count(width // 2, p) for p in partitions(width // 2)}
        assert counts == expected
        assert sum(counts.values()) == factorial(width)
        moment = sum(width ** len(p) * count for p, count in counts.items())
        assert moment == 2 ** (width - 1) * factorial(width)
        print(f"j={width}: {dict(sorted(counts.items()))}")


if __name__ == "__main__":
    main()
