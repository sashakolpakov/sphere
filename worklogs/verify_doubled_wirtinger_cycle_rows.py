"""Check both donor Euler counts and all face rows of the doubled chart."""

import argparse
from collections import Counter
from itertools import permutations
from math import comb


def cycles(perm):
    unseen = set(perm)
    while unseen:
        start = next(iter(unseen))
        current = start
        result = []
        while current in unseen:
            result.append(current)
            unseen.remove(current)
            current = perm[current]
        assert current == start
        yield result


def next_in(orders):
    return {
        item: row[(i + 1) % len(row)]
        for row in orders
        for i, item in enumerate(row)
    }


def invert(perm):
    return {target: source for source, target in perm.items()}


def necklace(row):
    return min(tuple(row[i:] + row[:i]) for i in range(len(row)))


def noncrossing(rotation, circle):
    inv = invert(rotation)
    complement = {i: circle[inv[i]] for i in circle}
    return len(list(cycles(rotation))) + len(list(cycles(complement))) == len(circle) + 1


def native_ports(words, at, succ, red_reversal, blue_reversal, transport):
    def positive(corner):
        return corner[1] % 2 == 0

    # One red and one blue half-edge per occurrence. A positive occurrence
    # turns from red to its own blue immediately. An outgoing negative corner
    # turns into the following blue exactly if that next occurrence is negative.
    h = {
        corner: corner if positive(corner) else following
        for corner, following in succ.items()
        if positive(corner) or not positive(following)
    }
    hi = invert(h)
    marks = set(h)
    blue_starts = set(hi)
    assert len(marks) == len(blue_starts) == 12 * len(transport)
    sigma = invert(next_in([[p for p in row if p in marks] for row in at.values()]))
    red_faces = {}
    blue_faces = {}
    for end, start in h.items():
        nr = red_reversal[succ[end]]
        while nr not in marks:
            nr = red_reversal[succ[nr]]
        red_faces[end] = nr
        nb = succ[blue_reversal[start]]
        while nb not in blue_starts:
            nb = succ[blue_reversal[nb]]
        blue_faces[end] = hi[nb]
    for e, target in transport.items():
        directly_read = blue_faces[(('row', e, '+'), 2)]
        name = words[directly_read[0]][directly_read[1]]
        assert name == ('t', target, '+')

    vertices = len(at)
    for face_map in (red_faces, blue_faces):
        other = {p: face_map[sigma[p]] for p in marks}
        assert vertices + len(list(cycles(face_map))) + len(list(cycles(other))) == len(marks) + 2
    # Coordinates intrinsic to the fixed red template.
    chart_id = {corner: (name, i) for name, row in at.items() for i, corner in enumerate(row)}
    return {chart_id[p]: (chart_id[sigma[p]], chart_id[red_faces[p]]) for p in marks}


def marked_chart(red, transport, circle):
    red_blocks = list(cycles(red))
    label = {e: j for j, block in enumerate(red_blocks) for e in block}
    before = invert(transport)
    words = {}
    root = ('o',)
    at = {root: []}
    for e in range(len(circle)):
        for layer in ('+', '-'):
            old = before[e]
            main = ('row', e, layer)
            previous = ('row', old, layer)
            pin = ('pin', e, layer)
            tip = ('t', e, layer)
            hub = ('z', label[e])
            words[main] = [tip, root, hub, ('t', transport[e], layer), root, hub]
            words[pin] = [tip, root]
            root_marks = [(main, 1), (pin, 1), (previous, 4)]
            tip_marks = [(previous, 3), (pin, 0), (main, 0)]
            hub_marks = [(main, 2), (main, 5)]
            if layer == '-':
                root_marks.reverse()
                tip_marks.reverse()
                hub_marks.reverse()
            at[root].extend(root_marks)
            at[tip] = tip_marks
            at.setdefault(hub, []).extend(hub_marks)
    for j in range(len(red_blocks)):
        at['z', j].reverse()

    # A corner contributes its outgoing dart to one colour and its preceding
    # incoming dart to the other. In a colour's own coordinates both rotations
    # advance by a single occurrence, and reversal follows the polygon side.
    succ = next_in(at.values())
    reversals = []
    for colour in (0, 1):
        reversal = {}
        for word, vertices in words.items():
            for i in range(colour, len(vertices), 2):
                a, b = (word, i), (word, (i + 1) % len(vertices))
                reversal[a], reversal[b] = b, a
        reversals.append(reversal)
        faces = {corner: succ[reversal[corner]] for corner in succ}
        assert len(at) - len(reversal) // 2 + len(list(cycles(faces))) == 2

    # The original oriented polygons supply half the sides. The other side
    # enters on an outgoing dart, turns to the next occurrence's incoming
    # dart, then traverses its preceding polygon side in reverse.
    turn = {}
    switch = {}
    for corner, (other, j) in succ.items():
        word, i = corner
        turn[corner] = (other, (j - 1) % len(words[other]))
        name = words[word][i]
        if i % 2 == j % 2 and name[0] == 'z':
            switch[corner] = (name[1], 1 if i % 2 else -1)
    actual = Counter()
    for face in cycles(turn):
        row = [switch[p] for p in face if p in switch]
        if row:
            actual[necklace(row)] += 1

    rinv = invert(red)
    other_return = {e: before[circle[rinv[e]]] for e in circle}
    required = Counter()
    for rotation, sign in ((transport, 1), (other_return, -1)):
        for orbit in cycles(rotation):
            required[necklace([(label[e], sign) for e in orbit])] += 1
    assert actual == required
    return native_ports(words, at, succ, reversals[1], reversals[0], transport)


def run(max_edges):
    valid = 0
    for size in range(1, max_edges + 1):
        indices = tuple(range(size))
        circle = {i: (i + 1) % size for i in indices}
        all_perms = [dict(zip(indices, p)) for p in permutations(indices)]
        rotations = [p for p in all_perms if noncrossing(p, circle)]
        for red in rotations:
            template = None
            for transport in all_perms:
                blue = {transport[i]: transport[red[i]] for i in indices}
                if noncrossing(blue, circle):
                    observed = marked_chart(red, transport, circle)
                    if template is None:
                        template = observed
                    else:
                        assert template == observed
                    valid += 1
    print(f"Verified both planar rotations, all residual words and the fixed native decoder on {valid} charts.")


def weighted_pairings(max_pairs):
    total = 0
    for pairs in range(1, max_pairs + 1):
        blocks = []
        gap_slots = []
        slot = 0
        for i in range(2 * pairs):
            width = 2 + i % 2
            block = list(range(slot, slot + width))
            blocks.append(block)
            # Within a rich block the order in the gap is B,C, whereas
            # its order on the original circle is A,C,B.
            gap_slots.append(block[1:][::-1])
            slot += width
        red = next_in(blocks)
        circle = {i: (i + 1) % slot for i in range(slot)}
        index_circle = {i: (i + 1) % len(blocks) for i in range(len(blocks))}
        owner = {x: i for i, block in enumerate(blocks) for x in block}
        red_inverse = invert(red)
        complement = {e: circle[red_inverse[e]] for e in circle}
        complement_inverse = invert(complement)
        successes = 0
        for partners in permutations(range(1, len(blocks), 2)):
            h = {}
            for i, j in zip(range(0, len(blocks), 2), partners):
                h[i] = j
                h[j] = i
            tour = []
            for i, block in enumerate(blocks):
                tour.append(block[0])
                tour.extend(gap_slots[h[i]])
            transport = next_in([tour])
            gap_step = {e: complement_inverse[transport[e]] for e in circle}
            gap_words = Counter(necklace([owner[e] for e in row]) for row in cycles(gap_step))
            expected = Counter(necklace([i] + [h[i]] * len(gap_slots[h[i]])) for i in h)
            assert gap_words == expected
            blue = {transport[e]: transport[red[e]] for e in circle}
            good = noncrossing(blue, circle)
            assert good == noncrossing(h, index_circle)
            successes += good
            total += 1
        assert successes == comb(2 * pairs, pairs) // (pairs + 1)
    print(f"Verified the signed gap words and exact Catalan test on {total} weighted pairings.")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-edges', type=int, default=5)
    parser.add_argument('--weighted-pairs', type=int, default=6)
    args = parser.parse_args()
    run(args.max_edges)
    weighted_pairings(args.weighted_pairs)
