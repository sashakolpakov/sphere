"""Check the forest bridges, the rigid one-cycle template and its two bank orders."""

from collections import Counter
from itertools import permutations, product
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


def one_cycle_orders(half_width, extra):
    # Increasing names are the cyclic order within one shore of the fixed template.
    width = 2 * half_width
    paths = [tuple(range(2 * (extra + 1)))]
    paths.extend((i, i + 1) for i in range(2 * (extra + 1), width, 2))
    ears = {(2 * i + 1, 2 * i + 2) for i in range(extra)}
    good = []
    for ordered in permutations(paths):
        before = len(good)
        for directions in product((1, -1), repeat=len(paths)):
            bank = tuple(x for path, step in zip(ordered, directions) for x in path[::step])
            numerical_ears = set()
            for pos in range(1, width - 1, 2):
                a, b = bank[pos:pos + 2]
                if a % 2 == 0:
                    a, b = b, a
                if a % 2 == 1 and b == (a + 1) % width:
                    numerical_ears.add((a, b))
            if numerical_ears == ears:
                good.append(bank)
        assert len(good) > before  # Every prescribed order has a good orientation.
    assert 2 * len(good) >= 2 ** len(paths) * factorial(len(paths))
    return good


def one_cycle_assemblies(half_width, extra):
    width = 2 * half_width
    orders = one_cycle_orders(half_width, extra)
    # x_i^1 mates to y_i^0, and x_i^0 mates to y_(i-1)^1.
    mates = tuple((i - 1) % width for i in range(width))
    seen = set()
    for target in orders:
        target_rank = {site: index for index, site in enumerate(target)}
        for source in orders:
            match = tuple(target_rank[mates[site]] for site in source)
            source_ears = sum((match[i] ^ 1) == match[i + 1] for i in range(1, width - 1, 2))
            inverse = [None] * width
            for index, partner in enumerate(match):
                inverse[partner] = index
            target_ears = sum((inverse[i] ^ 1) == inverse[i + 1] for i in range(1, width - 1, 2))
            assert source_ears == target_ears == extra
            assert match not in seen
            seen.add(match)
    assert check_matching(next(iter(seen))) == (half_width,)
    return len(seen)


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
    assemblies = sum(one_cycle_assemblies(p, d) for p in range(2, 6) for d in range(1, p))
    print(f"{assemblies} rigid single-cycle assemblies tested through ten sites per bank.")


if __name__ == "__main__":
    main()
