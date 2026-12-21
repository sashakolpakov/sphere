"""Verify arbitrary local turns, parity, noncrossing optima and (1)."""

from collections import Counter
from itertools import permutations, product

from verify_leaf_decode import odd_leaf_cycle
from verify_signed_dual_pair import (
    components,
    count,
    cycle_names,
    inv,
    mul,
    pairing_family,
    plane,
    rank,
    signed_words,
)
from verify_universal_signed_matching import encode


def cycles(p):
    for orbit in components(p):
        start = min(orbit)
        cyc = [start]
        while p[cyc[-1]] != start:
            cyc.append(p[cyc[-1]])
        yield tuple(cyc)


def turns(K):
    blocks = list(cycles(K))
    for perm in product(*(permutations(block) for block in blocks)):
        phi = list(range(len(K)))
        for b, images in zip(blocks, perm, strict=True):
            for i, j in zip(b, images, strict=True):
                phi[i] = j
        yield tuple(phi)


def ports(K):
    return [tuple(j for i in c for j in (2 * i, 2 * i + 1)) for c in cycles(K)]


def form(x, y, orders, D):
    DI = inv(D)
    value = len(set(x) & set(y))
    for order in orders:
        s = 0
        for p in order:
            u = DI[p // 2] if p % 2 else p // 2
            value += s * (u in y)
            s += int(u in x)
        assert s % 2 == 0
    return value % 2


def crossings(orders, phi):
    cross = []
    for order in orders:
        pos = {x: i for i, x in enumerate(order)}
        edges = []
        for p in order[1::2]:
            i = p // 2
            a, b = sorted((pos[p], pos[2 * phi[i]]))
            for c, d, j in edges:
                if a < c < b < d or c < a < d < b:
                    cross.append((i, j))
            edges.append((a, b, i))
    return cross


def check(K, D, stats, N=None):
    n = len(K)
    assert plane(K, inv(D))
    orders = ports(K)
    Kd = mul(K, D)
    Kinv = inv(K)
    b = n - count(K) + 1
    kl = cycle_names(K)
    base = [*cycles(D), *cycles(Kd)]
    assert len(base) == b + 1
    assert rank([[int(i in w) for i in range(n)] for w in base], 2) == b
    assert not any(form(x, y, orders, D) for x in base for y in base)
    if N:
        Q = mul(D, N, inv(D))
        G = mul(N, K, Q)
        o = len(list(components(K, N, Q)))
        assert count(G) == count(K) == n // 2 + o
        rows = []
        for i, j in signed_words(N):
            row = [0] * n
            for u in [i, j, D[i], D[j]]:
                row[kl[u]] += 1
            rows.append(row)
        assert rank(rows, 2) == n // 2 - 1
    best = nc = 0
    witness = []
    for phi in turns(K):
        C = mul(phi, D)
        c = count(C)
        if N:
            assert len(list(components(C, N))) == 1
            assert n // 2 - c + 1 == o + b - c
            assert mul(phi, Q, inv(phi)) == mul(C, N, inv(C))
        cross = crossings(orders, phi)
        prefix = count(phi) + count(mul(phi, Kinv)) == n + count(K)
        assert prefix == (not cross)
        if prefix:
            x = len(list(components(D, phi)))
            y = len(list(components(Kd, mul(K, inv(phi)))))
            assert c == x + y - 1
            nc = max(nc, c)
        if c > best:
            best = c
            witness = []
        if c == best:
            witness.append((phi, C, cross))
        stats["turns"] += 1
    assert nc == best
    assert max(count(D), count(Kd)) <= best <= b
    for phi, C, cross in witness:
        for cyc in cycles(C):
            assert len({kl[i] for i in cyc}) == len(cyc)
        if not cross:
            continue
        stats["crossing_optima"] += 1
        cc = cycle_names(mul(D, phi))
        groups = {}
        for i, j in cross:
            assert cc[i] != cc[j]
            groups.setdefault(tuple(sorted((cc[i], cc[j]))), []).append((i, j))
        for pairs in groups.values():
            assert len(pairs) % 2 == 0
            (a, b1), (c, d) = pairs[:2]
            assert kl[a] != kl[c]
            new = list(phi)
            new[a], new[b1] = new[b1], new[a]
            assert count(mul(new, D)) == best - 1
            new[c], new[d] = new[d], new[c]
            assert count(mul(new, D)) == best
            assert len(crossings(orders, new)) < len(cross)
    stats["cases"] += 1
    stats["balanced"] += int(bool(N))
    stats["improved"] += int(max(count(D), count(Kd)) < best)
    stats["positive_deficit"] += int(best < b)


if __name__ == "__main__":
    stats = Counter()
    for r in range(2, 4):
        n = 2 * r
        a = tuple((i + 1) % n for i in range(n))
        b = tuple(i if i in (0, n - 1) else i + 1 if i % 2 else i - 1 for i in range(n))
        c = tuple(i ^ 1 for i in range(n))
        for F, D, N in (pairing_family(r), encode(a, b, c, 0), encode(b, a, c, 0)):
            for ft in (F, mul(N, F, N)):
                K = mul(N, ft, N, inv(D))
                check(K, D, stats, N)
        if r % 2:
            K, N, D = odd_leaf_cycle(r)
            check(K, D, stats, N)
        K = tuple((i + 1) % r if i < r else r + (i - 1) % r for i in range(n))
        D = tuple((i + r) % n for i in range(n))
        check(K, D, stats)
    # Two extra coefficient components with all K sites fixed.
    K, N, D = odd_leaf_cycle(3)
    for _ in range(2):
        m = len(K)
        a, b = 0, N[0]
        t = list(D) + [D[a], D[b]]
        t[a], t[b] = m, m + 1
        D = tuple(t)
        N += (m + 1, m)
        K += (m, m + 1)
        check(K, D, stats, N)
    # A loop paired with a bridge admits three circuits at once.
    K = (1, 0, 3, 2)
    D = (2, 0, 1, 3)
    check(K, D, stats)
    assert stats["improved"]
    assert stats["crossing_optima"] > 0 and stats["positive_deficit"] > 0
    print(stats)
