"""Check the region criterion against the signed surface presentation.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_paired_block_region_graphs.py
"""

import argparse
from collections import Counter
from functools import lru_cache
from itertools import permutations

from verify_block_parity_surfaces import successor
from verify_telescopic_sphere_subgroups import cycles, disk_group, return_curves


@lru_cache(None)
def perfect(order):
    if not order:
        return ((),)
    return tuple(
        ((order[0], order[j]),) + inside + outside
        for j in range(1, len(order), 2)
        for inside in perfect(order[1:j])
        for outside in perfect(order[j + 1 :])
    )


def near_perfect(order):
    return [
        matching
        for j in range(len(order))
        for matching in perfect(order[:j] + order[j + 1 :])
    ]


def regions(order, matching):
    """Region just before each slot, recorded by the chords separating it from the origin."""
    index = {x: i for i, x in enumerate(order)}
    masks = [0] * len(order)
    for i, (a, b) in enumerate(matching):
        lo, hi = sorted((index[a], index[b]))
        for j in range(lo + 1, hi + 1):
            masks[order[j]] |= 1 << i
    return masks


def noncrossing(order, matching):
    index = {x: i for i, x in enumerate(order)}
    intervals = [sorted((index[a], index[b])) for a, b in matching]
    return all(
        not (a < c < b < e or c < a < e < b)
        for i, (a, b) in enumerate(intervals)
        for c, e in intervals[i + 1 :]
    )


def graph_components(vertices, edges):
    parent = {x: x for x in vertices}

    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for a, b in edges:
        parent[root(a)] = root(b)
    return len({root(x) for x in parent})


def matrix_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            bit = row.bit_length()
            if bit not in pivots:
                pivots[bit] = row
                break
            row ^= pivots[bit]
    return len(pivots)


def boundary_arc(face, first, last):
    """The path between edge midpoints after moving every midpoint to its arrow tail."""
    start = next(i for i, e in enumerate(face) if abs(e) == first)
    walk = face[start:] + face[:start]
    end = next(i for i, e in enumerate(walk) if abs(e) == last)
    return (
        list(walk[:1] if walk[0] > 0 else ())
        + list(walk[1:end])
        + list(walk[end : end + 1] if walk[end] < 0 else ())
    )


def presentation_input(a, b):
    def expand(order):
        sites = [x for i in order for x in ((0,) if i == 0 else (2 * i - 1, 2 * i))]
        return successor(sites)

    r, g = expand(a), expand(b)
    R, G, positive, *negative = return_curves(r, g)
    old = [R + R, G + G, positive, *negative]

    def repair_word(pair, offset):
        x, y = (offset + 1 + 2 * i for i in pair)
        second = next(
            face for face in negative if x in map(abs, face) and y in map(abs, face)
        )
        return boundary_arc(positive, x, y) + boundary_arc(second, y, x)

    return r, g, old, repair_word


def check_presentation(data, p, q, connected):
    r, g, old, word = data
    words = old + [word(pair, 0) for pair in p] + [word(pair, len(r)) for pair in q]
    group = disk_group(r, g, words)
    homology = group.abelianisation()
    mod_two_rank = homology.rank() + sum(
        int(str(homology.invariantFactor(i))) % 2 == 0
        for i in range(homology.countInvariantFactors())
    )
    assert (mod_two_rank == 1) == connected
    if connected:
        group.simplify()
        assert group.countGenerators() == 1 and str(homology) == "Z_2"


def check_partial(data, p, q, neg):
    # With no old square relations, the lemma predicts C2 * F_(components-1).
    r, g, old, word = data
    chosen = [word(pair, 0) for pair in p] + [word(pair, len(r)) for pair in q]
    homology = disk_group(r, g, old[2:] + chosen).abelianisation()
    edges = [(neg[i], neg[j]) for i, j in q]
    assert homology.rank() == graph_components(set(neg), edges) - 1
    assert (
        homology.countInvariantFactors() == 1
        and str(homology.invariantFactor(0)) == "2"
    )


def inspect(d):
    # Fix the full negative face gamma=(0,...,d-1).  A=B gamma.
    gamma = tuple(range(d))
    matchings = near_perfect(gamma)
    h = (d - 1) // 2
    good = inputs = orders = max_gap = max_group_surplus = 0
    for tail in permutations(gamma[1:]):
        a = (0, *tail)
        ar = successor(a)
        borbits = cycles(tuple(ar[(i - 1) % d] for i in gamma))
        if len(borbits) != 1:
            continue
        orders += 1
        b = borbits[0]
        data = presentation_input(a, b) if d <= 5 else None
        first = [p for p in matchings if noncrossing(a, p)]
        second = [p for p in matchings if noncrossing(b, p)]
        found = False
        for p in first:
            neg = regions(gamma, p)
            pos = regions(a, p)
            for q in second:
                edges = [(neg[i], neg[j]) for i, j in q]
                parts = graph_components(set(neg), edges)
                rows = [x ^ y for x, y in edges]
                assert matrix_rank(rows) == h + 1 - parts
                if data:
                    check_presentation(data, p, q, parts == 1)
                    check_partial(data, p, q, neg)
                    check_partial(data, p, q[:-1], neg)
                if parts != 1:
                    continue
                found = True
                good += 1
                gap_pairs = list(zip(pos, regions(b, q)))
                gap = max(Counter(gap_pairs).values())
                max_gap = max(max_gap, gap)
                components = graph_components(
                    {(0, x) for x, y in gap_pairs} | {(1, y) for x, y in gap_pairs},
                    [((0, x), (1, y)) for x, y in gap_pairs],
                )
                max_group_surplus = max(max_group_surplus, components - 1)
        inputs += found
    return orders, inputs, good, max_gap, max_group_surplus


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-slots", type=int, choices=(3, 5, 7, 9), default=7)
    for d in range(3, parser.parse_args().max_slots + 1, 2):
        orders, fillable, certificates, gap, surplus = inspect(d)
        print(
            f"{d} slots, {fillable}/{orders} orders, {certificates} region trees, largest common gap {gap}, positive incidence cycle rank {surplus}"
        )
