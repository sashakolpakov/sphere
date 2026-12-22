"""Expand pinned word bases, then decode from an unmarked three-block action."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_all_commuting_registers import invariants
from verify_basis_pinned import components, independent, joined, returns
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs, plane


def expand(U, V):
    color = [j for _ in range(len(U)) for j in range(3)]
    W = [3 * x + j for x in V for j in range(3)]
    lists = []
    for z in orbs(U):
        s = [3 * x + j for x in z for j in range(3)]
        while len(s) > 3:
            a, b, g = range(len(color), len(color) + 3)
            color.extend([2, 1, 0] * 2)
            W.extend([a + 3, b + 3, g + 3, a, b, g])
            lists.extend([s[-4:-2] + [b], s[-2:] + [g], [a + 3, g + 3, b + 3]])
            s = s[:-4] + [a]
        lists.append(s)
    n = len(W)
    X = cyc(n, *lists)
    assert all(color[X[i]] == (color[i] + 1) % 3 and color[W[i]] == color[i] for i in X)
    assert o(X, mul(inv(W), X, W)) == 1 and plane(X, mul(inv(W), X, W))
    names = components(orbs(X))
    P = [
        tuple(names[W[next(x for x in z if color[x] == j)]] for z in orbs(X))
        for j in range(3)
    ]
    return P, {i: 3 * names[3 * i] for i in range(len(U))}


def canonical(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def recover(P, k):
    d = 7 * k + 1
    for g in P:
        assert Counter(map(len, orbs(g))) == Counter({1: 1, 2: 2 * k, 3: k})
    D = [mul(inv(P[(j + 1) % 3]), P[j]) for j in range(3)]
    Q, A, B = P[0], inv(D[0]), D[2]
    assert [Q, mul(Q, A), mul(Q, B)] == P
    assert o(A, B) == 1 and plane(A, B)
    assert o(*D) == 1 and sum(d - c(g) for g in D) == 2 * d - 2
    assert all(plane(P[j], P[(j + 1) % 3]) for j in range(3))
    X = tuple(3 * i + (j + 1) % 3 for i in range(d) for j in range(3))
    W = tuple(3 * P[j][i] + j for i in range(d) for j in range(3))
    links = [[] for _ in range(d)]
    positive = set()
    step = list(range(3 * d))
    for z in orbs(W):
        if len(z) == 2:
            a, b = z
            links[a // 3].append(b // 3)
            links[b // 3].append(a // 3)
            step[a], step[b] = b, a
        else:
            positive.update(i // 3 for i in z)

    parity = {}
    names = {}
    for root in sorted(positive):
        if root in parity:
            continue
        parity[root] = 0
        nodes = [root]
        for i in nodes:
            names[i] = root
            for j in links[i]:
                if j not in parity:
                    parity[j] = 1 - parity[i]
                    nodes.append(j)
                assert parity[j] != parity[i]
        assert sum(len(links[i]) for i in nodes) == 2 * (len(nodes) - 1)
    assert (
        len(names) == d
        and len(set(names.values())) == k + 1
        and not any(parity[i] for i in positive)
    )
    cuts = inv(X)
    rot = tuple((cuts if parity[i // 3] else X)[i] for i in range(3 * d))
    order = mul(rot, step)
    keep = [i for i in range(0, 3 * d, 3) if step[i] == i]
    words = [
        Counter(canonical(tuple(names[i] for i in z)) for z in orbs(g) if len(z) != 2)
        for g in P
    ]
    assert words[0] == words[1] == words[2]
    return returns(order, keep), returns(W, keep), keep


def check(U, V, rng, stats):
    h = len(U)
    k = (h - 1) // 3
    if not k:
        return
    P, first = expand(U, V)
    d = 7 * k + 1
    s = tuple(rng.sample(range(d), d))
    P = [mul(s, g, inv(s)) for g in P]
    u, v, keep = recover(P, k)
    b = tuple(keep.index(3 * s[first[i] // 3]) for i in range(h))
    assert mul(u, b) == mul(b, U) and mul(v, b) == mul(b, V)
    if stats["cases"] % 11 == 0:
        x = components(orbs(U))
        old = [[x[i] + 1 for i in z] for z in orbs(V)]
        new = [[i + 1 for i in z] for g in P for z in orbs(g)]
        assert invariants(k + 1, old) == invariants(d, new)
        stats["integral"] += 1
    stats["cases"] += 1


def main():
    rng = Random(710942)
    stats = Counter()
    for n in range(1, 9):
        T = tuple(range(1, n)) + (0,)
        for _ in range(20):
            while True:
                x = tuple(rng.sample(range(n), n))
                if plane(T, x):
                    break
            U, V = joined(T, T, x)
            q = c(U)
            names = components(orbs(U))
            for basis in combinations(orbs(V), q):
                if not independent([[names[i] for i in row] for row in basis]):
                    continue
                keep = sorted(i for row in basis for i in row)
                check(returns(U, keep), returns(V, keep), rng, stats)
    assert stats["cases"] and stats["integral"]
    print("Equal cycle types", stats)


if __name__ == "__main__":
    main()
