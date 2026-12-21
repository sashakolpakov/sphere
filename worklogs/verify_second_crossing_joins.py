"""Recover transported internal steps in two rounds using local names."""

from collections import Counter, defaultdict
from itertools import permutations
from random import Random

from verify_cubic_extension_cube import orbits
from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_six_crossing_equations import cycle_ids, internal, rank

rng = Random(77019)
stats = Counter()


def induced(p, ids):
    return from_cycles(
        [
            tuple(ids[i] for i in c if i in ids)
            for c in cycles(p)
            if any(i in ids for i in c)
        ]
    )


def check_neighbourhood(g, w, sites):
    names = {x: i for i, x in enumerate(sorted(sites))}
    r = induced(g, names)
    s = induced(w, names)
    assert len(cycles(r)) + len(cycles(s)) + len(cycles(mul(inv(r), s))) == len(
        sites
    ) + 2 * len(list(orbits(r, s)))


def rows(y, z, k, c):
    actions = [c, y, c, inv(y), inv(c), inv(z)]
    for i in range(len(k)):
        v = [i, c[i], k[i], c[k[i]], c[z[i]], z[i]]
        assert all(p[v[j]] == v[(j + 1) % 6] for j, p in enumerate(actions))
        yield v


def joins(data, labels):
    for v in data:
        for j in range(6):
            for q in (2, 3):
                a, b, d, e = [(j + s) % 6 for s in (0, 1, q, q + 1)]
                if labels[v[a]] != labels[v[b]] or labels[v[d]] != labels[v[e]]:
                    continue
                s, t = sorted(set(range(6)) - {a, b, d, e})
                if labels[v[s]] != labels[v[t]]:
                    yield v, s, t


def closure(data, labels):
    blocks = dict(labels)
    for v, s, t in joins(data, labels):
        x, y = blocks[v[s]], blocks[v[t]]
        if x != y:
            blocks = {j: x if l == y else l for j, l in blocks.items()}
    return blocks


def banks(y, z, c, w, data, orig, one, two):
    n = len(w)
    back = tuple(rng.sample(range(n), n))
    sigma = inv(back)
    W = mul(back, w, sigma)
    C = mul(back, c, sigma)
    actions = [c, y, c, inv(y), inv(c), inv(z)]
    bank0, bank1 = {}, {}
    for j, p in enumerate(actions):
        r = mul(back, p, sigma)
        if j % 2 == 1:
            bank0[j] = p
            bank1[j] = internal(r, W if j == 3 else inv(W))
        else:
            bank0[j] = internal(p, w if j in (0, 2) else inv(w))
            bank1[j] = r

    def step(table, x, s, t):
        for j in range(s, t):
            x = table[j % 6][x]
        return x

    def add(table, i, j, label):
        assert table[i].get(label, j) == j
        table[i][label] = j
        table[j][-label] = i

    table0, table1 = defaultdict(dict), defaultdict(dict)
    for i, q in enumerate(w):
        add(table0, i, q, 1)
    for i, q in enumerate(W):
        add(table1, i, q, 1)
    for v, s, t in joins(data, orig):
        a, b = v[s], v[t]
        if s % 2:
            assert (
                step(bank0, a, s, t) == b and step(bank1, back[b], t, s + 6) == back[a]
            )
        else:
            assert (
                step(bank1, back[a], s, t) == back[b] and step(bank0, b, t, s + 6) == a
            )
        code = 2 + 6 * s + t
        add(table0, a, b, code)
        add(table1, back[a], back[b], code)

    def names(table, root):
        order = [root]
        seen = {root}
        for x in order:
            for j in sorted(table[x]):
                v = table[x][j]
                if v not in seen:
                    order.append(v)
                    seen.add(v)
        return order

    # Use the opposite diagram only in its local traversal names.
    transported0 = {j: {} for j in range(6)}
    transported1 = {j: {} for j in range(6)}
    part0, part1 = {}, {}
    for a in range(n):
        if a in part0:
            continue
        p = names(table0, a)
        q = names(table1, back[a])
        assert p == [sigma[i] for i in q]
        assert set(p) == {j for j in range(n) if one[j] == one[a]}
        check_neighbourhood(inv(y), w, p)
        check_neighbourhood(C, W, q)
        for i, points in enumerate([p, q]):
            ids = {x: j for j, x in enumerate(points)}
            other = [q, p][i]
            part = [part0, part1][i]
            maps = [transported1, transported0][i]
            for x in points:
                part[x] = points
            for j in range(6):
                if (1 - j % 2) != i:
                    continue
                arrow = [bank0, bank1][i][j]
                for r, x in enumerate(points):
                    if arrow[x] in ids:
                        maps[j][other[r]] = other[ids[arrow[x]]]
    p0 = {j: (bank0[j] if j % 2 else transported0[j]) for j in range(6)}
    p1 = {j: (transported1[j] if j % 2 else bank1[j]) for j in range(6)}
    # Every two-crossing equation describes two local words. Start on bank 1.
    adj = defaultdict(list)
    for v, s, t in joins(data, one):
        if s % 2:
            s, t = t, s + 6
        x = back[v[s % 6]]
        u = step(p1, x, s, t)
        assert sigma[u] == v[t % 6]
        assert step(p0, sigma[u], t, s + 6) == sigma[x]
        adj[u].append((x, t, s + 6))
        adj[x].append((u, tuple(reversed(range(t, s + 6))), None))
    rev = {
        j: {g[i]: i for i in range(n) if not isinstance(g, dict) or i in g}
        for j, g in p0.items()
    }
    found = {}
    seeds = 0
    for a in range(n):
        if a in found:
            continue
        seeds += 1
        tasks = [(a, sigma[a])]
        for x, v in tasks:
            if x in found:
                assert found[x] == v
                continue
            for i, r in zip(part1[x], part0[v], strict=True):
                found[i] = r
                for u, start, end in adj[i]:
                    val = r
                    if end is None:
                        for j in start:
                            val = rev[j % 6][val]
                    else:
                        val = step(p0, val, start, end)
                    tasks.append((u, val))
    assert tuple(found[i] for i in range(n)) == sigma
    assert seeds == len(set(two.values()))
    stats["seeds"] += seeds


def test(k, z):
    n = len(k)
    y = mul(k, k, inv(z), inv(k))
    w = mul(inv(y), z)
    c = mul(inv(y), k)
    if len(cycles(w)) < 2 or sum(len(cycles(g)) for g in (w, y, z)) != n + 2:
        return
    if (
        len(list(orbits(y, z))) > 1
        or rank([(1 << i) ^ (1 << k[i]) ^ (1 << z[i]) for i in range(n)]) < n
    ):
        return
    data = list(rows(y, z, k, c))
    orig = cycle_ids(w)
    one = closure(data, orig)
    two = closure(data, one)
    stats["tested"] += 1
    if len(set(two.values())) < len(set(one.values())):
        stats["strict second"] += 1
    banks(y, z, c, w, data, orig, one, two)


if __name__ == "__main__":
    for n in range(2, 7):
        for z in permutations(range(n)):
            cs = cycles(z)
            if list(map(len, cs)) != sorted(map(len, cs)) or any(
                tuple(range(c[0], c[0] + len(c))) != c for c in cs
            ):
                continue
            for k in permutations(range(n)):
                test(k, z)
    assert stats["strict second"]
    print(dict(stats))
