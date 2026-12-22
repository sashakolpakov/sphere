"""Check the path inverse and component bound from the odd window pair."""

from collections import Counter
from fractions import Fraction
from itertools import permutations
from random import Random

from verify_odd_window_singletons import make_j
from verify_three_letter_square_root import c, inv, mul, orbits, rank2


def integral(d, j):
    blocks = orbits(j)
    a = [[0] * (len(d) + len(blocks)) for _ in range(len(d) + len(blocks))]
    for k, s in enumerate(blocks, start=len(d)):
        a[k][k] = (len(s) + 1) // 2
        for i in s:
            a[i][i] += 1
            a[d[i]][i] += 1
            a[i][k] = a[k][i] = -1
    a = [list(map(Fraction, row)) for row in a]
    det = 1
    for i in range(len(a)):
        p = next((k for k in range(i, len(a)) if a[k][i]), None)
        if p is None:
            return False
        a[i], a[p] = a[p], a[i]
        det *= a[i][i]
        for k in range(i + 1, len(a)):
            f = a[k][i] / a[i][i]
            if f:
                a[k] = [x - f * y for x, y in zip(a[k], a[i])]
    return abs(det) == 1


def comps(active, edges):
    labels = {i: i for i in active}
    for i, k in edges:
        a, b = labels[i], labels[k]
        if a != b:
            labels = {x: a if name == b else name for x, name in labels.items()}
    return {
        frozenset(x for x in labels if labels[x] == u) for u in set(labels.values())
    }


def edge(i, k, mark):
    return min(i, k), max(i, k), mark


def read(r, m, idle):
    h = mul(m, r)
    active = set(range(len(r))) - idle
    links = [
        edge(i, p[i], mark)
        for mark, p in enumerate((r, m))
        for i in active
        if p[i] in active
    ]
    ri, mi = inv(r), inv(m)
    known = {}
    for y in idle:
        for a, b, mark in [(ri[y], mi[y], 2), (r[y], m[y], 3)]:
            assert (a in active) == (b in active)
            if a in active:
                links.append(edge(a, b, mark))
        i, k = y, m[y]
        while i not in known:
            known[i] = k
            i, k = k, h[i]
        assert known[i] == k
    return sorted(links), known


def check(d, j, stats):
    if len(orbits(d, j)) != 1:
        return
    idle = {i for i, k in enumerate(j) if i == k}
    active = set(range(len(j))) - idle
    if not active:
        return
    r = mul(inv(j), d)
    m = mul(d, j)
    h = mul(m, r)
    links, known = read(r, m, idle)
    assert h == mul(d, d)
    assert mul(d, inv(r)) == j
    assert known == {i: d[i] for s in orbits(d) if idle.intersection(s) for i in s}
    expected = []
    partial = []
    di, ji = inv(d), inv(j)
    for i in active:
        partial.append((i, ji[i]))
        if d[i] in active:
            partial.append((i, d[i]))
            expected.extend((edge(i, ji[d[i]], 0), edge(ji[i], d[i], 1)))
        else:
            expected.append(edge(i, ji[i], 2))
        if di[i] in idle:
            expected.append(edge(i, ji[i], 3))
    assert links == sorted(expected)
    f = comps(active, [(a, b) for a, b, _ in links])
    raw = comps(active, partial)
    stats["path inverses"] += 1
    if f != raw:
        stats["splits before rank"] += 1

    rows = [[i + 1, d[i] + 1] for i in range(len(d))]
    rows.extend([[i + 1 for i in block] for block in orbits(j)])
    if rank2(len(d), rows):
        return
    assert len(orbits(r, m)) == 1 and f == raw
    stats["binary"] += 1
    if len(f) > 1:
        stats["disconnected"] += 1
    if c(r) + c(m) + c(h) != len(d) + 2:
        return
    strong = integral(d, j)
    for s in f:
        b = Counter(
            len(v) // 2
            for v in orbits(d)
            if v[0] in s and not idle.intersection(v) and len(v) % 2 == 0
        )
        k = sum(v[0] in s for v in orbits(j))
        assert sum(b.values()) <= k
        if strong:
            assert 2 * sum(b.values()) <= k
            stats["integral components"] += 1
        for a in orbits(h):
            if a[0] in s and a[0] not in known:
                assert s.issuperset(a)
                assert all(d[i] in s for i in a)
                if d[a[0]] in a:
                    assert len(a) % 2
                    assert all(
                        d[i] == a[(k + (len(a) + 1) // 2) % len(a)]
                        for k, i in enumerate(a)
                    )


def main():
    rng = Random(411)
    stats = Counter()
    for sizes in [
        (3, 1),
        (3, 1, 1),
        (3, 1, 1, 1),
        (3, 3, 1),
        (5, 1),
        (3, 3, 1, 1),
        (5, 3, 1, 1),
        (3, 3, 3, 1, 1),
    ]:
        j = make_j(sizes)
        sites = range(len(j))
        cases = (
            permutations(sites)
            if len(j) <= 7
            else (tuple(rng.sample(sites, len(j))) for _ in range(500))
        )
        for d in cases:
            check(d, j, stats)
    assert stats["integral components"] and stats["disconnected"]
    print(dict(stats))


if __name__ == "__main__":
    main()
