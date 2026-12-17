"""Check the fixed dart word between corresponding spokes after a mirror pivot."""

import argparse
from itertools import permutations
from random import Random

from cut_registered_corner_ribbon import disk_cycles
from verify_adaptive_ribbon_cap_voltages import sew
from verify_zero_path_pivots_in_the_mirror_bouquet import mirror_bouquet, zero_path


def check(order, elimination, rng):
    rotation, partner, words = mirror_bouquet(order)
    for letter in elimination:
        disks = list(disk_cycles(rotation))
        owner = {x: i for i, disk in enumerate(disks) for x in disk}
        live = [x for x, word in enumerate(words) if word and abs(word[0]) == letter+1]
        dart = rng.choice(live)
        route = zero_path(owner[partner[dart]], owner[dart], disks, owner, partner, words)
        assert route is not None
        rotation, partner, words, sources = sew(rotation, partner, words, (dart, *route))
        words = tuple(tuple(x for x in w if abs(x) != letter+1) for w in words)
        previous = [None]*len(rotation)
        for x, nxt in enumerate(rotation):
            previous[nxt] = x
        front, back = len(sources)+1, len(sources)+3
        current = front
        for _ in range(3):
            current = previous[previous[partner[current]]]
        assert partner[current] == back


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--through', type=int, default=5)
    args = parser.parse_args()
    rng = Random(944)
    count = 0
    for n in range(1, args.through+1):
        for order in permutations(range(n)):
            for elimination in (order, tuple(reversed(order)), rng.sample(range(n), n)):
                check(order, elimination, rng)
                count += n
    print('Verified the ten-dart cap handshake after', count, 'single-letter cuts.')
