"""Signed path substitution and the free image test in the four-block mother."""

from collections import Counter
from random import Random

from verify_five_directed_returns import parts
from verify_four_block_full_return import chart, check_lift, path
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, inverse, perm


def reduce_linear(word):
    stack = []
    for x in word:
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    return stack


def apply(words, images):
    return [
        reduce_linear(
            t for i in w for t in (images[i - 1] if i > 0 else inverse(images[-1 - i]))
        )
        for w in words
    ]


def routes(n, edges):
    paths = {(i, i): [] for i in range(n)}
    for j, (a, b) in enumerate(edges, 1):
        assert (a, b) not in paths
        left = [v for v in range(n) if (v, a) in paths]
        right = [v for v in range(n) if (b, v) in paths]
        for v in left:
            for w in right:
                paths[v, w] = paths[v, a] + [j] + paths[b, w]
                paths[w, v] = inverse(paths[v, w])
    return paths


def second_power(n, tree, targets):
    adjacency = [[] for _ in range(n)]
    for (u, v), (a, b) in zip(tree, targets):
        adjacency[u].append((v, a, b))
        adjacency[v].append((u, b, a))
    prefix = [(0, 0)]
    names = {}

    def append(p, letter):
        if prefix[p][1] == -letter:
            return prefix[p][0]
        pair = (p, letter)
        if pair not in names:
            names[pair] = len(prefix)
            prefix.append(pair)
        return names[pair]

    ids = {0: 0}
    order = [0]
    for u in order:
        for v, a, b in adjacency[u]:
            if v in ids:
                continue
            ids[v] = append(append(ids[u], -a - 1), b + 1)
            order.append(v)
    assert len(order) == n and len(prefix) <= 2 * n - 1
    return all(ids[a] == ids[b] for a, b in targets)


def defect(images):
    return nullity(
        (perm(len(images)),), [[i + 1] + inverse(w) for i, w in enumerate(images)]
    )


def check(tree, targets):
    n = len(tree) + 1
    forest = []
    forest_paths = routes(n, [])
    for e in targets:
        if e not in forest_paths:
            forest.append(e)
            forest_paths = routes(n, forest)
    tree_paths = routes(n, tree)
    phi = [tree_paths[e] for e in targets]
    a = [forest_paths[e] for e in targets]
    b = [tree_paths[e] for e in forest]
    small = apply(b, a)
    assert apply(a, b) == phi and defect(phi) == defect(small)
    assert apply(phi, a) == apply(a, small)
    assert apply(small, b) == apply(b, phi)
    image = [[i + 1] for i in range(n - 1)]
    verts = [[-v - 1, w + 1] for v, w in tree]
    assert apply(phi, verts) == [reduce_linear([-s - 1, t + 1]) for s, t in targets]
    square = apply(phi, phi)
    assert (not any(square)) == second_power(n, tree, targets)
    assert apply(image, phi) == phi
    return phi, square


def from_data(x, q, p):
    labels = {i: j for j, row in enumerate(parts(x)) for i in row}
    edges = [(i, j) for i, j in enumerate(q) if i < j]
    tree = [(labels[i], labels[j]) for i, j in edges]
    other = [(labels[p[i]], labels[p[j]]) for i, j in edges]
    return check(tree, other)


def sample(k, rng):
    # A path with exterior slots in cyclic order, all degrees at most four.
    x = perm(
        4 * k,
        *([2 * i - 1, 2 * i, 2 * k + 2 * i - 1, 2 * k + 2 * i] for i in range(1, k)),
        (0, 2 * k),
        (2 * k - 1, 4 * k - 1),
    )
    q = perm(4 * k, *[(2 * i, 2 * i + 1) for i in range(k)])
    contour = parts(path(q, x))[0]
    assert len(contour) == 4 * k
    slots = [i for i in contour if q[i] == i]
    pairs = []
    for i in range(k):
        a = rng.randrange(len(slots))
        left = slots.pop(a)
        right = slots.pop(a % len(slots))
        pairs.extend([left, right] if rng.randrange(2) else [right, left])
    order = list(range(k))
    rng.shuffle(order)
    p = perm(
        4 * k,
        *[(2 * i + j, pairs[2 * order[i] + j]) for i in range(k) for j in range(2)],
    )
    return x, q, p


def long_chain(k):
    rot = [[] for _ in range(k + 1)]
    for i in range(k):
        rot[i].append(2 * i)
        rot[i + 1].append(2 * i + 1)
    for e in reversed(range(k)):
        rot[min(k, e + 2)].append(2 * k + 2 * e + 1)
        rot[e + 1].append(2 * k + 2 * e)
    p = perm(4 * k, *[(i, 2 * k + i) for i in range(2 * k)])
    x = perm(4 * k, *rot)
    q = perm(4 * k, *[(2 * i, 2 * i + 1) for i in range(k)])
    return x, q, p


def main():
    rng = Random(743159)
    stats = Counter()
    for k in range(1, 10):
        for t in range(61):
            x, q, p = sample(k, rng) if t else long_chain(k)
            stats["presentations"] += 1
            phi, square = from_data(x, q, p)
            if not t:
                assert phi == [[i + 2] for i in range(k - 1)] + [[]]
                assert chart(p, x)
            c = path(p, q, p)
            assert cycles(path(c, q, x)) == k + 1
            if not chart(p, x):
                continue
            stats["plane"] += 1
            assert check_lift(p, q, x) == defect(phi)
            if not any(square):
                assert defect(phi) == 0
                stats["second power"] += 1
            elif not any(apply(square, phi)):
                assert defect(phi) == 0
                stats["third power"] += 1
    for m in range(1, 16):
        tree = [(i, i + 1) for i in range(2 * m)]
        targets = [(0, 2 * m), (2 * m, 0)] * m
        phi, square = check(tree, targets)
        assert sum(map(len, phi)) == 4 * m * m and not any(square)
    assert stats["second power"] and stats["third power"]
    print(dict(stats))


if __name__ == "__main__":
    main()
