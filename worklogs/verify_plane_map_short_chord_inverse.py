"""Compare rooted short-chord systems with an independent enumeration of plane maps."""

import argparse
from functools import lru_cache
from itertools import permutations, product
from math import factorial


def mul(a, b):
    return tuple(a[j] for j in b)


def inv(a):
    result = [0] * len(a)
    for i, j in enumerate(a):
        result[j] = i
    return tuple(result)


def cycles(a):
    seen = set()
    result = []
    for i in range(len(a)):
        if i in seen:
            continue
        row = []
        while i not in seen:
            seen.add(i)
            row.append(i)
            i = a[i]
        result.append(tuple(row))
    return tuple(result)


def action(order):
    return {x: order[(i + 1) % len(order)] for i, x in enumerate(order)}


@lru_cache(None)
def noncrossing(order):
    if not order:
        return ((),)
    choices = list(noncrossing(order[1:]))
    for i in range(1, len(order)):
        for left, right in product(
            noncrossing(order[1:i]), noncrossing(order[i + 1 :])
        ):
            choices.append(((order[0], order[i]),) + left + right)
    return tuple(choices)


def matching(d, pairs):
    result = list(range(d))
    for i, j in pairs:
        result[i], result[j] = j, i
    return tuple(result)


def regions(face, chords):
    labels = {j: 0 for j in face}
    pos = {j: k for k, j in enumerate(face)}
    for k, (i, j) in enumerate(chords):
        lo, hi = sorted((pos[i], pos[j]))
        for sheet in face[lo + 1 : hi + 1]:
            labels[sheet] |= 1 << k
    return labels


def tree(vertices, edges):
    parent = {x: x for x in vertices}

    def root(x):
        while x != parent[x]:
            x = parent[x]
        return x

    for a, b in edges:
        a, b = root(a), root(b)
        if a == b:
            return False
        parent[a] = b
    return len({root(x) for x in parent}) == 1


def is_noncrossing(order, pairs):
    index = {j: i for i, j in enumerate(order)}
    ends = dict(pairs)
    ends.update((b, a) for a, b in pairs)
    stack = []
    for i in order:
        if i not in ends:
            continue
        if index[i] < index[ends[i]]:
            stack.append(ends[i])
        elif not stack or stack.pop() != i:
            return False
    return not stack


@lru_cache(None)
def face_options(face, direct):
    choices = []
    succ = action(face)
    for p in noncrossing(face):
        for q in noncrossing(face):
            if len(q) != len(p):
                continue
            if direct:
                labels = regions(face, p)
                good = tree(labels.values(), [(labels[i], labels[j]) for i, j in q])
            else:
                pa = {i: j for pair in p for i, j in (pair, pair[::-1])}
                qa = {i: j for pair in q for i, j in (pair, pair[::-1])}
                j = face[0]
                visited = set()
                while j not in visited:
                    visited.add(j)
                    next_side = succ[pa.get(j, j)]
                    j = qa.get(next_side, next_side)
                good = len(visited) == len(face)
            if good:
                choices.append((p, q))
    return tuple(choices)


def systems(faces, h, direct):
    for parts in product(*(face_options(face, direct) for face in faces)):
        if sum(len(p) for p, q in parts) == h:
            yield (
                tuple(edge for p, q in parts for edge in p),
                tuple(edge for p, q in parts for edge in q),
            )


def direct_census(d):
    identity = tuple(range(d))
    a = identity[1:] + identity[:1]
    result = set()
    for b in permutations(identity):
        bcycles = cycles(b)
        if len(bcycles) != 1:
            continue
        neg = cycles(mul(inv(b), a))
        h = (d - len(neg)) // 2
        for p, q in systems(neg, h, True):
            if is_noncrossing(identity, p) and is_noncrossing(bcycles[0], q):
                result.add((b, matching(d, p), matching(d, q)))
    return result


def on_vertices(vertex_cycles, chords):
    vertex = {edge: i for i, row in enumerate(vertex_cycles) for edge in row}
    return tree(range(len(vertex_cycles)), [(vertex[i], vertex[j]) for i, j in chords])


def connected(u, v):
    seen = {0}
    todo = [0]
    while todo:
        j = todo.pop()
        for k in (u[j], v[j]):
            if k not in seen:
                seen.add(k)
                todo.append(k)
    return len(seen) == len(u)


def reverse_census(d):
    rows = [(row, inv(row), cycles(row)) for row in permutations(range(d))]
    result = set()
    named = 0
    for u, _, black in rows:
        h = len(black) - 1
        for v, vi, white in rows:
            if len(white) != len(black):
                continue
            faces = cycles(mul(vi, u))
            if len(faces) != d - 2 * h or not connected(u, v):
                continue
            for pairs, other in systems(faces, h, False):
                if not on_vertices(black, pairs) or not on_vertices(white, other):
                    continue
                p, q = matching(d, pairs), matching(d, other)
                a, b = mul(u, p), mul(v, q)
                ac = cycles(a)
                assert len(ac) == len(cycles(b)) == 1
                coord = ac[0]  # starts at anchored sheet zero
                renamed = inv(coord)
                result.add(tuple(mul(renamed, mul(row, coord)) for row in (b, p, q)))
                named += 1
    assert named == len(result) * factorial(d - 1)
    return result


def addressed_seed(count):
    width = (count - 1).bit_length()
    u_map, v_map = {}, {}
    bp, wp, pairs, guards = [], [], [], []
    d = 0
    for card in range(count):
        guards.append(d)
        for size in [0] + [1 + ((card >> j) & 1) for j in range(width)]:
            bp.append(d)
            wp.append(d)
            d += 1
            for j in range(size):
                bp.append(d)
                wp.append(d + 1)
                pairs.append((d, d + 1))
                u_map[d + 1] = d + 1
                v_map[d] = d
                d += 2
    u_map.update(action(bp))
    v_map.update(action(wp))
    p = matching(d, pairs)
    return (
        mul(tuple(u_map[x] for x in range(d)), p),
        mul(tuple(v_map[x] for x in range(d)), p),
        guards,
        width,
    )


def card_readout(a, b, width):
    faces = cycles(mul(inv(b), a))
    face_id = {x: i for i, face in enumerate(faces) for x in face}
    trace = [face_id[x] for x in cycles(a)[0]]
    word = [len(faces[x]) for i, x in enumerate(trace) if x != trace[i - 1]]
    # Sheet zero is a delimiter in this test. Relabelling can change only cyclic start.
    assert word[0] == 1 and len(word) == len(faces)
    cards = []
    for i in range(0, len(word), width + 1):
        assert word[i] == 1
        bits = word[i + 1 : i + width + 1]
        assert set(bits) <= {3, 5}
        cards.append(sum((n == 5) << j for j, n in enumerate(bits)))
    start = cards.index(0)
    return tuple(cards[start:] + cards[:start])


def check_rewirings(count):
    a, b, guards, width = addressed_seed(count)
    accepted = set()
    for images in permutations(guards):
        s = list(range(len(a)))
        for i, j in zip(guards, images):
            s[i] = j
        aa, bb = mul(s, a), mul(s, b)
        full = len(cycles(aa)) == 1
        assert full == (len(cycles(bb)) == 1)
        if full:
            cards = card_readout(aa, bb, width)
            assert cards not in accepted
            accepted.add(cards)
    assert len(accepted) == factorial(count - 1)
    return len(a), len(accepted)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-degree", type=int, default=5)
    parser.add_argument("--cards", type=int, default=6)
    args = parser.parse_args()
    if args.max_degree < 1 or args.cards < 2:
        parser.error("use a positive maximum degree and at least two cards")
    for d in range(1, args.max_degree + 1):
        forward = direct_census(d)
        assert forward == reverse_census(d)
        print(f"d={d}: {len(forward)} rooted marked systems in both enumerations")
    size, choices = check_rewirings(args.cards)
    print(f"{args.cards} cards, {size} old edges, {choices} distinct cyclic readouts")
