"""Check pinned basis deletion, its dual tree and turn forest."""

from collections import Counter
from itertools import combinations, permutations, product
from random import Random

from verify_two_hub_rotations import c, inv, mul, o, orbs, plane

SYM = tuple(permutations(range(3)))


def components(parts):
    return {i: j for j, w in enumerate(parts) for i in w}


def independent(words):
    base = {}
    for word in words:
        x = Counter(word)
        for i in sorted(set(word).union(base)):
            if x[i] % 3 and i in base:
                y = base[i]
                a = x[i] * y[i] % 3
                for j, z in y.items():
                    x[j] -= a * z
        pivot = min((j for j, t in x.items() if t % 3), default=None)
        if pivot is None:
            return False
        base[pivot] = x
    return True


def returns(P, I):
    enum = {x: i for i, x in enumerate(I)}
    out = []
    for i in I:
        j = P[i]
        while j not in enum:
            j = P[j]
        out.append(enum[j])
    return tuple(out)


def forest(a, w, stats):
    n = len(a)
    q = c(a)
    assert n == 3 * q - 2
    z = components(orbs(a))
    turn = [(z[i], z[w[i]]) for i in range(n)]
    edges = {v: j for j, v in enumerate(sorted(set(turn)))}
    m = len(edges)
    parent = list(range(q + m))

    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for j, row in enumerate(orbs(w)):
        for i in row:
            u = root(j)
            v = root(q + edges[turn[i]])
            assert u != v
            parent[u] = v
    assert len({root(x) for x in parent}) == m - 2 * q + 2
    anchor = next(i for i in range(n) if i == w[i])
    seen = {z[anchor]}
    seeds = 0
    while len(seen) < q:
        more = {z[w[w[i]]] for i, (u, v) in enumerate(turn) if u in seen and v in seen}
        if more - seen:
            seen |= more
        else:
            seen.add(next(v for u, v in turn if u in seen and v not in seen))
            seeds += 1
    assert seeds <= m - 2 * q + 1
    stats["requires seeds" if seeds else "generated"] += 1


def accepts(words, labels):
    for word in words:
        x = SYM[0]
        for i in word:
            x = mul(x, labels[i])
        if x != SYM[0]:
            return False
    return True


def check(a, W, stats):
    n = len(a)
    b = mul(inv(W), a, W)
    w = mul(W, a, inv(W))
    assert plane(a, b) and o(a, b) == 1
    assert plane(a, w) and o(a, w) == 1
    q = c(a)
    labels = components(orbs(a))
    rows = orbs(W)
    words = [tuple(labels[i] for i in row) for row in rows]
    L = mul(a, W, inv(a))
    joint = components(orbs(W, L))
    count = 0
    for basis in combinations(range(len(rows)), q):
        chosen = [words[j] for j in basis]
        if not independent(chosen):
            continue
        count += 1
        assert o(W, L) == 1 + len(rows) - q and plane(W, L)
        assert 1 in map(len, chosen)
        tree = set(range(len(rows))) - set(basis)
        while tree:
            ends = {j: (joint[rows[j][0]], joint[a[rows[j][0]]]) for j in tree}
            deg = Counter(u for edge in ends.values() for u in edge)
            leaf = next(u for u, d in deg.items() if d == 1)
            j = next(j for j, edge in ends.items() if leaf in edge)
            tree.remove(j)
        keep = sorted(i for j in basis for i in rows[j])
        A, B, U, V = (returns(X, keep) for X in (a, b, W, w))
        assert B == mul(inv(U), A, U)
        assert V == mul(U, A, inv(U))
        assert c(A) == c(a) and plane(A, B) and o(A, B) == 1
        assert plane(A, V) and o(A, V) == 1
        M = mul(A, U, inv(A))
        assert plane(U, M) and o(U, M) == 1
        forest(A, U, stats)
        restored = {i: keep[U[j]] for j, i in enumerate(keep)}
        for i in keep:
            h = i
            for _ in range(n):
                j = a[h]
                assert restored.setdefault(j, w[restored[h]]) == w[restored[h]]
                h = j
                if h == i:
                    break
        assert tuple(restored[i] for i in range(n)) == W
        if len(keep) < n:
            stats["proper"] += 1
            if q <= 4 and stats["S3 tests"] < 50000:
                for assignment in product(SYM, repeat=q):
                    stats["S3 tests"] += 1
                    assert accepts(chosen, assignment) == accepts(words, assignment)
    stats["bases"] += count
    stats["charts"] += 1


def joined(A, B, C):
    """Merge one A and one B cycle as in the single-pin comparison."""
    n = len(A)
    h = 3 * n
    a = list(A) + [n + i for i in B] + [2 * n + i for i in C] + [h]
    a[h], a[inv(A)[0]], a[n + inv(B)[0]] = 0, n, h
    return tuple(a), tuple((i + n) % h for i in range(h)) + (h,)


def main():
    stats = Counter()
    rng = Random(917)
    for n in range(1, 8):
        T = tuple(range(1, n)) + (0,)
        for _ in range(30):
            # Pairwise connected plane triples with one full entry.
            pools = []
            for __ in range(2):
                while True:
                    P = tuple(rng.sample(range(n), n))
                    if plane(T, P):
                        break
                pools.append(P)
            if o(*pools) == 1:
                assert plane(*pools)
                check(*joined(T, *pools), stats)
            check(*joined(T, T, pools[0]), stats)
    for n in range(4):
        h = 3 * n + 1
        W = tuple(i - i % 3 + (i + 1) % 3 for i in range(3 * n)) + (3 * n,)
        for _ in range(500):
            a = tuple(rng.sample(range(h), h))
            b = mul(inv(W), a, W)
            if plane(a, b) and o(a, b) == 1:
                check(a, W, stats)
    assert stats["proper"] and stats["S3 tests"]
    assert stats["generated"] and stats["requires seeds"]
    print(stats)


if __name__ == "__main__":
    main()
