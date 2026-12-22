"""Check return-graph rank differences, bundle estimates and tree exchanges."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_binary_four_return_rank import rank
from verify_one_involution_tree_switches import rows
from verify_three_return_cut_spaces import mask
from verify_two_hub_rotations import o


def profile(X, q):
    return [rank([r & z for r in X]) for z in range(1 << q)]


def local(rng, q, star):
    h = rng.randrange(1, q + 1)
    M = [1 << i for i in range(h)]
    for i in range(h, q):
        x = rng.randrange(h + 1)
        if x < h:
            M[x] |= 1 << i
        if star:
            y = rng.randrange(h + 1)
            if y < h:
                M[y] ^= 1 << i
    Y = [rng.randrange(1 << q) for i in range(rng.randrange(q + 1))]
    g = profile(M, q)
    f = profile(Y, q)
    gap = [x - y for x, y in zip(g, f)]
    a, b = max(gap), -min(gap)
    intersection = h + rank(Y) - rank(M + Y)
    if not star:
        assert rank(Y) - intersection <= a + 4 * b
    else:
        assert h - intersection <= 16 * (a + b)
        anchors = (1 << h) - 1
        pivots = {}
        for y in Y:
            while y & anchors:
                i = (y & anchors).bit_length() - 1
                if i not in pivots:
                    pivots[i] = y
                    break
                y ^= pivots[i]
        D = M.copy()
        for j in range(h):
            for i, y in sorted(pivots.items(), reverse=True):
                if (D[j] >> i) & 1:
                    D[j] ^= y
        assert rank(D) >= h - intersection
        total = 0
        for A in range(1 << h):
            contract = anchors ^ A
            keep = mask(
                i
                for i in range(q)
                if sum((r >> i) & 1 for j, r in enumerate(M) if A >> j & 1) <= 1
            )
            left = mask(
                i for i in range(q) if keep >> i & 1 and not (contract >> i & 1)
            )
            sub = [
                gap[contract | z] - gap[contract]
                for z in range(1 << q)
                if z & left == z
            ]
            p, r = max(sub), -min(sub)
            restricted = rank([v & keep for j, v in enumerate(D) if A >> j & 1])
            assert restricted <= A.bit_count() - (f[anchors] - f[contract]) + p + 4 * r
            total += restricted
            assert p + r <= a + b
            assert A.bit_count() - (f[anchors] - f[contract]) + p + 4 * r <= 4 * (a + b)

        assert 4 * total >= rank(D) * (1 << h)


def leaves(q, n, edges, trees, stats):
    if n <= 2:
        return
    max_leaf = 0
    choices = []
    for T in trees:
        g = [set() for _ in range(n)]
        for i, (x, y) in enumerate(edges):
            if T >> i & 1:
                g[x].add(y)
                g[y].add(x)
        count = sum(len(r) == 1 for r in g)
        if count > max_leaf:
            max_leaf = count
            choices = []
        if count == max_leaf:
            choices.append(g)
    for g in choices:
        leaf = {v for v in range(n) if len(g[v]) == 1}
        branch = {v for v in range(n) if len(g[v]) >= 3}
        b = leaf | branch | {v for v in range(n) if branch & g[v]}
        shortcuts = {
            tuple(sorted((x, y))) for x, y in edges if x != y and x not in g[y]
        }
        far = {}
        for x, y in shortcuts:
            for u, v in ((x, y), (y, x)):
                if u in b:
                    continue
                assert v in leaf and g[v] & branch
                assert v not in far
                far[v] = u
        assert len(b) + len(far) <= 5 * len(leaf)
        stats["max leaf"] += 1
        stats["far"] += bool(far)


def example(q, rng, stats):
    b = tuple((i + q) % (2 * q) for i in range(2 * q))
    v = tuple(rng.sample(range(2 * q), 2 * q))
    if o(b, v) != 1:
        return
    edge = {}
    for i, j in enumerate(v):
        x, y = 4 * (i % q) + i // q, 4 * (j % q) + 2 + j // q
        edge[x] = y
        edge[y] = x
    circuits = [rows(edge, [a] * q) for a in (1, 2, 3)]
    joint = [mask(i for i in row if i % 4 < 2) for rr in circuits for row in rr]
    if rank(joint) != q + 1:
        return
    stats["actions"] += 1
    profiles = []
    bases = []
    for rr in circuits:
        n = len(rr)
        X = [
            mask(i for i in range(q) if sum(4 * i + j in row for j in range(4)) == 2)
            for row in rr
        ]
        p = profile(X, q)
        T = [s for s, r in enumerate(p) if r == s.bit_count() == n - 1]
        labels = {u: i for i, row in enumerate(rr) for u in row}
        edges = [
            tuple(sorted(labels[4 * i + j] for j in range(4))[::2]) for i in range(q)
        ]
        leaves(q, n, edges, T, stats)
        profiles.append(p)
        bases.append(T)
    delta = sum(p[-1] for p in profiles) - q
    best = q
    for i, j in combinations(range(3), 2):
        p, r = profiles[i], profiles[j]
        gap = [u - v for u, v in zip(p, r)]
        a, b = max(gap), -min(gap)
        assert p[-1] <= 6 * delta + 82 * a + 84 * b
        assert r[-1] <= 6 * delta + 82 * b + 84 * a
        K = p[-1] - a
        assert K == min(r[s] for s in bases[i])
        assert r[-1] - b == min(p[s] for s in bases[j])
        best = min(best, K - delta, r[-1] - b - delta)
    assert 0 <= 498 * best <= 165 * q - 315 * delta


def main():
    stats = Counter()
    rng = Random(315987)
    # A four-cycle with leaves attached at opposite vertices.
    square = [(0, 1), (0, 2), (2, 3), (3, 4), (0, 5), (1, 3)]
    leaves(6, 6, square, [63 ^ (1 << i) for i in (0, 1, 2, 5)], stats)
    assert stats["far"]
    for q in range(1, 11):
        for _ in range(22):
            local(rng, q, True)
            local(rng, q, False)
        for _ in range(64):
            example(q, rng, stats)
    print("Rank gap and bundle identities checked", stats)


if __name__ == "__main__":
    main()
