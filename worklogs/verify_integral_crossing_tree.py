"""Compare signed tree-flow minors with integral return equations."""

from collections import Counter
from math import prod
from random import Random

from verify_all_commuting_registers import invariants
from verify_cross_cycle_label_exchanges import smith
from verify_three_forests import det
from verify_tree_chord_mother import alternating, colours, crossed
from verify_two_hub_rotations import orbs


def test(C, M, stats):
    n = len(C)
    m = n // 2
    A = [i ^ 1 for i in range(n)]
    B = [(i + (-1 if i % 2 == 0 else 1)) % n for i in range(n)]
    assert crossed(C)
    ac, bc = colours(A, C), colours(B, C)
    assert all(
        ac[i] != ac[M[i]] and bc[i] != bc[M[i]] and i % 2 != M[i] % 2 for i in range(n)
    )
    chords = [(i, j) for i, j in enumerate(C) if i < j]
    adj = {i: set() for i in range(m)}
    for i, (a, b) in enumerate(chords):
        for j, (u, v) in enumerate(chords):
            if (a < u < b) ^ (a < v < b):
                adj[i].add(j)
    blocks = orbs(C, M)
    part = {j: i for i, g in enumerate(blocks) for j in g}
    bit = [ac[g[0]] ^ bc[g[0]] for g in blocks]
    left = [i for i, v in enumerate(bit) if not v]
    right = [i for i, v in enumerate(bit) if v]
    charge = [a % 2 + b % 2 - 1 for a, b in chords]
    assert all(
        sum(z for z, (i, j) in zip(charge, chords) if part[i] == k) == 0
        for k in range(len(blocks))
    )
    R = [[0] * len(right) for _ in left]
    while len(adj) > 1:
        x = next(i for i, s in adj.items() if len(s) == 1)
        (y,) = adj.pop(x)
        adj[y].remove(x)
        assert abs(charge[x]) == 1
        u, v = part[chords[x][0]], part[chords[y][0]]
        if not bit[u]:
            R[left.index(u)][right.index(v)] += charge[x]
        else:
            R[left.index(v)][right.index(u)] -= charge[x]
        charge[y] += charge[x]
    assert charge[next(iter(adj))] == 0
    assert not any(sum(a) for a in R) and not any(sum(a) for a in zip(*R))
    labels = [0] * n
    for i in range(0, n, 2):
        labels[i] = i // 2 + 1
        labels[M[i]] = -labels[i]
    U, V, W = [list(alternating(M, g, labels)) for g in (A, B, C)]
    d = m + 1 - len(U) - len(V)
    assert not d % 2
    s = smith(R)
    order = prod(s) if len(s) == d // 2 else 0
    assert len(s) <= d // 2
    free, torsion = invariants(m, U + V + W)
    assert order == (0 if free else prod(torsion))
    if len(U + V + W) == m + 3 and len(left) == len(right):
        assert abs(det([r[1:] for r in R[1:]])) == order
    stats[order] += 1
    return order


def example():
    # The order-three witness in branch-determinants-and-the-integral-return-index.md
    node = (None,) * 3
    shape = (
        None,
        (None, None, node),
        ((None, None, (None, None, (None, None, node))), None, None),
    )
    bits = iter((1, 0, 0, 1, 0, 0, 1, 1))
    pi = (2, 5, 7, 6, 0, 8, 3, 4, 1)
    G = [[]]
    leaves = [0]

    def insert(p, child, bit):
        b = next(bits) if child else 0
        if bit == b:
            G[p].append(len(G))
            p = len(G)
            G.append([])
        G[p].append(len(G))
        i = len(G)
        G.append([])
        if child:
            for t in child:
                insert(i, t, b)
        else:
            leaves.append(i)

    insert(0, shape, 0)
    A = [1, 0] + [None] * (2 * len(G) - 2)
    B = A.copy()
    C = [i ^ 1 for i in range(len(A))]
    for i, row in enumerate(G):
        for j in reversed(row):
            x = 2 * i + 1
            for F, y in ((A, 2 * j), (B, 2 * j + 1)):
                z = F[x]
                F[x] = y
                F[y] = x
                F[z] = y ^ 1
                F[y ^ 1] = z
    M = C.copy()
    for i, j in enumerate(pi):
        a, b = leaves[2 * i], leaves[2 * j + 1]
        for x, y in ((a, b), (b, a)):
            M[2 * x] = 2 * y + 1
            M[2 * y + 1] = 2 * x
    circle = [0]
    for k in range(len(A) - 1):
        circle.append((A if k % 2 == 0 else B)[circle[-1]])
    assert len(set(circle)) == len(A)
    return [[circle.index(F[j]) for j in circle] for F in (C, M)]


def main():
    rng = Random(15942)
    stats = Counter()
    C, M = example()
    assert test(C, M, stats) == 3
    for m in range(3, 20, 2):
        for _ in range(44):
            C = [2, 3, 0, 1]
            while len(C) < 2 * m:
                i = rng.randrange(len(C))
                s = [j + (j >= i) + (j > i) for j in range(len(C))]
                p = [None] * (len(C) + 2)
                for j, k in enumerate(C):
                    p[s[j]] = s[k]
                p[i] = i + 2
                p[i + 2] = i
                C = p
            U = colours([i ^ 1 for i in range(2 * m)], C)
            V = colours(
                [(i + (-1 if i % 2 == 0 else 1)) % (2 * m) for i in range(2 * m)], C
            )
            M = [None] * (2 * m)
            for a in range(2):
                for b in range(2):
                    lft = [j for j in range(0, 2 * m, 2) if U[j] == a and V[j] == b]
                    rgt = [j for j in range(1, 2 * m, 2) if U[j] != a and V[j] != b]
                    rng.shuffle(rgt)
                    for j, k in zip(lft, rgt):
                        M[j], M[k] = k, j
            if None not in M:
                test(C, M, stats)
    print("Index of the signed tree quotient", stats)


if __name__ == "__main__":
    main()
