"""Eliminate each marked edge through the current zero graph and both genuine caps."""

import argparse
from collections import deque
from itertools import permutations
from random import Random

from cut_registered_corner_ribbon import disk_cycles
from verify_adaptive_ribbon_cap_voltages import sew, verify_flat


def mirror_bouquet(order):
    n = len(order)
    if sorted(order) != list(range(n)):
        raise ValueError('Expected a permutation of the block bank')
    at_closing = sorted(range(n), key=order.__getitem__)
    ports = [(e, 1) for e in at_closing] + [(e, -1) for e in range(n)]
    darts = [(side, e, direction, rung) for side in (0, 1)
             for e, direction in ports for rung in (False, True)]
    number = {v:i for i, v in enumerate(darts)}
    rotation, partner, words = [], [], []
    for i, (side, e, direction, rung) in enumerate(darts):
        offset = i % (4*n)
        rotation.append(4*n*side + (offset+(1 if side == 0 else -1)) % (4*n))
        mate = ((1-side, e, direction, True) if rung else (side, e, -direction, False))
        partner.append(number[mate])
        words.append(() if rung else (direction*(e+1),))
    return tuple(rotation), tuple(partner), tuple(words)


def zero_path(start, goal, disks, owner, partner, words):
    """Return a shortest path in the current zero graph; None if unreachable."""
    previous = {start: None}
    pending = deque([start])
    while pending and goal not in previous:
        vertex = pending.popleft()
        for x in disks[vertex]:
            if words[x]:
                continue
            adjacent = owner[partner[x]]
            if adjacent not in previous:
                previous[adjacent] = x
                pending.append(adjacent)
    if goal not in previous:
        return None
    path = []
    while goal != start:
        x = previous[goal]
        path.append(x)
        goal = owner[x]
    return tuple(reversed(path))


def eliminate(order, elimination=None, check_bridges=True):
    n = len(order)
    if elimination is None:
        elimination = range(n)
    elif sorted(elimination) != list(range(n)):
        raise ValueError('The elimination order must list every live symbol')
    rotation, partner, words = mirror_bouquet(order)
    verify_flat(rotation, partner, words)
    lengths = []
    for e in elimination:
        disks = list(disk_cycles(rotation))
        owner = {x:i for i, d in enumerate(disks) for x in d}
        choices = []
        for x, word in enumerate(words):
            if word == (e+1,):
                returning = zero_path(owner[partner[x]], owner[x], disks, owner, partner, words)
                assert returning is not None
                choices.append((x, *returning))
        assert len(choices) == 2
        curve = min(choices, key=len)
        lengths.append(len(curve))
        rotation, partner, words, source = sew(rotation, partner, words, curve)
        words = tuple(tuple(x for x in w if abs(x) != e+1) for w in words)
        if check_bridges:
            disks = list(disk_cycles(rotation))
            owner = {x:i for i, disk in enumerate(disks) for x in disk}
            front, back = owner[len(source)+1], owner[len(source)+3]
            bridge = zero_path(front, back, disks, owner, partner, words)
            assert bridge is not None and len(bridge) <= 4
    assert all(not w for w in words)
    return lengths


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--size', type=int)
    parser.add_argument('--seed', type=int, default=631)
    args = parser.parse_args()
    if args.size:
        order = list(range(args.size))
        Random(args.seed).shuffle(order)
        lengths = eliminate(order)
        print('blocks', len(order), 'total macro traversals', sum(lengths),
              'maximum single curve', max(lengths))
    else:
        for order in permutations(range(5)):
            eliminate(order)
        for n in (17, 39):
            order = list(range(n))
            Random(630+n).shuffle(order)
            eliminate(order, list(reversed(range(n))))
        print('Verified every five-block order and both explicit cap sides in all cases.')
