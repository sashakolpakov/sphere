"""Verify square determinant estimates, equality suppression and block seeds."""

from itertools import combinations
from math import prod
from random import Random

from verify_higher_roots import det, orbits, size
from verify_ternary_cubic import cycles, mul, perm
from verify_ternary_cubic import inv as inverse


def rows(p):
    return list(cycles(p))


def rank(v):
    piv = {}
    for x in v:
        while x and x.bit_length() in piv:
            x ^= piv[x.bit_length()]
        if x:
            piv[x.bit_length()] = x
    return len(piv)


def c(p):
    return size(p)


def check(d, s, t):
    n = len(d)
    z = mul(d, s)
    w = mul(inverse(s), d)
    v = mul(inverse(s), inverse(s))

    if orb(z, w) != 1 or c(z) + c(w) + c(mul(d, d)) != n + 2:
        return None
    r = orb(z, v)
    g = (n + 2 * r - c(z) - c(w) - c(v)) // 2
    sr = rows(s)
    dr = rows(d)
    idx = [0] * n
    for i, sites in enumerate(sr):
        for j in sites:
            idx[j] = i
    m = len(sr)
    h = sum(len(row) % 2 == 0 for row in sr)
    a = []
    for row in dr:
        if len(row) % 2:
            continue
        x = [0] * m
        for l, j in enumerate(row):
            x[idx[j]] += (-1) ** l
        a.append(x)
    e = len(a)
    o = len(dr) - e
    assert 2 * e + o == m + h - 2 * (r - 1) + 2 * g
    even = [i for i in range(m) if not len(sr[i]) % 2]
    assert rank([sum((row[i] % 2) << i for i in even) for row in a]) <= h - r + 1
    M = [
        [
            int(i == j) + int(j == d[i]) - int(idx[i] == idx[j]) * t[idx[i]]
            for j in range(n)
        ]
        for i in range(n)
    ]
    total = 0
    for I in combinations(range(m), e):
        df = det([[row[i] for i in I] for row in a])
        total += (
            df
            * df
            * prod(abs(t[i] if i in I else t[i] * len(sr[i]) - 2) for i in range(m))
        )
    vol = abs(det(M))
    assert vol * (1 << m) >= total * (1 << (o + e))
    if vol == 1:
        assert (
            h == r - 1
            and g == 0
            and all(
                abs(len(row) * t[i] - 2) == 1 + (len(row) % 2 == 0)
                for i, row in enumerate(sr)
            )
        )
        return (n, h, g)
    return 0


def strict():
    rng = Random(146)
    seen = set()
    for n in [2, 3, 4, 5, 6, 7, 8, 9]:
        for _ in range(900):
            d = tuple(rng.sample(range(n), n))
            s = tuple(rng.sample(range(n), n))
            t = [rng.choice([-1, 1 if len(c) > 2 else len(c) + 2]) for c in rows(s)]
            if y := check(d, s, t):
                seen.add(y)
    print("Verified cycle counts and determinant estimates", sorted(seen))


def orb(*p):
    return len(orbits(*p))


def test(d, s, t):
    z = mul(d, s)
    w = mul(inverse(s), d)
    v = mul(inverse(s), inverse(s))
    n = len(d)

    if orb(z, w) != 1 or c(z) + c(w) + c(mul(d, d)) != n + 2:
        return
    sr = rows(s)
    k = [0] * n
    for j, l in enumerate(sr):
        for i in l:
            k[i] = j
    mtx = [
        [int(i == j) + int(d[i] == j) - int(k[i] == k[j]) * t[k[i]] for j in range(n)]
        for i in range(n)
    ]
    k0 = [j for j, l in enumerate(sr) if len(l) * t[j] == 2]
    if not k0:
        return
    keep = [i for i in range(n) if k[i] not in k0]
    if any(set(l).isdisjoint(keep) for l in rows(z)):
        assert det(mtx) == 0
        return

    def first(i):
        j = z[i]
        while j not in keep:
            j = z[j]
        return keep.index(j)

    zz = tuple(first(i) for i in keep)
    ss = tuple(keep.index(s[i]) for i in keep)
    dd = mul(zz, inverse(ss))
    vv = mul(inverse(ss), inverse(ss))
    mm = [
        [
            int(i == j) + int(dd[i] == j) - int(k[a] == k[b]) * t[k[a]]
            for j, b in enumerate(keep)
        ]
        for i, a in enumerate(keep)
    ]
    assert abs(det(mtx)) == abs(det(mm))
    assert orb(zz, vv) == orb(z, v) and c(z) == c(zz) and c(mul(z, v)) == c(mul(zz, vv))
    r = orb(z, v)
    g = (n + 2 * r - c(z) - c(w) - c(v)) // 2
    eta = c(mul(dd, dd)) - c(vv) + 2 * (r - orb(zz, ss)) - 2 * g
    assert eta >= 0
    if abs(det(mm)) == 1:
        assert g == eta == 0
        return 1


strict()
rng = Random(74)
cnt = 0
for n in [3, 4, 5, 6, 7, 8, 9, 10]:
    for _ in range(1200):
        d = tuple(rng.sample(range(n), n))
        s = tuple(rng.sample(range(n), n))
        t = [2 if len(l) == 1 else 1 for l in rows(s)]
        if test(d, s, t):
            cnt += 1
print("Suppression and retention verified", cnt)


def seeds(k, z):
    n = len(k)
    triples = [(i, k[i], z[i]) for i in range(n)]
    arrows = {}
    for row in triples:
        if len(set(row)) == 2:
            a = next(i for i in row if row.count(i) == 2)
            b = next(i for i in row if i != a)
            assert a not in arrows and b not in arrows.values()
            arrows[a] = b
    known = set()
    used = 0
    for i in sorted(arrows, key=lambda a: a in arrows.values()):
        if i in known:
            continue
        used += 1
        while i not in known:
            known.add(i)
            if i not in arrows:
                break
            i = arrows[i]
    assert 2 * used <= len(known)
    if not used:
        known.add(0)
        used = 1
    while len(known) < n:
        a, b, c = next(r for r in triples if set(r) & known and set(r) - known)
        assert len({a, b, c}) == 3
        if len({a, b, c} - known) == 2:
            used += 1
        known.update([a, b, c])
    assert used <= n // 2 + 1


def cubic():
    rng = Random(564)
    seen = set()
    for n in range(2, 16):
        for j in range(700):
            z = tuple(rng.sample(range(n), n))
            if j < 400:
                k = perm(n, *(tuple(range(i, i + 3)) for i in range(0, n - 2, 3)))
            else:
                k = tuple(rng.sample(range(n), n))
            if len(orbits(k, z)) != 1:
                continue
            m = [
                [int(i == u) + int(k[i] == u) - int(z[i] == u) for u in range(n)]
                for i in range(n)
            ]
            if det(m) != 1:
                continue
            seeds(k, z)
            if mul(k, k, k) != tuple(range(n)):
                continue
            y = mul(k, k, inverse(z), inverse(k))
            if c(y) + c(z) + c(mul(inverse(y), z)) != n + 2:
                continue
            assert len(orbits(y, z)) == 1
            assert c(z) + c(k) + c(mul(z, inverse(k))) == n + 2
            assert 3*(c(y)+c(z)) <= 2*n+6
            seen.add(any(k[i] == i for i in range(n)))
    assert seen == {True, False}
    print("Order-three equality and lift seed counts agree.")


cubic()
