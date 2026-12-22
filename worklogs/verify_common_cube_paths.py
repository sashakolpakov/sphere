"""Check the common pieces, offsets at both ends and binary flow obstruction."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_binary_four_return_rank import rank
from verify_two_hub_rotations import c, cyc, inv, mul, orbs
from verify_two_prefixes_one_cubic_pin import prefix


def parts(z, w):
    succ = {i: j for i, j in enumerate(z) if j == w[i]}
    paths = []
    for i in sorted(set(range(len(z))) - set(succ.values())):
        path = [i]
        while path[-1] in succ:
            path.append(succ[path[-1]])
        paths.append(tuple(path))
    both = [a for a in orbs(z) if all(i in succ for i in a)]
    return both + paths, len(both)


def record(u, z, edges):
    where = {i: j for j, e in enumerate(edges) for i in e}
    starts = {e[0] for e in edges}
    at = {}
    words = []
    for cycle in orbs(z):
        j = next(t for t, x in enumerate(cycle) if x in starts)
        word = [where[i] for i in cycle[j:] + cycle[:j] if i in starts]
        for i in cycle:
            at[i] = len(words)
        words.append(word)
    induced = tuple(at[u[edges[e[0]][0]]] for e in words)
    vertices = []
    for b in orbs(induced):
        v = [words[i] for i in b]
        assert len(v) in (1, 3)
        vertices.append(v)
    return vertices


def decode(vertices, edges, offsets):
    result = {}
    for v in vertices:
        cycles = [[i for e in block for i in edges[e]] for block in v]
        for x, y in zip(cycles, cycles[1:] + cycles[:1], strict=True):
            shift = next(offsets)
            result.update(zip(x, y[shift:] + y[:shift], strict=True))
    return result


def check(u, w, T, opts, stats):
    Z, W = mul(u, u, u), mul(w, w, w)
    edges, a = parts(Z, W)
    d = len(edges) - a
    assert d == sum(x != y for x, y in zip(Z, W, strict=True))
    n = len(u)
    assert sorted(x for e in edges for x in e) == list(range(n))
    rows = []
    for p, z in ((u, Z), (w, W)):
        vertices = record(p, z, edges)
        for v in vertices:
            rows.append(sum(1 << e for b in v for e in b))
        offsets = []
        for v in vertices:
            for x, y in zip(v, v[1:] + v[:1], strict=True):
                offsets.append(
                    [i for j in y for i in edges[j]].index(p[edges[x[0]][0]])
                )
        actual = decode(vertices, edges, iter(offsets))
        assert tuple(map(actual.get, range(n))) == p
    assert rank(rows) == len(rows) - 1
    b0 = a - rank([r % (1 << a) for r in rows])
    assert len(edges) - rank(rows) <= b0 + d
    stats["both kinds"] += int(a > 0 and d > 0)
    stats["flows"] += int(b0 > 0)
    for P in opts:
        R = mul(w, w, P, inv(u), inv(u))
        if R not in opts:
            continue
        Q = mul(inv(T), R)
        assert mul(W, P) == mul(u, Q, u, u)
        p, q = n - c(P), n - c(Q)
        assert d <= 2 * (p + q)
        rel = [1] + [
            (1 << u[i]) ^ (1 << u[u[i]]) ^ (1 << w[P[i]]) ^ (1 << w[w[P[i]]])
            for i in range(1, n)
        ]
        if rank(rel) == n:
            assert b0 <= min(p, q)
            stats["binary passes"] += 1
        if b0:
            stats["tested restrictions"] += 1
            for mask in range(1, 1 << a):
                if any((mask & r).bit_count() % 2 for r in rows):
                    continue
                y = sum(1 << x for j, e in enumerate(edges) if mask >> j & 1 for x in e)
                left = [(y & r).bit_count() % 2 for r in rel]
                right = [(y >> i ^ y >> P[i]) & 1 for i in range(n)]
                assert not left[0] and left[1:] == right[1:]
                assert all(
                    right[i] == ((y >> u[Q[u[u[i]]]] ^ y >> u[u[u[i]]]) & 1)
                    for i in range(n)
                )


def main():
    stats = Counter()
    rng = Random(7241)
    for n in range(1, 16):
        I = tuple(range(n))
        T = cyc(n, I)
        opts = {p for p in permutations(I) if prefix(p, T)} if n <= 7 else set()
        tails = (
            permutations(I[1:])
            if n <= 7
            else (rng.sample(I[1:], n - 1) for _ in range(300))
        )
        for tail in tails:
            u = (0, *tail)
            check(u, mul(u, inv(T)), T, opts, stats)
    assert all(stats.values())
    print(stats)


if __name__ == "__main__":
    main()
