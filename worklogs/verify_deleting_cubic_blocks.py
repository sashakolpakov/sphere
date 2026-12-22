"""Reconstruct the missing intertwiner in two rounds of noncrossing pairs."""

import itertools as it
from collections import Counter
from random import Random

from verify_bank_parity import lift, matching, prefixes
from verify_binary_four_return_rank import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def graph(f, image):
    n = len(image)
    match = tuple(n + x for x in image) + inv(image)
    v = mul(f, match)
    rows = []
    for vertex in orbs(v):
        row = 0
        for z in vertex:
            row ^= 1 << (z if z < n else match[z])
        rows.append(row)
    return rows, match


def read_pairs(f, known, mask, pairs):
    # Encode only marked slots and whether the slot comes first.
    close = set()
    for strand in orbs(mul(f, tuple(known.get(j, j) for j in range(len(f))))):
        seen = set()
        for i in strand:
            if i in mask:
                if pairs[i] in seen:
                    close.add(i)
                seen.add(i)
    result = {}
    for strand in orbs(mul(f, tuple(known.get(j, j) for j in range(len(f))))):
        stack = []
        for i in strand:
            if i in close:
                j = stack.pop()
                result[i], result[j] = j, i
            elif i in mask:
                stack.append(i)
        assert not stack
    assert result == {i: pairs[i] for i in mask}
    return result


def verify(f, p, q, image, stats, expected=None, cap=None):
    n = len(p)
    assert mul(image, p) == mul(q, image)
    parts = orbs(p)
    rows, pairs = graph(f, image)
    diff = [(1 << z) ^ (1 << p[z]) for z in range(n)]
    if rank(rows + diff) != n:
        assert expected is None
        return
    b = n - rank(rows)
    if expected is not None:
        assert b == expected
    seeds = []
    for group in parts:
        units = [1 << i for i in group]
        if rank(rows + units) - rank(rows) >= 2:
            rows.extend(units)
            seeds.append((group[0], image[group[0]]))
            stats["larger blocks"] += len(group) > 2
    assert 2 * len(seeds) <= b
    if cap is not None:
        assert len(seeds) <= cap
    for group in parts:
        assert rank(rows + [1 << i for i in group]) - rank(rows) <= 1

    known = {}

    def register(i, j):
        while i not in known:
            known[i], known[n + j] = n + j, i
            i, j = p[i], q[j]
        assert known[i] == n + j

    for pair in seeds:
        register(*pair)
    live = set(range(n)) - known.keys()
    bridges = {i for i in live if rank(rows + [1 << i]) == rank(rows)}
    mask = bridges | {pairs[i] for i in bridges}
    found = read_pairs(f, known, mask, pairs)
    for i in bridges:
        register(i, found[i] - n)
    assert rank(rows + [1 << i for i in known if i < n]) == n
    rest = set(range(2 * n)) - known.keys()
    known.update(read_pairs(f, known, rest, pairs))
    assert tuple(known[i] - n for i in range(n)) == image
    stats["tested"] += 1
    stats["two rounds"] += bool(rest and bridges)
    stats["paid"] += bool(seeds)
    stats["propagated"] += len(live) > len(rest) // 2 + len(bridges)


def banks(m, stats):
    d = tuple(range(1, m)) + (0,)
    k = 2 * m
    big = tuple(range(1, k)) + (0,)
    nc = prefixes(d)
    for r, t, x in it.product(nc, nc, it.permutations(range(m))):
        a, g = inv(r), mul(inv(d), t)
        p, q = matching(a), matching(g)
        u = lift(a, g, x)
        w = mul(inv(big), p)
        b = mul(inv(w), u)
        h = tuple(range(k, 2 * k)) + inv(w)
        rows = [
            sum(1 << i for i in v)
            for z in (x, mul(r, x), mul(t, x), mul(r, inv(d), t, x))
            for v in orbs(z)
        ]
        if rank(rows) == m:
            caps = [
                sum(z[0] % 2 == j for z in orbs(w))
                - sum(z[0] % 2 == j for z in orbs(w, u))
                for j in (0, 1)
            ]
            assert sum(caps) == m + 1 - o(u, b)
            verify(h, p, q, u, stats, sum(caps), min(caps))
            stats["banks"] += 1


def main():
    rng = Random(3256)
    stats = Counter()
    for m in range(1, 5):
        banks(m, stats)
    for k in range(1, 17):
        for _ in range(85):
            f = tuple(rng.sample(range(2 * k), 2 * k))
            image = tuple(rng.sample(range(k), k))
            p = tuple(rng.sample(range(k), k))
            q = mul(image, p, inv(image))
            verify(f, p, q, image, stats)
    for k, u, p in [
        (7, cyc(7, (1, 2, 4), (3, 6, 5)), cyc(7, (2, 4), (5, 6))),
        (
            13,
            cyc(13, (1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11, 12)),
            cyc(13, (0, 2), (3, 12), (6, 9), (8, 11)),
        ),
    ]:
        t = tuple(range(1, k)) + (0,)
        w = mul(u, inv(t))
        if k == 13:
            v = (4, 11, 12, 6, 8, 5, 9, 1, 0, 3, 2, 7, 10)
            w = mul(p, v, inv(p))
            t = mul(inv(w), u)
        assert c(t) == 1
        q = mul(inv(u), p, u)
        assert mul(w, w, w) == tuple(range(k))
        assert c(p) + c(mul(inv(p), t)) == k + 1 == c(q) + c(mul(q, t))
        f = tuple(range(k, 2 * k)) + t
        verify(f, p, q, inv(u), stats, k + 1 - c(u) - c(w))
    assert all(stats.values())
    print(stats)


if __name__ == "__main__":
    main()
