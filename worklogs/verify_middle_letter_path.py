"""Test path quotients against folds in the full and smaller alphabets."""

from itertools import accumulate, pairwise
from random import Random

from verify_isolated_three_letter_words import (
    assert_basis,
    chart,
    inserted,
    inverse,
    metric,
    mul,
    rank,
    variation,
)
from verify_two_cartesian_trees import Forest, cartesian


def generates(words):
    if not words:
        return True
    if not all(words):
        return False
    try:
        assert_basis(words)
    except AssertionError:
        return False
    return True


def check(u, x, edges, subtrees=None):
    n, c = len(u), len(edges)
    forest = Forest(n + 1)
    for a, b in edges:
        assert forest.join(a, b)
    labels = {}
    p = []
    for j in range(n + 1):
        v = forest.root(j)
        if v not in labels:
            labels[v] = [c + len(labels)] if j else []
        p.append(labels[v])
    w = [mul(inverse(p[i]), x[i], p[i + 1]) for i in range(n)]
    prefixes = list(accumulate(x, mul, initial=[]))
    tests = [mul(prefixes[b], inverse(prefixes[a])) for a, b in edges]
    ok = generates(tests)
    assert ok == generates(w)
    h = inserted(u, [w[i] for i in u])[0]
    d = length = 0
    live = set()
    for k, (s, t) in enumerate(pairwise(u)):
        live.add(s)
        pos = sorted(i for i in live if min(s, t) <= i < max(s, t))
        step = mul(*(w[i] for i in pos))
        assert (step if s < t else inverse(step)) == mul(inverse(h[k]), h[k + 1])
        pieces = []
        for idx, i in enumerate(pos):
            new = not idx
            if idx:
                a = pos[idx - 1] + 1
                new = p[a] != p[i]
                d += new
                if subtrees is not None and a < i:
                    assert (a, i) in subtrees
                    assert new == ((a, i) not in edges)
            if new:
                pieces.append([])
            pieces[-1] = mul(pieces[-1], x[i])
        length += metric(pieces)
        assert len(step) <= metric(pieces) + 2 * len(pieces)
    assert metric(w) + variation(h) <= 5 * n - 2 + 2 * d + length
    return ok, d, length


def expand(u, letters):
    h = inserted(u, letters)[0]
    order = []
    x = []
    boundaries = [0]
    for j in range(len(u)):
        x.extend([i] for i in letters[u.index(j)])
        boundaries.append(len(x))
    start = []
    for j in u:
        start.append(len(order))
        order.extend(reversed(range(boundaries[j], boundaries[j + 1])))
    assert rank([order[i] for i in start]) == u
    assert check(order, x, list(pairwise(boundaries))) == (True, 0, variation(h))


def main():
    rng = Random(7731)
    counts = [0, 0]
    assert check([0, 3, 1, 2, 4], [[1], [2], [], [-2], []], [(0, 5), (1, 3)])[0]
    for n in [2, 4, 6, 10, 14]:
        for _ in range(15):
            u = rng.sample(range(n), n)
            expand(u, chart(n, rng))
            subtrees = [
                (a, b)
                for high, a, b in cartesian([u.index(k) for k in range(n)])
                if high
            ]
            for use_tree in [False, True]:
                c = rng.randrange(n + 1)
                if use_tree:
                    edges = rng.sample(subtrees, c)
                else:
                    path = rng.sample(range(n + 1), n + 1)
                    edges = list(pairwise(path))[:c]
                letters = [a for i in range(1, c + 1) for a in (i, -i)]
                x = [
                    [rng.choice(letters)] if letters and rng.randrange(5) else []
                    for _ in range(n)
                ]
                ok, _, _ = check(u, x, edges, subtrees if use_tree else None)
                counts[ok] += 1
                if use_tree:
                    x = [[] for _ in range(n)]
                    for j, (a, b) in enumerate(edges, 1):
                        i = next(s for s in u if a <= s < b)
                        x[i] = [j]
                    assert check(u, x, edges, subtrees)[0]
    assert min(counts) > 0
    print(
        "Both fold tests agreed for",
        counts[1],
        "generating and",
        counts[0],
        "nongenerating labels. All tree, zero-break and recovery checks passed.",
    )


if __name__ == "__main__":
    main()
