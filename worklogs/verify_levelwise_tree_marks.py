"""Verify the two-ended level inventory and the chronological tree readout."""

from collections import Counter
from itertools import permutations
from math import prod
from random import Random


def end_rank(waiting, entry):
    position = waiting.index(entry)
    return min(position + 1, len(waiting) - position)


def check_level_inventory():
    tested = 0
    for width in (2, 4, 8):
        histogram = Counter()
        for order in permutations(range(width)):
            waiting = list(range(width))
            worst = 0
            for entry in order:
                worst = max(worst, end_rank(waiting, entry))
                waiting.remove(entry)
            histogram[worst] += 1
            tested += 1
        for bound in range(1, width + 1):
            counted = sum(total for rank, total in histogram.items() if rank <= bound)
            assert counted == prod(min(s, 2 * bound) for s in range(1, width + 1))
    return tested


def check_tree_orders():
    rng = Random(3019)
    for height in range(1, 9):
        for bound in (1, 2, 3, 7, 32):
            levels = [[1]]
            for _ in range(height):
                waiting = [child for parent in levels[-1] for child in (2*parent, 2*parent+1)]
                order = []
                while waiting:
                    allowed = sorted(set(waiting[:bound] + waiting[-bound:]))
                    entry = rng.choice(allowed)
                    order.append(entry)
                    waiting.remove(entry)
                levels.append(order)

            chronology = [site for level in levels for site in level]
            successor = dict(zip(chronology, chronology[1:] + [1]))
            time = {site: i for i, site in enumerate(chronology)}
            raw_length = sum(time[child] - time[child // 2] for child in chronology[1:])
            assert raw_length == 4**height - 1

            # Read the cycle from its numerical root, then form the station tips.
            tips = []
            site = 1
            for _ in chronology:
                if site != 1:
                    tips.append((site, False))
                if site.bit_length() <= height:
                    tips.extend([(2*site, True), (2*site+1, True)])
                site = successor[site]
            assert site == 1
            for parity in (0, 1):
                waiting = []
                previous_depth = None
                for child, opening in tips:
                    depth = child.bit_length() - 1
                    if depth % 2 != parity:
                        continue
                    if depth != previous_depth:
                        assert not waiting
                        previous_depth = depth
                    if opening:
                        waiting.append(child)
                    else:
                        assert end_rank(waiting, child) <= bound
                        waiting.remove(child)
                assert not waiting


if __name__ == "__main__":
    inventories = check_level_inventory()
    check_tree_orders()
    print(f"Checked {inventories:,} level orders and 40 full marked tree cycles.")
