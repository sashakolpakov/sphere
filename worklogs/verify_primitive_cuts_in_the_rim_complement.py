"""Fill the actual free return group along primitive circuits in the uncut sectors."""

import argparse
from collections import Counter, deque
from itertools import permutations
from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon
from verify_primitive_ribbon_fillings import assemble, freely_reduce, inverse_word
from verify_reversing_cycle_registrations import compose, cycles, inverse, triangulation
from verify_root_broken_secondary_rim_pivots import build_root_broken_prism, pivot_free_words
from regina import engine as regina


def tree_cycle(dart, partner, vertex, parent, depth):
    left, right = [], []
    u, v = vertex[dart], vertex[partner[dart]]
    while u != v:
        if depth[u] >= depth[v]:
            step = parent[u]
            left.append(step)
            u = vertex[step]
        else:
            step = parent[v]
            right.append(partner[step])
            v = vertex[step]
    return tuple(reversed(left)) + (dart,) + tuple(right)


def find_primitive(rotation, partner, voltages, rng, roots):
    disks = list(cycles(rotation))
    vertex = {s: i for i, disk in enumerate(disks) for s in disk}
    starts = sorted(range(len(disks)), key=lambda i: -len(disks[i]))[:roots//2]
    starts += rng.sample(range(len(disks)), min(roots, len(disks)))
    best = None
    for start in starts:
        parent, depth = {start: None}, {start: 0}
        pending, tree = deque([start]), set()
        while pending:
            u = pending.popleft()
            disk = disks[u]
            begin = rng.randrange(len(disk))
            for dart in disk[begin:]+disk[:begin]:
                v = vertex[partner[dart]]
                if v not in parent:
                    parent[v] = dart
                    depth[v] = depth[u]+1
                    pending.append(v)
                    tree.update((dart, partner[dart]))
        for u in parent:
            for dart in disks[u]:
                if dart in tree or dart > partner[dart]:
                    continue
                curve = tree_cycle(dart, partner, vertex, parent, depth)
                if best and len(curve) >= best[0]+1:
                    continue
                word = freely_reduce((x for s in curve for x in voltages[s]),
                                     int.__neg__, cyclic=True)
                count = Counter(map(abs, word))
                pivot = next((i for i, x in enumerate(word) if count[abs(x)] == 1), None)
                if pivot is None:
                    continue
                score = len(curve) + min(1, 0.015*len(word)) + rng.random()*0.3
                if best is None or score < best[0]:
                    best = score, curve, word, pivot
    return best


def fill(data, seed=0, roots=12):
    rho, triples = data[0], data[2]
    labels = tuple(data[8])*2
    k, b, p = data[9:12]
    rotation, original_partner = compose(b, k), compose(inverse(k), p)
    partner = original_partner
    provenance = tuple(range(len(partner)))
    positive = pivot_free_words(rho, triples)
    image = {i: positive[i-1] if i > 0 else inverse_word(positive[-i-1])
             for i in set(labels)}
    rank = max(abs(x) for w in positive for x in w)
    rng = Random(seed)
    curves = []
    for _ in range(rank):
        voltages = tuple(image[labels[i]] for i in provenance)
        found = find_primitive(rotation, partner, voltages, rng, roots)
        if found is None:
            break
        _, curve, word, idx = found
        old_curve = freely_reduce((provenance[s] for s in curve),
                                   original_partner.__getitem__, cyclic=True)
        assert old_curve
        curves.append(old_curve)
        rotation, partner, _, provenance = cut_normal_ribbon(
            rotation, partner, tuple(labels[s] for s in provenance), [curve], provenance
        )
        tail = word[idx+1:] + word[:idx]
        replacements = {word[idx]: inverse_word(tail), -word[idx]: tail}
        image = {
            name: freely_reduce((x for z in w for x in replacements.get(z, (z,))), int.__neg__)
            for name, w in image.items()
        }
    if len(curves) == rank:
        assert all(not w for w in image.values())
    return curves, rank


def check(data, tries, roots, native):
    best = 0
    for seed in range(tries):
        curves, rank = fill(data, seed, roots)
        best = max(best, len(curves))
        if len(curves) != rank:
            continue
        k, b, p = assemble(*data[9:12], curves)
        if native:
            tri = triangulation((tuple(range(len(k))), k, b, p))
            assert tri.isConnected() and tri.isOrientable() and tri.isClosed() and tri.isValid()
            group = regina.GroupPresentation(tri.fundamentalGroup())
            group.simplify()
            assert group.countGenerators() == 0
        return rank, sum(map(len, curves)), 2*len(k), seed
    raise AssertionError(f'Found {best} of {rank} primitive pivots in {tries} searches')


def one_bank_orders(k):
    for tail in permutations(range(1, k)):
        order = (0, *tail)
        if any(tuple((order[(j+i) % k]-order[i]) % k for j in range(k)) < order
               for i in range(1, k)):
            continue
        back = inverse(order)
        product = tuple((back[(j+1) % k]+1) % k for j in order)
        if len(list(cycles(product))) == 1:
            yield order


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('case', nargs='*', type=int, help='d h order_seed')
    parser.add_argument('--exhaust', type=int, help='enumerate all rooted-rotation classes at odd size k')
    parser.add_argument('--tries', type=int, default=6)
    parser.add_argument('--roots', type=int, default=12)
    parser.add_argument('--table-only', action='store_true')
    args = parser.parse_args()
    if args.exhaust:
        k = args.exhaust
        assert k >= 3 and k % 2
        records = [check(build_root_broken_prism(k, 1, 0, order), args.tries,
                         args.roots, not args.table_only) for order in one_bank_orders(k)]
        print(k, len(records), min(r[1] for r in records), max(r[1] for r in records),
              max(r[3] for r in records), flush=True)
    else:
        cases = [args.case] if args.case else [(5,1,22), (7,1,22), (11,1,12), (5,3,22)]
        for row in cases:
            print(*row, *check(build_root_broken_prism(*row), args.tries, args.roots,
                               not args.table_only), flush=True)


if __name__ == '__main__':
    main()
