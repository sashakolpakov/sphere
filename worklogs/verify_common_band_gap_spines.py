"""Price two face trees meeting a common physical gap on each band."""

from collections import Counter, defaultdict
from itertools import pairwise, permutations, product
from math import prod
from random import Random

import networkx as nx
from verify_multiband_green_paths import disk_regions, ordered_slots
from verify_single_use_donor_prefixes import donor_words
from verify_two_face_portal_word_certificates import (
    compile_certificate,
    dynamic_certificate,
    fill_faces,
)


def seam_data(orders, rows, chords):
    owner = {p: b for b, row in rows.items() for p in row}
    intervals = defaultdict(list)
    seams = []
    mandatory = 0
    for side, order in enumerate(orders):
        assert len(order) >= 3 and len(set(order)) == len(order)
        after = dict(zip(order, order[1:] + order[:1], strict=True))
        widths = Counter()
        for p, q in chords[side]:
            b, c = owner[p], owner[q]
            assert b != c
            if after[b] == c:
                widths[b] += 1
            elif after[c] == b:
                widths[c] += 1
            else:
                mandatory += 1
        for i, b in enumerate(order):
            before, after_width = widths[order[i - 1]], widths[b]
            lo, hi = before, len(rows[b]) - after_width
            assert lo <= hi
            if side:
                lo, hi = len(rows[b]) - hi, len(rows[b]) - lo
            intervals[b].append((lo, hi))
            if after_width:
                seams.append((side, b, after[b], after_width))
    distance = sum(
        max(0, max(lo for lo, _ in pair) - min(hi for _, hi in pair))
        for pair in intervals.values()
    )
    return mandatory, seams, distance


def seam_cost(rows, mandatory, seams, gaps):
    cost = mandatory
    for side, b, c, width in seams:
        left, right = gaps[b], gaps[c]
        if side:
            left, right = len(rows[b]) - left, len(rows[c]) - right
        cost += max(0, left - (len(rows[b]) - width), width - right)
    return cost


def face_paths(orders, rows, chords):
    paths = []
    for side, order in enumerate(orders):
        regions = disk_regions(order, rows, chords[side], side)
        paths.append(
            {
                b: [
                    sum(1 << i for i in regions[b, j][1])
                    for j in range(len(rows[b]) + 1)
                ]
                for b in order
            }
        )
    return paths


def literal_cost(paths, gaps):
    cost = 0
    for face in paths:
        anchor = next(iter(gaps))
        root = face[anchor][gaps[anchor]]
        used = 0
        for b, k in gaps.items():
            used |= face[b][k] ^ root
        cost += used.bit_count()
    return cost


def gap_edge(path, k):
    return (path[k] ^ path[k + 1]).bit_length() - 1


def add_face_tree(network, side, face, root, infinity):
    adjacency = defaultdict(set)
    projections = {}
    forced = 0
    for b, path in face.items():
        nearest = min(range(len(path)), key=lambda j: (root ^ path[j]).bit_count())
        projections[b] = nearest
        forced |= root ^ path[nearest]
        for u, v in pairwise(path):
            adjacency[u].add(v)
            adjacency[v].add(u)
    pending = [(root, None)]
    seen = {root}
    while pending:
        u, parent = pending.pop()
        for v in adjacency[u] - seen:
            seen.add(v)
            bit = u ^ v
            assert bit.bit_count() == 1
            node = (side, bit.bit_length() - 1)
            pending.append((v, node))
            if side == 0:
                network.add_edge("s", node, capacity=1)
                if bit & forced:
                    network.add_edge(node, "t", capacity=infinity)
                if parent is not None:
                    network.add_edge(parent, node, capacity=infinity)
            else:
                network.add_edge(node, "t", capacity=1)
                if bit & forced:
                    network.add_edge("s", node, capacity=infinity)
                if parent is not None:
                    network.add_edge(node, parent, capacity=infinity)
    return projections


def optimize(paths, rows, chords):
    anchor = min(rows, key=lambda b: len(rows[b]))
    infinity = 1 + sum(map(len, chords))
    best = infinity
    for gap in range(len(rows[anchor]) + 1):
        network = nx.DiGraph()
        network.add_nodes_from(("s", "t"))
        near = [
            add_face_tree(network, s, face, face[anchor][gap], infinity)
            for s, face in enumerate(paths)
        ]
        for b in rows:
            lo, hi = sorted((near[0][b], near[1][b]))
            for k in range(lo, hi):
                network.add_edge(
                    (0, gap_edge(paths[0][b], k)),
                    (1, gap_edge(paths[1][b], k)),
                    capacity=infinity,
                )
        best = min(best, nx.minimum_cut_value(network, "s", "t"))
    return best


def check(orders, rows, chords, rng):
    mandatory, seams, distance = seam_data(orders, rows, chords)
    paths = face_paths(orders, rows, chords)
    optimum = optimize(paths, rows, chords)
    assert 2 * mandatory + distance <= 2 * optimum <= 2 * (mandatory + distance)
    ranges = [range(len(x) + 1) for x in rows.values()]
    exhaustive = prod(map(len, ranges)) <= 5000
    candidates = (
        product(*ranges)
        if exhaustive
        else (tuple(rng.choice(r) for r in ranges) for _ in range(64))
    )
    best, count = None, 0
    for candidate in candidates:
        gaps = dict(zip(rows, candidate, strict=True))
        cost = literal_cost(paths, gaps)
        assert cost == seam_cost(rows, mandatory, seams, gaps)
        best = cost if best is None else min(best, cost)
        count += 1
    assert optimum <= best and (not exhaustive or optimum == best)
    return count, int(exhaustive)


def main():
    rng = Random(42)
    cases = vectors = exhaustive = 0

    def audit(outer, words, pruned=False):
        nonlocal cases, vectors, exhaustive
        orders = ordered_slots(tuple(range(1, len(outer) + 1)), outer)
        if pruned:
            rows, chords, _, _ = compile_certificate(outer, words)
        else:
            rows, chords = fill_faces(orders, words)
        for pin_corner in (False, True):
            orders_here = [order.copy() for order in orders]
            rows_here = dict(rows)
            if pin_corner:
                rows_here[-1] = []
                for order in orders_here:
                    order.insert(rng.randrange(len(order)), -1)
            checked, complete = check(orders_here, rows_here, chords, rng)
            cases += 1
            vectors += checked
            exhaustive += complete

    for h in range(1, 6):
        for outer in permutations(range(1, h + 1)):
            audit(outer, dynamic_certificate(outer))
    for n in range(1, 4):
        for p in permutations(range(n)):
            outer, words, _, _ = donor_words(n, p)
            for pruned in (False, True):
                audit(tuple(j + 1 for j in outer), words, pruned)
    print(
        f"{cases} diagrams, {vectors} common-gap vectors, "
        f"{exhaustive} exhaustive minimum-cut comparisons"
    )


if __name__ == "__main__":
    main()
