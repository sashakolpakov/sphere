"""Check the two medial graphs, propagation and graphic ranks on partitions."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb
from random import Random

from verify_four_cycle_kernel import valid
from verify_residue_complements import cycles, inv, mul
from verify_two_hub_rotations import cyc


def wheel(k):
    p = cyc(
        4 * k,
        tuple(range(0, 2 * k, 2)),
        *((2 * i + 1, 2 * k + 2 * ((i - 1) % k) + 1, 2 * k + 2 * i) for i in range(k)),
    )
    e = tuple(i ^ 1 for i in range(4 * k))
    return p, mul(p, e), e


def vec(pair):
    v, w = pair
    return (1 << v) ^ (1 << w)


def rank(cols):
    pivots = {}
    for a in cols:
        while a:
            k = a.bit_length()
            if k not in pivots:
                pivots[k] = a
                break
            a ^= pivots[k]
    return len(pivots)


def block(sets, stats):
    colors = set(sets)
    t = rank(w for v in sets.values() for w in v)
    d = sum(rank(v) for v in sets.values()) - t
    beta = 0
    for j in range(len(sets) + 1):
        for z in combinations(sets, j):
            first = rank(w for label in z for w in sets[label])
            second = rank(w for label in colors.difference(z) for w in sets[label])
            beta += Fraction(first + second - t, (len(sets) + 1) * comb(len(sets), j))
    assert 5 * beta >= d
    stats["positive projection"] += d > 0
    return beta, d


def even_subspaces(stats):
    even = [x for x in range(1, 16) if x.bit_count() % 2 == 0]
    for k in range(1, 4):
        for b in combinations(even, k):
            d = rank(b)
            prob = sum(
                Fraction(1, 5 * comb(4, v.bit_count()))
                for v in range(16)
                if any((v & w).bit_count() % 2 for w in b)
            )
            assert 5 * prob >= d
            stats["even bases"] += d == k


def setup(p, r, w):
    assert valid(p, r, w)
    assert all(len(set(z).intersection(t)) <= 1 for z in cycles(p) for t in cycles(r))
    n = len(p)
    m = n // 2
    e = mul(inv(p), r)
    assert e == tuple(i ^ 1 for i in range(n))
    x, y = mul(inv(p), w), mul(inv(r), w)
    g = [(i // 2, j // 2) for i, j in enumerate(inv(p))]
    h = [(i // 2, j // 2) for i, j in enumerate(x)]
    assert g == [(i // 2, j // 2) for i, j in enumerate(inv(r))]
    assert h == [(i // 2, j // 2) for i, j in enumerate(y)]
    for i, j in cycles(w):
        assert g[i][1] == h[j][1] and g[j][1] == h[i][1]
    assert rank(vec(g[i]) ^ vec(g[j]) for i, j in cycles(w)) == m - 1
    return g, h


def decode(g, h, w, owner, local, ordered, rng):
    m = len(owner)
    phi = rng.sample(range(m), m)
    table = defaultdict(set)
    for v, u in h:
        table[phi[v]].add(phi[u])
        table[phi[u]].add(phi[v])
    names = {}
    rev = {}
    earlier = set()
    roots = 0
    for z in ordered:
        walk = defaultdict(list)
        for i, j in cycles(w):
            for k, l in ((i, j), (j, i)):
                if k in local:
                    if owner[h[k][0]] != z:
                        continue
                    a, b = h[k]
                    p, q = None, None
                elif (
                    all(owner[v] == z for v in g[k])
                    and all(owner[v] in earlier for v in g[l])
                    and owner[g[l][0]] == owner[g[l][1]]
                ):
                    a, b = g[k]
                    q, p = g[l]
                else:
                    continue
                walk[a].append((b, p, q))
                walk[b].append((a, q, p))
        for root, t in enumerate(owner):
            if t != z or root in names:
                continue
            roots += 1
            names[root] = phi[root]
            rev[phi[root]] = root
            path = [root]
            for a in path:
                for b, p, q in walk[a]:
                    if b in names:
                        continue
                    u = a
                    if p is not None:
                        assert phi[p] in table[names[a]]
                        v = rev[phi[p]]
                        assert owner[v] in earlier and ((v, q) in g or (q, v) in g)
                        u = q
                    assert phi[b] in table[names[u]]
                    names[b] = phi[b]
                    rev[phi[b]] = b
                    path.append(b)
        earlier.add(z)
    assert all(names[i] == phi[i] for i in names) and len(names) == m
    return roots


def test(p, r, w, owner, rng, stats):
    g, h = setup(p, r, w)
    m = len(owner)
    cut = {i for i, (u, v) in enumerate(g) if owner[u] != owner[v]}
    groups = defaultdict(lambda: defaultdict(list))
    local = set()
    pairs = Counter()
    for i, j in cycles(w):
        if i in cut or j in cut:
            continue
        a, b = owner[g[i][0]], owner[g[j][0]]
        if a == b:
            local.update((i, j))
        else:
            pairs[tuple(sorted((a, b)))] += 1
            groups[a][b].append(vec(g[i]))
            groups[b][a].append(vec(g[j]))
    ell = len(local) // 2
    s = len(cut)
    a = rank(vec(h[j]) for j in local)
    total = rank(
        [vec(h[j]) for j in local]
        + [v for d in groups.values() for z in d.values() for v in z]
    )
    assert a >= ell - 1 and total >= m - s - 1
    b, d = 0, 0
    for v in groups.values():
        beta, extra = block(v, stats)
        b += beta
        d += extra
    small = sum(t <= 3 for t in pairs.values())
    assert d >= small - ell - s - 1
    assert 3 * d >= 4 * len(pairs) - m - 2 * ell - 3 * s - 3
    seen = Fraction(0)
    for z in set(owner):
        d = groups[z]
        fixed = [vec(h[j]) for j in local if owner[h[j][0]] == z]
        for j in range(len(d) + 1):
            for y in combinations(d, j):
                seen += Fraction(
                    rank(fixed + [u for l in y for u in d[l]]),
                    (len(d) + 1) * comb(len(d), j),
                )
    assert 2 * seen >= total + max(a, b)
    order = rng.sample(sorted(set(owner)), len(set(owner)))
    roots = decode(g, h, w, owner, local, order, rng)
    available = [vec(h[i]) for i in local]
    for i, t in enumerate(order):
        available.extend(u for l in order[:i] for u in groups[t][l])
    assert roots == m - rank(available)
    stats["partitions"] += 1


if __name__ == "__main__":
    rng = Random(465)
    stats = Counter()
    strict = (1, 0, 7, 19, 16, 17, 12, 2, 14, 13, 15, 18, 6, 9, 8, 10, 4, 5, 11, 3)
    even_subspaces(stats)
    p, r, q = wheel(5)
    test(p, r, strict, (0, 0, 0, 0, 1, 2, 2, 0, 1, 2), rng, stats)
    assert stats["positive projection"] > 0
    for k in (4, 5, 7, 8):
        u, v, q = wheel(k)
        for w in [strict, q] if k == 5 else [q]:
            for _ in range(50):
                z = rng.randrange(2, 7)
                owner = rng.sample([i % z for i in range(2 * k)], 2 * k)
                test(u, v, w, owner, rng, stats)
    for k in range(3, 15):
        u, v, q = wheel(k)
        g = [(i // 2, j // 2) for i, j in enumerate(inv(u))]
        for _ in range(20):
            d = defaultdict(list)
            col = rng.randrange(2, 8)
            for link in g:
                if rng.randrange(5):
                    d[rng.randrange(col)].append(vec(link))
            block(d, stats)
            stats["sampled labelings"] += 1
    print(dict(stats))
