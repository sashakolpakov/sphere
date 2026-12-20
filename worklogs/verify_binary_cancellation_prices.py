"""Compare binary ranks with local folds and realize the resulting bases."""

from itertools import product
from random import Random

from verify_isolated_three_letter_words import assert_basis, chart, metric, mul
from verify_permutation_crossing_coordinates import coordinates
from verify_two_cartesian_trees import Forest


def model(sizes):
    slots, corners = [], []
    for length in sizes:
        a = len(corners)
        slots.append(list(range(a, a + length)))
        for j in range(length):
            corners.append((a + j + 1 if j else 0, a + j + 2 if j + 1 < length else 0))
    return slots, corners


def expand(blocks, q):
    return [e for i in q for e in blocks[i]]


def color(s, pairs):
    graph = [[] for _ in range(s)]
    for i, j in pairs:
        graph[i].append(j)
        graph[j].append(i)
    signed = [0] * s
    d = 0
    for i in range(s):
        if signed[i]:
            continue
        d += 1
        signed[i] = d
        stack = [i]
        while stack:
            a = stack.pop()
            for b in graph[a]:
                if not signed[b]:
                    signed[b] = -signed[a]
                    stack.append(b)
                elif signed[b] != -signed[a]:
                    return None
    return signed


def independent(blocks, signed):
    pivots = {}
    for block in blocks:
        r = 0
        for i in block:
            r ^= 1 << abs(signed[i])
        while r and r.bit_length() in pivots:
            r ^= pivots[r.bit_length()]
        if not r:
            return False
        pivots[r.bit_length()] = r
    return True


def fold(corners, pairs):
    s = len(corners)
    edges = Forest(s)
    vertices = Forest(s + 1)
    for i, j in pairs:
        a, b = corners[i]
        c, d = corners[j]
        assert vertices.root(b) == vertices.root(c)
        if edges.join(i, j):
            if not vertices.join(a, d):
                return None
        else:
            assert vertices.root(a) == vertices.root(d)
    return vertices


def check(sizes, qs, pairs):
    n = len(sizes)
    blocks, corners = model(sizes)
    s = len(corners)
    signed = color(s, pairs)
    if signed is None:
        return False
    vertices = fold(corners, pairs)
    assert (vertices is not None) == independent(blocks, signed)
    if vertices is None:
        return False
    image = {}
    k = 0
    for e, (a, b) in zip(signed, corners, strict=True):
        if abs(e) in image:
            continue
        if vertices.join(a, b):
            image[abs(e)] = []
        else:
            k += 1
            image[abs(e)] = [k]
    assert k == n
    words = [
        mul(
            *[
                image[abs(signed[i])]
                if signed[i] > 0
                else [-v for v in image[abs(signed[i])]]
                for i in block
            ]
        )
        for block in blocks
    ]
    assert_basis(words)
    h = sum(len(expand(blocks, q)) for q in qs) - 2 * len(pairs)
    assert metric(words) + sum(
        len(mul(*(words[i] for i in q))) for q in qs
    ) <= s + h - (len(image) - n)
    return True


def patterns(seq, closed=False):
    if not seq:
        yield []
        return
    if not closed:
        yield from patterns(seq[1:])
    for j in range(1, len(seq), 2):
        for inside in patterns(seq[1:j], True):
            for tail in patterns(seq[j + 1 :], closed):
                yield inside + [(seq[0], seq[j])] + tail


def from_words(words, qs):
    sizes = list(map(len, words))
    blocks, _ = model(sizes)
    letters = [x for word in words for x in word]
    pairs = []
    for q in qs:
        stack = []
        for e in expand(blocks, q):
            if stack and letters[stack[-1]] == -letters[e]:
                pairs.append((stack.pop(), e))
            else:
                stack.append(e)
        assert [letters[i] for i in stack] == mul(*(words[i] for i in q))
    assert check(sizes, qs, pairs)


def main():
    two = [[0, 1], [1, 2]]
    assert not check([1, 2, 1], two, [(0, 1), (2, 3)])
    assert check([1, 3, 1], two * 5, [(0, 1), (3, 4)] * 5)
    counts = [0, 0]
    for sizes in product(range(1, 4), repeat=3):
        blocks, _ = model(sizes)
        for qs in [two, [[0, 1, 2], [2, 0]], [[0, 1], [1, 2], [2, 0]]]:
            for choices in product(*(patterns(expand(blocks, q)) for q in qs)):
                ok = check(sizes, qs, [p for batch in choices for p in batch])
                counts[ok] += 1
    assert min(counts) > 0
    rng = Random(298)
    for n in [2, 3, 5, 7, 12, 19]:
        for _ in range(9):
            w = chart(n, rng)
            t = rng.sample(range(n + 1), n + 1)
            indices = coordinates(t, [[i + 1] for i in range(n)], iter([[]] * n))[0]
            qs = [[i - 1 for i in q] for q in indices]
            from_words(w, qs)
            from_words(
                w, [rng.choices(range(n), k=rng.randrange(2 * n)) for _ in range(n + 1)]
            )
    print(
        counts[1],
        "accepted and",
        counts[0],
        "rejected partial matchings. Crossing and repeated-word certificates passed.",
    )


if __name__ == "__main__":
    main()
