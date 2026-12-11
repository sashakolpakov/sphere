"""Compile a two-face word certificate into actual green disk chords.

Run with Regina on the Python path:
    PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_two_face_portal_word_certificates.py

The compiler takes words on the physical bands in positive disk orientation.
Every accepted input has been checked for surjectivity and normal generation.
Failure of Regina's simplifier to prove normal generation is inconclusive.
"""

from collections import defaultdict
from itertools import permutations

from verify_boundary_image_sphere_criterion import stallings
from verify_dual_portal_cocore_words import actual_dual, evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_multiband_green_paths import ordered_slots
from verify_portal_disk_exchanges import Components, check_group, make_graph, ribbon
from verify_two_tree_sphere_registrations import presentation


def fill_faces(orders, words):
    rows = {}
    letters = {}
    for band, word in words.items():
        start = len(letters)
        rows[band] = list(range(start, start + len(word)))
        letters.update(zip(rows[band], word))
    chords = [[], []]
    for side, order in enumerate(orders):
        stack = []
        for band in order:
            row = rows[band]
            for p in reversed(row) if side else row:
                # Signs all reverse in the negative disk, so the same inverse
                # test works after reversing the order in each row.
                if stack and letters[p] == -letters[stack[-1]]:
                    chords[side].append((stack.pop(), p))
                else:
                    stack.append(p)
        if stack:
            raise ValueError(f"face {side} fails its literal free-word equation")
    return rows, chords


def partition_curves(rows, chords):
    circle = Components(p for row in rows.values() for p in row)
    for side in chords:
        for p, q in side:
            circle.join(p, q)
    return {p: circle.root(p) for row in rows.values() for p in row}


def complement(orders, rows, chords):
    owner, rotation = ribbon(orders, rows, chords)
    surface = Components(rotation)
    for b, row in rows.items():
        for j in range(len(row) + 1):
            surface.join(owner[0, b, j], owner[1, b, j])
    regions = {surface.root(v) for v in rotation}
    return owner, surface, regions


def compile_certificate(outer, words):
    """Return selected rows, chords, cost, and the number of discarded curves."""
    h = len(outer)
    natural = tuple(range(1, h + 1))
    if h < 1 or tuple(sorted(outer)) != natural or set(words) != set(range(2 * h + 1)):
        raise ValueError("expected a nonempty permutation and one word for each band")
    full_rose = ((0,) * (2 * h),)
    if stallings(h, words.values()) != full_rose:
        raise ValueError("band words do not generate the full based free group")
    red_quotient = presentation(h, (words[2 * i - 1] for i in natural))
    red_quotient.simplify()
    if red_quotient.countGenerators():
        raise ValueError("normal generation by the active words was not certified")

    order = ordered_slots(natural, outer)
    rows, chords = fill_faces(order, words)
    circles = partition_curves(rows, chords)
    owner, surface, regions = complement(order, rows, chords)
    ends = {}
    price = defaultdict(int)
    for b, row in rows.items():
        for j, p in enumerate(row):
            e = circles[p]
            pair = frozenset(surface.root(owner[0, b, lane]) for lane in (j, j + 1))
            assert ends.setdefault(e, pair) == pair
            price[e] += 1 + b % 2
    assert len(ends) - len(regions) + 1 == h

    # Discard a maximum-weight spanning tree to retain a least-cost cotree.
    tree = Components(regions)
    retain = set()
    for e in sorted(ends, key=price.__getitem__, reverse=True):
        sides = tuple(ends[e])
        if len(sides) == 1 or not tree.join(*sides):
            retain.add(e)
    assert len(retain) == h and len({tree.root(v) for v in regions}) == 1
    keep_rows = {b: [p for p in row if circles[p] in retain] for b, row in rows.items()}
    keep_chords = [[(p, q) for p, q in side if circles[p] in retain] for side in chords]
    assert len(complement(order, keep_rows, keep_chords)[2]) == 1
    # The physical cuff trace must give the two distinct sides of every green
    # circle plus the one original rim. The native red group uses these arcs.
    make_graph(natural, outer, keep_rows, keep_chords)
    check_group(natural, keep_rows, keep_chords)
    cost = sum((1 + b % 2) * len(row) for b, row in keep_rows.items())
    assert cost == sum(price[e] for e in retain)
    input_cost = sum((1 + b % 2) * len(word) for b, word in words.items())
    assert input_cost == sum(price.values()) and cost <= input_cost
    return keep_rows, keep_chords, cost, len(ends) - h


def dynamic_certificate(outer):
    active, neutral = actual_dual(outer)
    words = {2 * i - 1: inverse(word) for i, word in active.items()}
    words.update({2 * i: word for i, word in neutral.items()})
    return words


def endpoint_certificate(outer):
    # Independently specify the filtered words in the residual product basis.
    h = len(outer)
    pos = {x: j for j, x in enumerate(outer)}
    active = {}
    for i in range(1, h + 1):
        later = inverse((i + 1,)) if i < h else ()
        before = [pos[j] < pos[i] for j in range(i + 1, h + 1)]
        assert not any(before) or all(before)
        active[i] = multiply((i,), later) if any(before) else multiply(later, (i,))
    words = {2 * i - 1: inverse(word) for i, word in active.items()}
    words[0] = evaluate(tuple(reversed(outer[pos[1] :])), active)
    words[2 * h] = ()
    for i in range(1, h):
        lo, hi = sorted((pos[i], pos[i + 1]))
        interior = tuple(x for x in reversed(outer[lo + 1 : hi]) if x > i + 1)
        letters = inverse(interior) if pos[i] < pos[i + 1] else (*interior, i + 1)
        words[2 * i] = evaluate(letters, active)
    return words


def main():
    cases = proper_prunings = 0
    for h in range(1, 7):
        for outer in permutations(range(1, h + 1)):
            words = dynamic_certificate(outer)
            _, _, paid, pruned = compile_certificate(outer, words)
            proper_prunings += pruned > 0
            if h <= 4:
                padded = dict(words)
                padded[0] = (*padded[0], 1, -1, 1, -1)
                _, _, padded_cost, padded_pruned = compile_certificate(outer, padded)
                assert padded_pruned > 0 and padded_cost <= paid + 4
            cases += 1
    print(f"{cases} dynamic fillings, {proper_prunings} with redundant curve components")
    for h in (16, 32, 64):
        outer = (*range(1, h + 1, 2), *range(h, 0, -2))
        _, _, paid, pruned = compile_certificate(outer, endpoint_certificate(outer))
        assert paid <= 6 * h
        print(f"h={h}: {h} green curves, physical cost {paid}, {pruned} omitted")


if __name__ == "__main__":
    main()
