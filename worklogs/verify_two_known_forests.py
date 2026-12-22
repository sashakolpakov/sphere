"""Reconstruct Q from two labelled forests, pins and components of degree >= 3."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_basis_pinned import components, independent, joined, returns
from verify_three_equal_cycle_types import expand
from verify_three_forests import det
from verify_two_hub_rotations import c, inv, mul, o, orbs, plane


def make(first, second, maps):
    graph = {(s, i): {} for s, side in enumerate((first, second)) for i in side}
    for i in second:
        for j, g in enumerate(maps):
            x, y = (0, g[i]), (1, i)
            assert j not in graph[x]
            graph[x][j] = y
            graph[y][j] = x
    return graph


def parts(graph):
    seen = set()
    for root in sorted(graph):
        if root in seen:
            continue
        seen.add(root)
        queue = [root]
        for v in queue:
            for u in graph[v].values():
                if u not in seen:
                    queue.append(u)
                    seen.add(u)
        assert sum(len(graph[v]) for v in queue) == 2 * (len(queue) - 1)
        yield queue


def decode(R, O, L, pins, oracle, stats):
    allsites = set(R[0])
    E = allsites - O
    t0 = E - L[0]
    S = [inv(r) for r in R]
    F = make(E, t0, S)
    G = make(allsites - t0, O, R)
    match = {}

    def register(e, z):
        queue = [((0, e), (0, z))]
        for x, y in queue:
            if x in match:
                assert match[x] == y
                continue
            match[x] = y
            assert F[x].keys() == G[y].keys()
            queue.extend((u, G[y][j]) for j, u in F[x].items())

    for i, p in enumerate(pins):
        register(p, R[i][p])
    for block in parts(F):
        first = {i for side, i in block if not side}
        u = len(block) - len(first)
        assert len(first) == 2 * u + 1
        assert all(len(first & l) == u + 1 for l in L)
        e = min(first)
        if u >= 2 and (0, e) not in match:
            register(e, oracle[e])
            stats["sent"] += 1
    while len(match) < len(F):
        z = len(match)
        for j, l in enumerate(L):
            for e in l:
                if (0, e) not in match or e == pins[j]:
                    continue
                x = S[j][match[0, e][1]]
                if (0, x) not in match:
                    continue
                y = S[j][match[0, x][1]]
                if (0, y) not in match:
                    stats["isolated" if not F[0, y] else "star"] += 1
                    register(y, R[j][e])
        assert len(match) > z
    assert set(match.values()) == set(G)
    Q = [None] * len(allsites)
    for e in E:
        Q[match[0, e][1]] = e
    for t in t0:
        y = match[1, t][1]
        Q[t] = y
        assert Q[y] == t
    return tuple(Q)


def check(U, V, rng, stats):
    r = components(orbs(U))
    words = [[r[i] for i in z] for z in orbs(V)]
    if not det([[w.count(j) for j in range(c(U))] for w in words]) % 2:
        return
    P, _ = expand(U, V)
    s = tuple(rng.sample(P[0], len(P[0])))
    P = [mul(s, p, inv(s)) for p in P]
    L = [{i for z in orbs(p) if len(z) != 2 for i in z} for p in P]
    pins = [next(i for i in p if p[i] == i) for p in P]
    E = set().union(*L)
    while True:
        O = {p[i] for i in E for p, l in zip(P, L) if i not in l}
        new = E | {p[i] for i in O for p in P}
        if E == new:
            break
        E = new
    assert E.isdisjoint(O) and E | O == set(P[0])
    R = [mul(inv(P[0]), p) for p in P]
    assert decode(R, O, L, pins, inv(P[0]), stats) == P[0]
    stats["cases"] += 1


def main():
    rng = Random(716)
    stats = Counter()
    for n in range(1, 9):
        T = tuple(range(1, n)) + (0,)
        for _ in range(22):
            while True:
                f = tuple(rng.sample(T, n))
                if plane(T, f):
                    break
            a, w = joined(T, T, f)
            names = components(orbs(a))
            for base in combinations(orbs(w), c(a)):
                if independent([[names[i] for i in z] for z in base]):
                    keep = sorted(i for z in base for i in z)
                    check(returns(a, keep), returns(w, keep), rng, stats)
    for n in (4, 7, 10, 13):
        w = tuple(i - i % 3 + (i + 1) % 3 for i in range(n - 1)) + (n - 1,)
        for _ in range(4000):
            a = tuple(rng.sample(w, n))
            if 3 * c(a) != n + 2:
                continue
            b = mul(inv(w), a, w)
            if (
                plane(a, b)
                and o(a, b) == 1
                and independent([[components(orbs(a))[i] for i in z] for z in orbs(w)])
            ):
                check(a, w, rng, stats)
    assert stats["star"] and stats["isolated"] and stats["sent"]
    print(stats)


if __name__ == "__main__":
    main()
