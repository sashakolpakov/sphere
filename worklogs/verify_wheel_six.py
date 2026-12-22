"""Check mixed and unmixed two-wheel reductions. All products rightmost first."""

from collections import Counter
from itertools import product


def mul(*ps):
    a = ps[-1]
    for b in ps[-2::-1]:
        a = tuple(b[i] for i in a)
    return a


def inv(p):
    q = [None] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def cyc(p):
    left = set(range(len(p)))
    result = []
    while left:
        r = [left.pop()]
        while p[r[-1]] != r[0]:
            r.append(p[r[-1]])
            left.remove(r[-1])
        result.append(tuple(r))
    return result


def perm(n, rows):
    p = list(range(n))
    for row in rows:
        for i, j in zip(row, row[1:] + row[:1]):
            p[i] = j
    return tuple(p)


def rank(rows):
    pivots = {}
    for r in rows:
        val = 0
        for i in r:
            val ^= 1 << i
        while val:
            d = val.bit_length()
            if d not in pivots:
                pivots[d] = val
                break
            val ^= pivots[d]
    return len(pivots)


def canonical(rows):
    return sorted(min(r[i:] + r[:i] for i in range(len(r))) for r in rows)


def braid(g, a, b, m, bank, rows):
    # Use the marked slots 0,...,m-1 as their own names.
    tau = mul(a, b)
    f = mul(g, a)
    d = inv(f)[:m]
    e = tuple(tau[i] for i in d)
    z = tau[:m]
    if g[d[0]] not in e:
        f = mul(g, b)
        d, e = e, d
        a, b = b, a
    assert f == mul(g, a) and mul(f, tau) == mul(g, b)
    assert sorted(d + e + z) == list(range(m, 4 * m))
    assert all(g[i] in e for i in d) and all(g[i] in z for i in e)
    u = g[:m]
    p = tuple(e.index(f[i]) for i in range(m))
    q = tuple(z.index(f[i]) for i in z)
    r = tuple(d.index(f[i]) for i in e)
    assert p == inv(q) and q == r and len(cyc(q)) == 1
    assert mul(u, q, u) == mul(q, u, q)
    assert all(
        g[d[u[i]]] == f[i] and g[e[u[i]]] == f[z[i]] and g[z[i]] == f[e[u[i]]]
        for i in range(m)
    )
    # Read the signed three-letter words with one positive hub variable per pair.
    val = [0] * (4 * m)
    for i in range(m):
        val[d[u[i]]] = val[e[u[i]]] = -(i + 1)
        val[z[i]] = i + 1
    qq = mul(q, u, inv(q))
    words = [(i + 1, -(qq[i] + 1), -(p[i] + 1)) for i in range(m)]
    actual = [tuple(val[i] for i in row) for row in cyc(g) if row[0] not in range(m)]
    assert canonical(actual) == canonical(words)
    assert rank(rows) == rank([(i, u[i], u[q[i]]) for i in range(m)])
    # Reconstruct the involutions from F,tau and the single cycle u.
    back = perm(
        4 * m, [(i, d[u[i]]) for i in range(m)] + [(z[i], e[u[i]]) for i in range(m)]
    )
    assert back == a and mul(back, tau) == b and mul(f, back) == g
    assert all(
        bank[i] == bank[z[i]] == bank[d[u[i]]] == bank[e[u[i]]] for i in range(m)
    )


def test(m, matching, flips, stats):
    # Slots at the hub, old spokes, forward ends and backward ends, in that order.
    c = tuple((i - 1) % m for i in range(m))
    verts = [(m + i, 2 * m + i, 3 * m + i) for i in range(m)]
    g = perm(4 * m, verts + [tuple(range(m - 1, -1, -1))])
    edges = [(i, m + i) for i in range(m)] + [
        (2 * m + i, 3 * m + (i + 1) % m) for i in range(m)
    ]
    new, bank = [], [0] * (4 * m)
    for k, ((i, j), flip) in enumerate(zip(matching, flips, strict=True)):
        x, y = edges[i]
        u, v = edges[j]
        for h in (x, y, u, v):
            bank[h] = k
        if flip:
            u, v = v, u
        new.extend(((x, v), (y, u)))
    b = perm(4 * m, new)
    if min(b[:m]) < m:
        return
    l = tuple(i % m for i in b[:m])
    if len(set(l)) != m:
        return
    # Test that deleting the switched spokes leaves a single directed rim
    # meeting the vertices in reverse hub order.
    if not all(b[g[b[c[i]]]] == g[g[b[i]]] for i in range(m)):
        return
    a = perm(4 * m, edges)
    assert len(cyc(mul(g, a))) == len(cyc(mul(g, b))) == m + 1
    tau = mul(a, b)
    rows = [tuple(bank[i] for i in row) for row in verts]
    full = rank(rows) == m
    mixed = {i for i in range(m) if tau[i] >= m}
    assert {l[i] for i in mixed} == mixed
    stats[len(mixed), full] += 1
    if len(mixed) == m:
        braid(g, a, b, m, bank, rows)
        return
    assert not full
    if not mixed:
        return
    sign = {l[i]: (1 if b[i] < 3 * m else -1) for i in mixed}
    step = {i: (i + sign[i]) % m for i in mixed}
    end = {i for i in mixed if step[i] not in mixed}
    assert end
    li = inv(l)
    for i in mixed:
        assert l[(li[i] - sign[i]) % m] == step[l[i]]
        assert (sign[l[i]] != sign[i]) == (l[i] in end)
        if i not in end:
            assert sign[step[i]] == sign[i]
    # Every orbit meeting E must be wholly terminal by the propagation proof.
    for row in cyc(l):
        if end.intersection(row):
            assert set(row) <= end
            live = {bank[i] for i in row}
            for j in set(range(m)) - mixed:
                if sum(step[i] == j for i in row) % 2:
                    live.add(bank[j])
            assert all(sum(x in live for x in v) % 2 == 0 for v in rows)


def pairings(slots):
    if not slots:
        yield []
        return
    for j in range(1, len(slots)):
        for rest in pairings(slots[1:j] + slots[j + 1 :]):
            yield [(slots[0], slots[j])] + rest


def main():
    for m in range(3, 6):
        stats = Counter()
        for pairs in pairings(list(range(2 * m))):
            for flips in product([False, True], repeat=m):
                test(m, pairs, flips, stats)
        print(m, stats)
        assert stats
    # A proper mixed profile with two wheels. The isolated selected
    # vertices end at unmixed ones, producing the predicted characters.
    pairs = [
        (0, 4),
        (8, 12),
        (2, 10),
        (6, 14),
        (1, 18),
        (3, 25),
        (5, 22),
        (7, 29),
        (9, 26),
        (11, 17),
        (13, 30),
        (15, 21),
        (16, 23),
        (20, 19),
        (24, 31),
        (28, 27),
    ]
    stats = Counter()
    test(16, pairs, [False] * 4 + [False, True] * 4 + [True] * 4, stats)
    assert stats == {(8, False): 1}
    print(16, stats)
    # Uniformly shifted spoke-to-rim matchings.
    for m in (6, 7, 8, 11, 13):
        stats = Counter()
        for delta in range(m):
            pairs = [(i, m + (i + delta) % m) for i in range(m)]
            for f in (False, True):
                test(m, pairs, [f] * m, stats)
        print(m, stats)
        assert stats


if __name__ == "__main__":
    main()
