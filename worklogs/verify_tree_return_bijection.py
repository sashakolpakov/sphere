"""Check the two trees, free path words, root omission and exchange determinants."""

from collections import Counter
from itertools import product
from random import Random

from verify_all_commuting_registers import invariants
from verify_half_turn_group import representatives
from verify_register_first_return import hom
from verify_residue_complements import cycles
from verify_three_forests import det
from verify_two_hub_rotations import c, inv, mul, o, plane


def paths(m, edges, tree):
    adj = [[] for _ in range(m)]
    for j, i in enumerate(tree, 1):
        a, b = edges[i]
        adj[a].append((b, j))
        adj[b].append((a, -j))

    def read(x):
        vals = {x: []}
        queue = [x]
        for u in queue:
            for y, j in adj[u]:
                if y not in vals:
                    vals[y] = vals[u] + [j]
                    queue.append(y)
        return vals

    by_start = list(map(read, range(m)))
    if len(by_start[0]) != m:
        return None
    return [by_start[x][y] for x, y in edges]


def check(P, R, Q, stats):
    n = len(P)
    m = n // 2
    D = mul(R, inv(P))
    assert c(D) == m and plane(P, R) and o(P, R) == 1
    src = representatives(D, None)
    edges = [(src[i], src[P[i]]) for i in range(n)]
    pairs = cycles(Q)
    signed = {
        s: (j if s == a else -j) for j, (a, b) in enumerate(pairs, 1) for s in (a, b)
    }
    raw = [[signed[i] for i in row] for g in (P, R) for row in cycles(g)]
    ab = invariants(m, raw)
    count = hom(m, raw, {})
    both = all(o(g, Q) == 1 and plane(g, Q) for g in (P, R))
    for skip in range(m):
        rest = pairs[:skip] + pairs[skip + 1 :]
        trees = [t for t in product(*rest) if paths(m, edges, t) is not None]
        if ab == (0, []):
            assert len(trees) % 2
        if not trees:
            continue
        T = trees[0]
        dual = [i for i in range(n) if i not in T]
        u, v = representatives(P, None), representatives(R, None)
        assert paths(m + 2, [(u[i], v[i] + c(P)) for i in range(n)], dual)
        w = paths(m, edges, T)
        eq = [w[i] + w[Q[i]] for i in T]
        x, y = pairs[skip]
        all_rows = eq + [w[x] + w[y]]
        assert invariants(m - 1, all_rows) == ab
        assert hom(m - 1, all_rows, {}) == count
        if both:
            assert invariants(m - 1, eq or [[]]) == ab
            assert hom(m - 1, eq, {}) == count
            stats["omitted"] += 1
        N = [[w[Q[i]].count(j) - w[Q[i]].count(-j) for j in range(1, m)] for i in T]
        total = 0
        for bit in range(1 << (m - 1)):
            sub = [i for i in range(m - 1) if bit >> i & 1]
            exch = tuple(Q[t] if j in sub else t for j, t in enumerate(T))
            minor = det([[N[i][j] for j in sub] for i in sub])
            assert abs(minor) == (exch in trees)
            total += minor
        assert total == det(
            [[x + (i == j) for i, x in enumerate(row)] for j, row in enumerate(N)]
        )
        live = set(range(m - 1))
        while True:
            nxt = {i for i in live if any(N[i][j] for j in live)}
            if nxt == live:
                break
            live = nxt
        assert (len(trees) == 1) == (not live)
        if not live:
            assert hom(m - 1, eq, {}) == 1
            stats["acyclic"] += 1
        stats["roots"] += 1
        stats["cancellation"] += len(trees) > abs(total)
        stats["passes"] += both and ab == (0, [])


def main():
    stats = Counter()
    rng = Random(552084)
    for m in range(1, 8):
        n = 2 * m
        for _ in range(15):
            P = list(range(1, n)) + [0]
            R = P.copy()
            free = list(range(n))
            for _ in range(m):
                j = rng.randrange(len(free) - 1)
                a, b = free[j : j + 2]
                del free[j : j + 2]
                p = rng.choice([P, R])
                p[a], p[b] = p[b], p[a]
            for _ in range(3):
                q = list(range(n))
                seq = rng.sample(q, n)
                for a, b in zip(seq[::2], seq[1::2]):
                    q[a], q[b] = b, a
                check(tuple(P), tuple(R), tuple(q), stats)
    assert stats["omitted"] and stats["acyclic"] and stats["cancellation"]
    print("Tree and path identities", stats)


if __name__ == "__main__":
    main()
