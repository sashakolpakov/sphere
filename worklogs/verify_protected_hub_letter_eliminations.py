"""Keep all live upper ports in one disk, and check the lower three-edge bridge."""

import argparse
from collections import deque
from itertools import permutations
from random import Random

from cut_registered_corner_ribbon import disk_cycles
from verify_adaptive_ribbon_cap_voltages import sew
from verify_zero_path_pivots_in_the_mirror_bouquet import mirror_bouquet


def lower_paths(root, upper, disks, owner, partner, words):
    previous = {root: None}
    pending = deque([root])
    while pending:
        old = pending.popleft()
        for dart in disks[old]:
            adjacent = owner[partner[dart]]
            if not words[dart] and adjacent != upper and adjacent not in previous:
                previous[adjacent] = dart
                pending.append(adjacent)
    return previous


def check(order, elimination):
    rotation, partner, words = mirror_bouquet(order)
    upper_dart = 0
    lengths = []
    for letter in elimination:
        disks = list(disk_cycles(rotation))
        owner = {x: v for v, disk in enumerate(disks) for x in disk}
        upper = owner[upper_dart]
        copies = [x for x, w in enumerate(words) if w == (letter+1,)]
        assert len(copies) == 2
        top, bottom = sorted(copies, key=lambda x: owner[x] != upper)
        assert owner[top] == owner[partner[top]] == upper
        assert upper not in (owner[bottom], owner[partner[bottom]])

        rung_in = rotation[partner[top]]
        rung_out = rotation[top]
        assert rotation[partner[rung_in]] == partner[bottom]
        assert rotation[partner[rung_out]] == bottom
        start, goal = owner[partner[rung_in]], owner[partner[rung_out]]
        previous = lower_paths(start, upper, disks, owner, partner, words)
        assert len(previous) == len(disks)-1
        returning = []
        while goal != start:
            dart = previous[goal]
            returning.append(dart)
            goal = owner[dart]
        curve = (top, rung_in, *reversed(returning), partner[rung_out])
        assert len(curve) == len(set(min(x, partner[x]) for x in curve))
        lengths.append(len(curve))

        rotation, partner, words, sources = sew(rotation, partner, words, curve)
        words = tuple(tuple(y for y in w if abs(y) != letter+1) for w in words)
        first = {}
        for dart, source in enumerate(sources):
            first.setdefault(source, dart)
        upper_dart = first[top]
        disks = list(disk_cycles(rotation))
        owner = {x: v for v, disk in enumerate(disks) for x in disk}
        upper = owner[upper_dart]
        front, back = owner[len(sources)+1], owner[len(sources)+3]
        bottom_now = first[bottom]
        sectors = (owner[bottom_now], owner[partner[bottom_now]])
        assert upper not in sectors
        for cap, sector in zip((front, back), sectors):
            assert any(owner[partner[x]] == sector and not words[x] for x in disks[cap])
        assert len(lower_paths(front, upper, disks, owner, partner, words)) == len(disks)-1
    assert all(not word for word in words)
    return lengths


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--size', type=int)
    parser.add_argument('--seed', type=int, default=731)
    args = parser.parse_args()
    if args.size:
        rng = Random(args.seed)
        order = list(range(args.size))
        elimination = list(order)
        rng.shuffle(order)
        rng.shuffle(elimination)
        lengths = check(order, elimination)
        print('blocks', len(order), 'total reduced band traversals', sum(lengths))
    else:
        for order in permutations(range(5)):
            for elimination in (range(5), reversed(range(5)), (2, 0, 4, 1, 3)):
                check(order, elimination)
        print('Verified the protected disk, the two original lower endpoints, and the '
              'three-edge cap bridge in 360 five-block cases.')
