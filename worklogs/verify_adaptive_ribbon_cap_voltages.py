"""Attach cap disks in the current corner ribbon and transport the free words."""

import argparse
from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon
from verify_doubled_order_pair_cancellations import doubled_order
from verify_primitive_cuts_in_the_rim_complement import find_primitive
from verify_primitive_ribbon_fillings import freely_reduce, inverse_word
from verify_reversing_cycle_registrations import compose, cycles, inverse
from verify_root_broken_secondary_rim_pivots import build_root_broken_prism, pivot_free_words


def sew(rotation, partner, voltages, curve):
    """Cap both cut sides. The word on curve is set to one by the caller."""
    signs = tuple(1 if x < j else -1 for x, j in enumerate(partner))
    cut, across, _, sources = cut_normal_ribbon(rotation, partner, signs, [curve])
    first, last = {}, {}
    for s, original in enumerate(sources):
        first.setdefault(original, s)
        last[original] = s
    boundary = list(cut)
    opposite = list(across)
    words = [voltages[s] for s in sources]
    cap_front, cap_back = [], []
    prefix = ()
    for i, dart in enumerate(curve):
        prefix = freely_reduce((*prefix, *voltages[dart]), int.__neg__)
        arrival, departure = partner[dart], curve[(i+1) % len(curve)]
        for a, b, cap in ((arrival, departure, cap_front), (departure, arrival, cap_back)):
            source, target = first[a], last[b]
            assert boundary[source] == target
            outer = len(boundary)
            inner = outer+1
            boundary[source] = outer
            boundary.extend((target, 0))
            opposite.extend((inner, outer))
            words.extend((inverse_word(prefix), prefix))
            cap.append(inner)
    for cap, direction in ((cap_front, -1), (cap_back, 1)):
        for i, dart in enumerate(cap):
            boundary[dart] = cap[(i+direction) % len(cap)]
    return tuple(boundary), tuple(opposite), tuple(words), sources


def euler(rotation, partner):
    return len(list(cycles(rotation))) - len(partner)//2 + len(list(cycles(compose(rotation, partner))))


def verify_flat(rotation, partner, voltages):
    assert all(voltages[x] == inverse_word(voltages[y]) for x, y in enumerate(partner))
    for face in cycles(compose(rotation, partner)):
        word = freely_reduce((v for s in face for v in voltages[s]), int.__neg__)
        assert not word, (face, word)


def check(d, h, order_seed, seed=0, roots=12, paired=False):
    order = None
    if paired:
        assert h == 1
        blocks = list(range(d//2))
        Random(order_seed).shuffle(blocks)
        order = doubled_order(blocks)
    data = build_root_broken_prism(d, h, order_seed, order)
    positive = pivot_free_words(data[0], data[2])
    k, b, p = data[9:12]
    rotation, partner = compose(b, k), compose(inverse(k), p)
    voltages = tuple(positive[x-1] if x > 0 else inverse_word(positive[-x-1])
                     for x in tuple(data[8])*2)
    verify_flat(rotation, partner, voltages)
    chi = euler(rotation, partner)
    rank = len(data[2]) + 2*h
    rng, lengths = Random(seed), []
    for i in range(rank):
        hit = find_primitive(rotation, partner, voltages, rng, roots)
        if hit is None:
            raise ValueError(f'No primitive curve found at rank {rank-i}')
        _, curve, word, pivot = hit
        tail = word[pivot+1:] + word[:pivot]
        substitutions = {word[pivot]: inverse_word(tail), -word[pivot]: tail}
        rotation, partner, expanded, _ = sew(rotation, partner, voltages, curve)
        voltages = tuple(freely_reduce((z for x in w for z in substitutions.get(x, (x,))),
                                       int.__neg__) for w in expanded)
        verify_flat(rotation, partner, voltages)
        chi += 2
        assert euler(rotation, partner) == chi
        lengths.append(len(curve))
    assert all(not w for w in voltages)
    return rank, sum(lengths), max(lengths)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('case', nargs=3, type=int, help='d h order_seed')
    parser.add_argument('--paired', action='store_true')
    parser.add_argument('--seed', type=int, default=0)
    parser.add_argument('--roots', type=int, default=12)
    args = parser.parse_args()
    print(*args.case, *check(*args.case, args.seed, args.roots, args.paired))
