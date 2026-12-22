"""Rebuild the conjugator in computed incidence blocks, specifying cycle shifts only."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_three_forests import det
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def idx(groups):
    return {x: i for i, G in enumerate(groups) for x in G}


def decode(K, R, E, H, record, stats):
    left = orbs(K)
    right = orbs(R)
    i = idx(left)
    j = idx(right)
    r = len(left)
    assert {i[x] for x in E} == {j[x] for x in H} == set(range(r))
    out = {}
    done = set()
    while len(done) < r:
        edges = {v: set() for v in range(2 * r)}
        missing = set()
        hit = set()
        for h in H:
            x = h
            while x not in E and x in out:
                x = out[x]
            v = r + j[h]
            if x not in E:
                missing.add(v)
                continue
            hit.add(x)
            u = i[x]
            edges[v].add(u)
            edges[u].add(v)
        missing.update(i[e] for e in E - hit)
        for u in range(r):
            if u in done:
                continue
            seen = {u}
            queue = [u]
            for v in queue:
                for w in edges[v] - seen:
                    queue.append(w)
                    seen.add(w)
            if seen.isdisjoint(missing):
                break
        else:
            raise AssertionError("no complete block")
        blocks = sorted(v for v in seen if v < r)
        assert len(seen) == 2 * len(blocks)
        stats["blocks"] += 1
        if len(blocks) > 1:
            stats["large blocks"] += 1
        for v in blocks:
            done.add(v)
            x = left[v][0]
            y = record(x)
            assert j[y] + r in seen
            for _ in left[v]:
                assert x not in out
                out[x] = y
                x, y = K[x], R[y]
    return tuple(out[u] for u in range(len(K)))


def check(K, P, stats):
    left, right = orbs(K), orbs(P)
    if len(left) != len(right):
        return
    L = [[set(u) & set(v) for v in right] for u in left]
    B = [[len(g) for g in row] for row in L]
    sign = det(B)
    if not sign:
        return
    m = 0
    E = set()
    for s in permutations(range(len(L))):
        for matching in product(*(L[i][j] for i, j in enumerate(s))):
            m += 1
            E.update(matching)
    stats["unique" if m == 1 else "multiple"] += 1
    if len(E) < len(K):
        stats["between"] += 1
    H = {P[e] for e in E}
    R = mul(P, K, inv(P))
    if o(K, R) == 1 and c(K) + c(R) + c(mul(K, R)) == len(K) + 2 and abs(sign) == 1:
        stats["plane unimodular"] += 1
    assert decode(K, R, E, H, P.__getitem__, stats) == P


def main():
    stats = Counter()
    for n in range(1, 6):
        for K, P in product(permutations(range(n)), repeat=2):
            check(K, P, stats)
    rng = Random(20261221)
    # Block triangular incidence matrices with extra parallel edges.
    for _ in range(140):
        r = rng.randrange(2, 7)
        edges = [(i, i) for i in range(r)]
        edges.extend((i, i + 1) for i in range(r - 1))
        for _ in range(rng.randrange(8)):
            i = rng.randrange(r)
            edges.append((i, rng.randrange(r)))

        def make(j, r=r, edges=edges):
            parts = [[] for _ in range(r)]
            for k, e in enumerate(edges):
                parts[e[j]].append(k)
            for C in parts:
                rng.shuffle(C)
            return cyc(len(edges), *parts)

        check(make(0), make(1), stats)
    assert all(
        stats[k]
        for k in ["unique", "multiple", "between", "large blocks", "plane unimodular"]
    )
    print(stats)


if __name__ == "__main__":
    main()
