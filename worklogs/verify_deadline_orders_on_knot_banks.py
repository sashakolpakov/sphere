"""Exact finite checks of prefix deadlines, their covers and balanced ranks."""

from itertools import combinations_with_replacement, permutations
from math import ceil, factorial, log, prod
from random import Random


def check_deadlines(size, orders):
    tested = 0
    for schedule in combinations_with_replacement(range(1, size + 1), size):
        widths = [deadline - row for row, deadline in enumerate(schedule)]
        if min(widths) < 1:
            continue
        admissible = [
            order for order in orders
            if all(target < deadline for target, deadline in zip(order, schedule))
        ]
        assert len(admissible) == prod(widths)
        for order in admissible:
            remaining = list(range(size))
            for row, target in enumerate(order):
                ready = [entry for entry in remaining if entry < schedule[row]]
                assert len(ready) == widths[row] and target in ready
                remaining.remove(target)
        tested += 1
    return tested


def check_covering_menus(size, orders):
    for width in range(1, size + 1):
        board = [order for order in orders if all(t < i + width for i, t in enumerate(order))]
        assert len(board) == width ** (size - width) * factorial(width)
        positions = {order: i for i, order in enumerate(orders)}
        masks = []
        for target_order in orders:
            mask = 0
            for order in board:
                covered = tuple(target_order[t] for t in order)
                mask |= 1 << positions[covered]
            masks.append(mask)
        uncovered = (1 << len(orders)) - 1
        count = 0
        while uncovered:
            best = max(masks, key=lambda mask: (mask & uncovered).bit_count())
            newly_covered = (best & uncovered).bit_count()
            assert newly_covered * len(orders) >= uncovered.bit_count() * len(board)
            uncovered &= ~best
            count += 1
        assert ceil(len(orders) / len(board)) <= count
        assert count <= ceil(len(orders) / len(board) * (1 + log(len(orders))))


def check_weighted_matrices(size, orders, random):
    positive_terms = 0
    for trial in range(24):
        # The two diagonal blocks allow large unusable preferences above them.
        cut = random.randrange(1, size + 1)
        blocks = (list(range(cut)), list(range(cut, size)))
        balanced = [[0] * size for _ in range(size)]
        for _ in range(1 + trial % 8):
            for block in blocks:
                image = list(block)
                random.shuffle(image)
                for i, t in zip(block, image):
                    balanced[i][t] += 1
        rows = [random.randint(1, 13) for _ in range(size)]
        columns = [random.randint(1, 19) for _ in range(size)]
        matrix = [
            [10000 if i < cut <= t else x * rows[i] * columns[t]
             for t, x in enumerate(row)]
            for i, row in enumerate(balanced)
        ]
        ranks = [[sum(y >= x for y in row) for x in row] for row in balanced]
        weights = [prod(matrix[i][t] for i, t in enumerate(p)) for p in orders]
        normalizer = sum(weights)
        assert normalizer > 0
        for order, weight in zip(orders, weights):
            if weight:
                rank_product = prod(ranks[i][t] for i, t in enumerate(order))
                assert factorial(size) * weight * rank_product <= size**size * normalizer
                positive_terms += 1
    return positive_terms


def main():
    schedules = menus = terms = 0
    random = Random(20261212)
    for size in range(1, 7):
        orders = list(permutations(range(size)))
        schedules += check_deadlines(size, orders)
        check_covering_menus(size, orders)
        menus += size
        terms += check_weighted_matrices(size, orders, random)
    print(f"{schedules} deadline schedules, {menus} covers, {terms} weighted matching tests")


if __name__ == "__main__":
    main()
