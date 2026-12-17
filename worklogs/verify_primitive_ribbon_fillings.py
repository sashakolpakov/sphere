"""Find disjoint primitive relators and assemble their literal tetrahedron table."""

import argparse
from collections import Counter, defaultdict, deque
from random import Random

from regina import engine as regina
from verify_full_wreath_native_doubling import compose, cycles, inverse, triangulation
from verify_root_broken_secondary_rim_pivots import build_root_broken_prism


def freely_reduce(word, opposite, cyclic=False):
    stack = []
    for letter in word:
        if stack and stack[-1] == opposite(letter):
            stack.pop()
        else:
            stack.append(letter)
    left, right = 0, len(stack)
    while cyclic and left < right and stack[left] == opposite(stack[right-1]):
        left += 1
        right -= 1
    return tuple(stack[left:right])


def inverse_word(word):
    return tuple(-x for x in reversed(word))


def free_coordinates(number, words):
    group = regina.GroupPresentation(number)
    for word in words:
        relator = regina.GroupExpression()
        for x in word:
            relator.addTermLast(abs(x)-1, 1 if x > 0 else -1)
        group.addRelation(relator)
    change = group.simplify()
    assert group.countRelations() == 0
    images = {}
    for i in range(number):
        image = change.evaluate(i) if change else regina.GroupExpression(i, 1)
        letters = tuple(
            (term.generator+1) * (1 if term.exponent > 0 else -1)
            for term in image.terms() for _ in range(abs(term.exponent))
        )
        images[i+1] = letters
        images[-i-1] = inverse_word(letters)
    return group.countGenerators(), images


def seeded_tree(faces, partner, rng):
    owner = {s: j for j, face in enumerate(faces) for s in face}
    root = max(range(len(faces)), key=lambda j: len(faces[j]))
    pending = deque([root])
    visited = {root}
    tree = set()
    while pending:
        face = list(faces[pending.popleft()])
        rng.shuffle(face)
        for dart in face:
            adjacent = owner[partner[dart]]
            if adjacent not in visited:
                visited.add(adjacent)
                pending.append(adjacent)
                tree.update((dart, partner[dart]))
    component = {s for j in visited for s in faces[j]}
    return component, tree


def contour_order(rotation, partner, active, start):
    order = []
    dart = start
    while not order or dart != start:
        order.append(dart)
        dart = rotation[partner[dart] if dart in active else dart]
    return order


def primitive_cuts(rotation, partner, faces, labels, rank, images, seed):
    rng = Random(seed)
    component, active = seeded_tree(faces, partner, rng)
    start = next(iter(component))
    curves = []
    for _ in range(rank):
        order = contour_order(rotation, partner, active, start)
        assert len(order) == len(component)
        position = {s: j for j, s in enumerate(order)}
        walk, offsets = [], [0]
        for s in order:
            if s in active:
                walk.append(s)
            offsets.append(len(walk))
        best = None
        for i, dart in enumerate(order):
            mate = partner[dart]
            j = position[mate]
            if dart in active or j < i:
                continue
            left, right = offsets[i], offsets[j]
            sides = ([mate]+walk[left:right], [dart]+walk[right:]+walk[:left])
            for side in sides:
                curve = freely_reduce(side, partner.__getitem__, cyclic=True)
                word = freely_reduce(
                    (x for s in curve for x in images[labels[s]]), int.__neg__, cyclic=True
                )
                counts = Counter(map(abs, word))
                pivot = next((j for j, x in enumerate(word) if counts[abs(x)] == 1), None)
                if pivot is None:
                    continue
                crossing = [s for s in order[i+1:j] if s not in active
                            and not i < position[partner[s]] < j]
                if not crossing:
                    continue
                score = len(curve) + rng.random() * (2+seed%6) + min(len(word), 20)*1.5
                if best is None or score < best[0]:
                    best = score, dart, curve, word, pivot, crossing
        if best is None:
            break
        _, dart, curve, word, pivot, crossing = best
        second = rng.choice(crossing)
        active.update((dart, partner[dart], second, partner[second]))
        curves.append(curve)

        letter = word[pivot]
        tail = word[pivot+1:] + word[:pivot]
        replacement = {letter: inverse_word(tail), -letter: tail}
        images = {
            name: freely_reduce(
                (s for x in w for s in replacement.get(x, (x,))), int.__neg__
            ) for name, w in images.items()
        }
    return curves


def assemble(rotation, ordinary, reversal, curves):
    face_step = compose(ordinary, rotation)
    partner = compose(inverse(rotation), reversal)
    faces = list(cycles(face_step))
    owner = {s: (j, i) for j, face in enumerate(faces) for i, s in enumerate(face)}
    uses = defaultdict(list)
    for i, curve in enumerate(curves):
        for j, s in enumerate(curve):
            uses[min(s, partner[s])].append((i, j, s))
    new_rotation, new_ordinary, new_reversal = map(list, (rotation, ordinary, reversal))
    start, end = {}, {}
    max_length = max(map(len, curves), default=0)
    for band, passages in uses.items():
        def forward_turns(passage):
            i, j, s = passage
            curve = curves[i]
            direction = 1 if band == s else -1
            turns = []
            current = band
            for step in range(1, 2*max_length+2):
                nxt = curve[(j+direction*step) % len(curve)]
                if direction < 0:
                    nxt = partner[nxt]
                at, u = owner[partner[current]]
                other, v = owner[nxt]
                assert at == other and u != v
                turns.append((v-u) % len(faces[at]))
                current = nxt
            return tuple(turns)

        ordered = sorted(passages, key=forward_turns)
        assert len({forward_turns(p) for p in passages}) == len(passages)
        base, width = len(new_rotation), len(ordered)
        for row in (new_rotation, new_ordinary, new_reversal):
            row.extend([0] * (2*width))
        for bank, dart in enumerate((band, partner[band])):
            slots = list(range(base+bank*width, base+(bank+1)*width))
            for x, y in zip([dart]+slots, slots+[rotation[dart]]):
                new_rotation[x] = y
        for j, (curve, step, dart) in enumerate(ordered):
            x, y = base+j, base+2*width-1-j
            new_reversal[x], new_reversal[y] = y, x
            start[curve, step], end[curve, step] = (x, y) if dart == band else (y, x)

    for i, curve in enumerate(curves):
        for j in range(len(curve)):
            x, y = end[i, j], start[i, (j+1) % len(curve)]
            new_ordinary[x], new_ordinary[y] = y, x
    assert compose(new_reversal, compose(new_rotation, new_reversal)) == inverse(new_rotation)

    def euler(k, b):
        return sum(len(list(cycles(p))) for p in (k, b, compose(b, k))) - len(k)
    assert euler(new_rotation, new_ordinary) == euler(rotation, ordinary)
    return tuple(new_rotation), tuple(new_ordinary), tuple(new_reversal)


def check(d, h, order_seed, search_seed=0, make_triangulation=True):
    data = build_root_broken_prism(d, h, order_seed)
    labels = tuple(data[8]) * 2
    rotation, ordinary, reversal, raw, faces = data[9:]
    partner = compose(inverse(rotation), reversal)
    rank, images = free_coordinates(max(labels), raw)
    curves = primitive_cuts(compose(ordinary, rotation), partner, faces, labels,
                            rank, images, search_seed)
    assert len(curves) == rank, (len(curves), rank)
    k, b, p = assemble(rotation, ordinary, reversal, curves)
    if make_triangulation:
        tri = triangulation((tuple(range(len(k))), k, b, p))
        assert tri.isConnected() and tri.isOrientable() and tri.isValid() and tri.isClosed()
        group = regina.GroupPresentation(tri.fundamentalGroup())
        group.simplify()
        assert group.countGenerators() == 0
    print(d, h, order_seed, rank, sum(map(len, curves)), 2*len(k), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('case', nargs='*', type=int, help='d h order_seed [search_seed]')
    parser.add_argument('--table-only', action='store_true', help='check the rotation and pivot certificate')
    args = parser.parse_args()
    cases = [args.case] if args.case else [(5,1,22), (7,1,22), (11,1,12), (5,3,22), (17,1,39)]
    for row in cases:
        check(*row, make_triangulation=not args.table_only)
