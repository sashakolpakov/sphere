"""Check the nine-site substitution with ordered packets and simultaneous comparisons."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_cross_cycle_label_exchanges import reduced_group, s3_homs
from verify_modular_edge_phases import rank
from verify_residue_complements import (
    clock,
    cycles,
    from_cycles,
    inv,
    length,
    mul,
    prefix,
)
from verify_three_active_roles import ids

Y0 = (2, 7, 8, 1, 5, 4, 0, 3, 6)
Z0 = (6, 4, 5, 1, 7, 8, 0, 3, 2)
D0 = (8, 1, 7, 2, 3, 6, 5, 0, 4)


def power(a, r):
    return mul(*([a if r > 0 else inv(a)] * abs(r)))


def inside(t, l, n):
    r = list(range(n))
    for i, j in enumerate(t):
        r[l[i]] = l[j]
    return tuple(r)


def inflate(base, dic, m):
    return tuple(
        m * base[i] + (dic[i][j] if i in dic else j) for i in range(9) for j in range(m)
    )


def rot(s):
    n = len(s)
    a = [tuple(k0 for i in reversed(range(n)) for k0 in (i, i + n))]
    a.extend(
        tuple(
            k0
            for i in row
            for k0 in (3 * n + i, 2 * n + i, 5 * n + (i - 1) % n, 4 * n + i)
        )
        for row in cycles(s)
    )
    return from_cycles(a)


def packet(s, anchors):
    n = len(s)
    m = 6 * n
    a = range(n)
    ind = range(m)
    k = tuple(j + 1 if j % 6 < 5 else 6 * s[j // 6] for j in ind)
    h = [6 * i for i in a]
    p = list(ind)
    ki = inv(k)
    for i in set(a) - set(anchors):
        x = ki[ki[ki[h[i]]]]
        p[x], p[k[x]] = p[k[x]], p[x]
    p = tuple(p)
    q = mul(power(k, 3), p, power(k, -2))
    t = inside(clock(n), h, m)
    assert length(q) + length(mul(p, t)) + length(mul(q, p)) + length(t) == 2 * m - 2
    vi = mul(power(k, 3), t, power(k, -2))
    v = inv(vi)
    b = mul(vi, k, v)
    w = {
        0: power(k, -2),
        1: b,
        2: v,
        3: mul(vi, k),
        4: power(b, 2),
        5: power(k, 3),
        6: power(k, -5),
        7: mul(vi, power(k, 3)),
        8: power(k, -3),
    }
    y = inflate(Y0, {4: inv(q)}, m)
    z = inflate(Z0, {5: p, 8: inv(t)}, m)
    d = inflate(D0, {i: inv(x) for i, x in w.items()}, m)
    assert mul(d, d) == mul(y, d, z)
    f = mul(inv(y), z)
    j = mul(inv(z), d)
    assert len(set(ids(y, z))) == 1
    assert length(y) + length(z) + length(f) == 18 * m - 2
    l = h
    r = [8 * m + x for x in h]
    delta = [2 * m + k[k[x]] for x in h]
    labels = {
        (2 * x if idx < 3 else 2 * j[x] + 1): idx * n + i
        for idx, ls in enumerate((l, r, delta, l, r, delta))
        for i, x in enumerate(ls)
    }
    order = [
        tuple(labels[x] for u in row for x in (2 * u, 2 * u + 1) if x in labels)
        for row in cycles(f)
    ]
    assert from_cycles(order) == rot(s), (order, cycles(rot(s)))
    return y, z, d, f, j, l + r + delta


def rule(s, b, v):
    n = len(s)
    e = b + tuple(2 * n + i for i in v)
    return prefix(e + tuple(3 * n + i for i in inv(e)), rot(s))


def relations(s, b, v, anchors):
    n = len(s)
    a = [i + 1 for i in range(n)]
    words = [(i,) for i in a if i - 1 in anchors]
    words.extend((a[i % n], -a[j % n]) for i, j in enumerate(b))
    words.extend(
        (a[i], -a[(i + 1) % n], a[(j + 1) % n], -a[j]) for i, j in enumerate(v)
    )
    return words


def check(s, b, v, anchors, compare=False):
    n = len(s)
    y, z, d, f, j, sites = packet(s, anchors)
    e = inside(inv(b + tuple(2 * n + i for i in v)), sites, len(y))
    w = mul(inv(y), d)
    yy = mul(y, w, e, inv(w))
    zz = mul(z, e)
    ff = mul(inv(yy), zz)
    assert ff == mul(f, j, inv(e), inv(j), e)
    assert prefix(y, yy) and prefix(z, zz)
    assert (length(ff) + 2 * length(e) == length(f)) == rule(s, b, v)
    if rule(s, b, v):
        assert len(set(ids(yy, zz))) == 1
    if compare:
        small = relations(s, b, v, anchors)
        big = [(i + 1, d[i] + 1, -z[i] - 1) for i in range(len(y))]
        big.extend((x + 1, -e[x] - 1) for x in sites)
        h, r = reduced_group(n, small)
        hh, rr = reduced_group(len(y), big)
        assert len(h) - rank(r) == len(hh) - rank(rr)
        if max(len(h), len(hh)) <= 3:
            assert s3_homs(h, r) == s3_homs(hh, rr)


def chords(s, u, cuts):
    n = len(s)
    b = list(range(2 * n))
    for i, j in enumerate(u):
        if i not in cuts:
            assert s[i] == j
            b[n + i] = j
            b[j] = n + i
    return tuple(b)


def reduced(s, u, v):
    c = clock(len(s))
    h = mul(v, c, inv(v), inv(c))
    return prefix(u, inv(c)) and length(h) == 2 * length(v) and prefix(h, s)


def theorem(s, u, v, cuts):
    n = len(s)
    b = chords(s, u, cuts)
    assert rule(s, b, v) == reduced(s, u, v)
    if not rule(s, b, v):
        return False
    c = clock(n)
    w = relations(s, b, v, [row[0] for row in cycles(s)])
    assert length(u) + length(v) <= length(s)
    if rank(w) < n:
        return False
    assert length(u) + length(v) == length(s)
    d = mul(u, c)
    assert prefix(d, c) and prefix(d, mul(v, c, inv(v)))
    return True


def main():
    rng = Random(1925683)
    stats = Counter()
    for n in range(2, 10):
        for trial in range(14):
            s = tuple(rng.sample(range(n), n))
            t = [rng.choice(row) for row in cycles(s)]
            ends = rng.sample(range(n), n)
            bl = [[] for _ in range(n)]
            for i in ends:
                bl[rng.randrange(n)].append(i)
            for i in range(n):
                bl[i].append(n + i)
            b = from_cycles(bl)
            v = tuple(rng.sample(range(n), n))
            if trial % 3 == 0:
                b = list(range(2 * n))
                i, j = rng.sample(range(n), 2)
                b[i], b[j] = j, i
                b = tuple(b)
                v = tuple(range(n))
            check(s, b, v, t, trial % 6 == 0)
            stats["general"] += 1
    for n in range(2, 6):
        for u in permutations(range(n)):
            for cuts in product(*cycles(u)):
                for j in (cuts, cuts[::-1]):
                    step = inside(clock(len(j)), j, n)
                    s = mul(u, step)
                    for v in (tuple(range(n)), tuple(rng.sample(range(n), n))):
                        stats["path"] += 1
                        theorem(s, u, v, cuts)

    good = [
        ((3, 2, 4, 1, 0), (4, 2, 1, 3, 0), (0, 2, 1, 4, 3)),
        ((4, 1, 3, 5, 2, 0), (5, 1, 3, 2, 4, 0), (0, 1, 3, 2, 5, 4)),
        ((2, 1, 3, 0), (0, 1, 3, 2), (0, 1, 3, 2)),
    ]
    for s, u, v in good:
        cuts = [i for i in range(len(s)) if u[i] != s[i] or i == u[i]]
        assert len(cuts) == len(cycles(u))
        b = chords(s, u, cuts)
        assert theorem(s, u, v, cuts)
        a = [row[0] for row in cycles(s)]
        assert reduced_group(len(s), relations(s, b, v, a)) == ([], [])
        check(s, b, v, a, True)
        stats["two_kinds"] += 1
    print(dict(stats))


if __name__ == "__main__":
    main()
