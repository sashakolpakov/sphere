"""Check local mixed-run characters and counting steps with rightmost-first products."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_wheel_six import cyc, inv, mul, perm, rank


def rims(s, order, mixed_sign):
    """Multiple cyclic lists are allowed to isolate the interior identities."""
    m = len(s)
    f = []
    for i in range(m):
        v = order[i]
        r = mixed_sign.get(v, 0)
        f.append(tuple((1 + (r + j) % 3) * m + v for j in range(3)))
    return perm(
        4 * m,
        [(i, f[i][0]) for i in range(m)] + [(f[i][1], f[s[i]][2]) for i in range(m)],
    )


def characters(h, twist):
    """Realize terminal triples in cyclic patches by constructing BOTH edge lists.

    Each patch is disjoint from the defects; the hub can have several cycles.
    """
    n = 2 * h
    m = 4 * n
    jset = range(n)

    def sign(j):
        return 1 if j < h else -1

    d = tuple((j // h) * h + (j + sign(j)) % h for j in jset)
    di = inv(d)
    p = tuple((j + h) % n for j in jset)
    assert mul(p, d, p) == di
    t = perm(n, [(j, h + twist[j]) for j in range(h)])
    e, k, o = [tuple(i * n + j for j in jset) for i in (1, 2, 3)]
    l = [None] * m
    s = [None] * m
    sg = {}

    def put(x, y, eps):
        if eps < 0:
            x, y = y, x
        assert s[x] is None
        s[x] = y

    for j in jset:
        l[j], l[e[j]], l[k[j]], l[o[j]] = e[j], k[j], p[j], o[t[j]]
        sg[j] = sign(j)
        sg[e[j]] = sg[k[j]] = -sign(j)
        put(j, d[j], sign(j))
        put(o[j], e[j], sign(j))
        put(e[j], k[di[j]], sign(j))
        put(k[j], o[t[p[j]]], sign(j))
    assert sorted(s) == list(range(m))
    assert sorted(l) == list(range(m))
    # Read off the actual old and switched wheels independently.
    old = rims(s, range(m), {})
    new = rims(s, l, sg)
    tau = mul(old, new)
    assert mul(new, old) == tau and all(i != v for i, v in enumerate(tau))
    bank = [min(i, old[i], new[i], tau[i]) for i in range(4 * m)]
    assert set(Counter(bank).values()) == {4}
    unselected = [bank[(2 if sign(j) > 0 else 3) * m + k[j]] for j in jset]
    for j in jset:
        assert unselected[j] == unselected[p[j]]
        visits = sorted(i % m for i in range(m, 4 * m) if bank[i] == unselected[j])
        assert visits == sorted([k[j], k[p[j]], o[t[j]], o[t[p[j]]]])
    words = [[bank[q * m + v] for q in (1, 2, 3)] for v in range(m)]
    assert rank(words) <= m - h
    for pair in cyc(mul(p, d)):
        a = tuple(int(j in pair) for j in jset)
        z = tuple(a[j] ^ a[p[j]] for j in jset)
        bits = Counter()
        for j in jset:
            assert a[di[j]] == a[p[j]]
            bits[bank[j]] = z[j]
            bits[bank[e[j]]] = a[j]
            bits[bank[k[j]]] = a[p[j]]
            bits[unselected[j]] = z[j]
            bits[bank[o[j]]] ^= z[j]
        assert any(bits.values())
        assert all(sum(bits[i] for i in row) % 2 == 0 for row in words)


def interior(h):
    """Choose four parallel runs with t alternating between two involutions."""
    m = 4 * h
    s = tuple(4 * ((i // 4 + 1) % h) + (i % 4) for i in range(m))
    t = tuple(i ^ (1 + (i // 4) % 2) for i in range(m))
    old = rims(s, range(m), {})
    new = rims(s, t, {})
    tau = mul(old, new)
    assert mul(new, old) == tau and all(i != v for i, v in enumerate(tau))
    r = mul(inv(s), t, s, t)
    assert mul(r, r) == tuple(range(m))
    assert mul(r, t) == mul(t, r)
    assert all(new[2 * m + i] == old[2 * m + r[i]] for i in range(m))
    for x in range(m):
        starts = {x, r[x], t[x], t[r[x]]}
        ends = {s[i] for i in starts}
        val = [False] * (4 * m)
        for i in range(m):
            val[i] = val[m + i] = (i in starts) ^ (i in ends)
            val[2 * m + i] = val[3 * m + s[i]] = i in starts
        assert any(val)
        for i in range(4 * m):
            assert val[old[i]] == val[new[i]] == val[i]
        assert all(not (val[m + i] ^ val[2 * m + i] ^ val[3 * m + i]) for i in range(m))


def local_swap(h):
    # Two exact mixed pieces with opposite signs, then change just the hub order.
    m = 2 * h
    s = tuple(h * (v // h) + (v + 1) % h for v in range(m))
    sg = {v: 1 if v < h else -1 for v in range(m)}
    l = tuple(h * (v // h) + (v - 2 * sg[v]) % h for v in range(m))
    old = rims(s, range(m), {})
    new = rims(s, l, sg)
    tau = mul(old, new)
    assert mul(new, old) == tau and all(i != v for i, v in enumerate(tau))
    for cut in (False, True):
        u = mul(inv(s), perm(m, [(0, h)] if cut else []))
        assert len(cyc(u)) == (1 if cut else 2)
        g = perm(4 * m, cyc(u) + [(i + m, i + 2 * m, i + 3 * m) for i in range(m)])
        f = mul(g, old)
        d = inv(f)[:m]
        dp = tuple(tau[i] for i in d)
        c = tau[:m]
        a, b = list(d), list(dp)
        neg = {i for i in range(m) if g[d[i]] not in dp}
        assert len(neg) == h
        for i in neg:
            a[i], b[i] = b[i], a[i]
        f0 = mul(
            f, perm(4 * m, [(i, c[i]) for i in neg] + [(d[i], dp[i]) for i in neg])
        )
        failures = [
            i
            for i in range(m)
            if (g[a[u[i]]], g[b[u[i]]], g[c[i]]) != (f0[i], f0[c[i]], f0[b[u[i]]])
        ]
        assert len(failures) <= 2 * cut

        def complete(source, target, f0=f0, cut=cut):
            vals = [target.index(f0[i]) if f0[i] in target else -1 for i in source]
            missing = list(set(range(m)) - set(vals))
            assert len(missing) <= 2 * cut
            return tuple(i if i >= 0 else missing.pop() for i in vals)

        p = complete(range(m), b)
        q = complete(c, c)
        r = complete(b, a)
        assert sum(i != j for i, j in enumerate(mul(r, p))) <= 6 * cut
        assert sum(i != j for i, j in enumerate(mul(p, q))) <= 6 * cut
        fail = sum(i != j for i, j in zip(mul(u, q, u), mul(q, u, q), strict=True))
        assert fail <= 12 * cut
        if cut:
            packet(u, q)


def packet(u, q):
    n = len(u)
    ids = tuple(range(n))
    h = mul(u, q)
    j = mul(q, h)
    bra = mul(u, q, u)
    hj, hh = mul(j, j), mul(h, h, h)
    bad = sum(x != y for x, y in zip(j, bra, strict=True))
    assert sum(x != y for x, y in zip(hj, hh, strict=True)) == bad
    assert len(cyc(q)) <= 1 + bad
    # Original trivalent row surrogate and conjugate.
    qq = mul(q, u, inv(q))
    qinv = inv(q)
    first = [(i, qq[i], qinv[i]) for i in ids]
    second = [(i, q[i], h[i]) for i in ids]
    assert rank(first) == rank(second)
    assert all(
        Counter([h[i], q[h[i]], h[h[i]]]) == Counter([h[i], j[i], h[h[i]]]) for i in ids
    )
    common = set(cyc(hh)).intersection(cyc(hj))
    # cyc() selects origins by pop, so use set comparison independently.
    overlaps = set(map(frozenset, cyc(hh))) & set(map(frozenset, cyc(hj)))
    e = sum(all(hj[i] == hh[i] for i in c) for c in overlaps)
    assert len(common) <= e
    assert len(cyc(hh)) <= e + bad
    assert len(cyc(hj)) <= e + bad
    assert e - len(cyc(j)) - len(cyc(h)) <= n - rank(first)


def main():
    for h in range(2, 7):
        for twist in permutations(range(h)):
            characters(h, twist)
    print("Terminal runs and local characters passed")
    for h in range(2, 18, 2):
        interior(h)
    print("Unmixed interiors passed")
    for h in (5, 7, 19, 25, 57, 91):
        local_swap(h)
    print("Local sign normalization passed")
    for n in range(1, 8):
        u = tuple((i + 1) % n for i in range(n))
        for q in permutations(range(n)):
            packet(u, q)
    rng = Random(11)
    for n in (13, 29, 57, 91):
        u = tuple((i + 1) % n for i in range(n))
        for _ in range(50):
            q = mul(u, perm(n, [tuple(rng.sample(range(n), 3))]))
            packet(u, q)
    print("Defective braid and packet rank passed")


if __name__ == "__main__":
    main()
