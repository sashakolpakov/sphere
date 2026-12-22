"""Verify simple return splitting and the simultaneous elimination after a tree."""

from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import factorial
from random import Random

from verify_binary_four_return_rank import rank
from verify_one_involution_tree_switches import rows
from verify_three_return_cut_spaces import mask
from verify_two_hub_rotations import o


def split(edge, a):
    result = []
    for trail in rows(edge, [a] * (len(edge) // 4)):
        i = min(trail)
        path = []
        verts = [i // 4]
        while True:
            path.append(i if i % 4 < 2 else edge[i])
            i = edge[i] ^ a
            if i // 4 in verts:
                k = verts.index(i // 4)
                result.append((set(verts[k:]), set(path[k:])))
                assert len(result[-1][1]) == len(result[-1][0])
                del path[k:]
                del verts[k + 1 :]
            else:
                verts.append(i // 4)
            if i == min(trail):
                assert not path
                break
    return result


def check(v, rng, stats):
    q = len(v) // 2
    b = tuple((i + q) % (2 * q) for i in range(2 * q))
    if o(b, v) != 1:
        return
    edge = {}
    for i, j in enumerate(v):
        x, y = 4 * (i % q) + i // q, 4 * (j % q) + 2 + j // q
        edge[x] = y
        edge[y] = x
    original = [
        mask(i for i in r if i % 4 < 2) for a in (1, 2, 3) for r in rows(edge, [a] * q)
    ]
    if rank(original) != q + 1:
        return
    F = [split(edge, a) for a in (1, 2, 3)]
    vectors = [mask(p) for r in F for _, p in r]
    assert rank(vectors) == q + 1
    stats["passes"] += 1
    stats["split"] += len(vectors) > len(original)
    C = max(F, key=len)
    n = len(C)
    assert 3 * n >= q + 3
    graph = [Counter() for _ in C]
    for j in range(q):
        i, k = [i for i, (verts, _) in enumerate(C) if j in verts]
        graph[i][k] += 1
        graph[k][i] += 1

    def select(order):
        seen = set()
        out = []
        for j in order:
            if sum(m for k, m in graph[j].items() if k in seen) <= 1:
                out.append(j)
            seen.add(j)
        return out

    expected = sum(
        Fraction(1, len(g) + 1)
        * (1 + Fraction(sum(x == 1 for x in g.values()), max(1, len(g))))
        for g in graph
    )
    assert expected >= Fraction(n * n, q + n) >= Fraction(q, 12)
    order = range(n)
    if n <= 5:
        assert sum(len(select(p)) for p in permutations(order)) == expected * factorial(
            n
        )
    chosen = select(rng.sample(order, n))
    label = list(range(q))
    tree = set()

    def join(i):
        x, y = label[i // 4], label[edge[i] // 4]
        if x == y:
            return False
        tree.add(i)
        label[:] = [x if k == y else k for k in label]
        return True

    for j in chosen:
        r = C[j][1]
        for i in r - {min(r)}:
            assert join(i)
    edges = {i for i in edge if i % 4 < 2}
    for i in sorted(edges - tree):
        join(i)
    assert len(tree) == q - 1
    forced = {min(C[j][1]) for j in chosen}
    hidden = edges - tree
    assert all(C[j][1] & hidden == {min(C[j][1])} for j in chosen)
    left = hidden - forced
    projected = [r & mask(left) for r in vectors]
    assert rank(projected) == q + 1 - len(chosen)
    assert sum(x.bit_count() for x in projected) == 3 * len(left)
    stats["forced"] += len(forced)


def main():
    rng = Random(173014)
    stats = Counter()
    for q in range(1, 16):
        for _ in range(65):
            check(tuple(rng.sample(range(2 * q), 2 * q)), rng, stats)
    assert min(stats.values()) > 0
    print("Spanning, splitting and tree extension", stats)


if __name__ == "__main__":
    main()
