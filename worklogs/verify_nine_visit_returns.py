"""Check the nine-visit elimination on random and tailored binary bases."""

from collections import Counter
from itertools import combinations
from random import Random


def mask(row):
    out = 0
    for v in row:
        out ^= 1 << v
    return out


def inverse(rows):
    pivots = {}
    for j, row in enumerate(rows):
        v, f = mask(row), 1 << j
        while v:
            i = v.bit_length() - 1
            if i not in pivots:
                pivots[i] = v, f
                break
            x, y = pivots[i]
            v ^= x
            f ^= y
        if not v:
            return None
    ans = {}
    for i in pivots:
        v, f = 1 << i, 0
        while v:
            x, y = pivots[v.bit_length() - 1]
            v ^= x
            f ^= y
        ans[i] = {j for j in range(len(rows)) if (f >> j) & 1}
    return ans


def short(rows):
    while rows:
        j = min(range(len(rows)), key=lambda i: len(rows[i]))
        r = rows[j]
        assert r
        if len(r) >= 3:
            return
        rows.pop(j)
        if len(r) == 1:
            rows[:] = [[x for x in q if x != r[0]] for q in rows]
        else:
            v, w = r
            assert v != w
            rows[:] = [[v if x == w else x for x in q] for q in rows]
        assert inverse(rows) is not None


def step(rows):
    inv = inverse(rows)
    assert inv is not None
    deg = Counter(v for row in rows for v in row)
    assert set(inv) == set(deg)
    high = sorted(v for v in inv if deg[v] >= 5)
    for v in high:
        b = [len(row) - row.count(v) for row in rows]
        if not min(b):
            return "alone", {v}, {b.index(0)}, 0
        s = inv[v]
        j = max(s, key=b.__getitem__)
        q = b[j]
        assert all(sum(rows[i].count(x) for i in s) % 2 == (x == v) for x in inv)
        if q + deg[v] >= 9:
            return "large", {v}, {j}, 1
        if q == 1:
            j = next(i for i in s if rows[i].count(v) % 2)
            (w,) = (x for x in rows[j] if x != v)
            if deg[v] == 5:
                assert len(s) == 2
                return "double", {v, w}, s, 0
            possible = inv[w] ^ s if j in inv[w] else inv[w]
            k = min(possible)
            pays = int(deg[w] >= 3 or bool(set(rows[k]) - {v, w}))
            return "one", {v, w}, {j, k}, pays
        if q == 2:
            if len(s) > 1:
                return "short_extra", {v}, {j}, 1
            w, u = (x for x in rows[j] if x != v)
            assert w == u
            k = next(iter(inv[w] - {j}))
            pays = int(deg[v] + deg[w] >= 9 or bool(set(rows[k]) - {v, w}))
            return "double_repeat", {v, w}, {j, k}, pays
        assert q == 3 and deg[v] == 5
        if min(b) < 3:
            return "short", {v}, {j}, 1
    for v in high:
        for j in inv[v]:
            if v not in rows[j]:
                continue
            for w in high:
                if w == v or w not in rows[j]:
                    continue
                lo = [[x for x in r if x not in {v, w}] for r in rows]
                small = {i for i, r in enumerate(lo) if len(r) <= 2}
                assert j in small and len(small) <= 5
                two = {v, w}
                a, b = inv[v], inv[w]
                pairs = [
                    {i, k}
                    for i, k in combinations(a | b, 2)
                    if ((i in a and k in b) != (k in a and i in b))
                ]
                assert pairs
                outside = [d for d in pairs if not d & small]
                if not outside:
                    assert any(d <= small for d in [a, b, a ^ b])
                    return "walk", two, pairs[0], 1
                total = sum(len(lo[i]) for i in small)
                assert all(lo[i] for i in small)
                if total >= 2:
                    return "joint", two, outside[0], 2
                (u,) = lo[j]
                k = next(i for i in a - {j} if lo[i].count(u) % 2)
                for d in outside:
                    if k not in d:
                        return "joint_extra", two, d, 2
                assert any(d <= small | {k} for d in [a, b, a ^ b])
                return "walk_extra", two, outside[0], 1
    assert 2 * len(high) <= len(rows)
    assert 2 * sum(map(len, rows)) <= 9 * len(rows)
    return None


def verify(rows, stats):
    h = sum(map(len, rows))
    s = c = 0
    short(rows)
    while rows:
        action = step(rows)
        if action is None:
            break
        name, cols, delete, paid = action
        stats[name] += 1
        old = sum(map(len, rows))
        rows = [
            [v for v in r if v not in cols]
            for i, r in enumerate(rows)
            if i not in delete
        ]
        assert inverse(rows) is not None
        short(rows)
        c += int(name.startswith("walk"))
        s += paid
        assert old - sum(map(len, rows)) >= 9 * paid + int(name.startswith("walk"))
    h2 = sum(map(len, rows))
    assert 9 * s + c + h2 <= h
    assert 9 * (h2 - 2 * len(rows)) <= 5 * h2


def main():
    rng, stats = Random(91827), Counter()
    for n in range(2, 15):
        for _ in range(900):
            rows = [
                [rng.randrange(n) for _ in range(rng.randrange(3, 8))] for _ in range(n)
            ]
            if inverse(rows):
                verify(rows, stats)
    # Each of the two-column branches has a prescribed example.
    fixtures = {
        "joint": [
            [0, 1, 7, 5],
            [0, 1, 6, 4],
            [0, 1, 2, 3],
            [0, 1, 3, 5],
            [0, 7, 5, 2],
            [1, 7, 3, 6],
            [2, 2, 6],
            [7, 4, 4],
        ],
        "joint_extra": [
            [0, 0, 0, 1, 1, 2],
            [0, 0, 5, 2, 3],
            [1, 1, 1, 3, 3, 4],
            [2, 4, 5],
            [5, 5, 4],
            [4, 3, 2],
        ],
        "walk": [
            [0, 0, 0, 1, 1, 2],
            [0, 0, 1, 1, 2],
            [1, 2, 3, 4],
            [3, 4, 4],
            [4, 3, 3],
        ],
        "walk_extra": [
            [0, 0, 0, 1, 1, 2],
            [0, 0, 2, 2, 2],
            [1, 1, 1, 3, 4, 5],
            [3, 4, 4],
            [4, 5, 5],
            [5, 3, 3],
        ],
    }
    for branch, rows in fixtures.items():
        assert step(rows)[0] == branch
        verify(rows, stats)
    assert set(stats) == set(fixtures) | {
        "alone",
        "double",
        "one",
        "large",
        "short",
        "short_extra",
        "double_repeat",
    }
    print("Nine-visit elimination branches checked", dict(stats))


if __name__ == "__main__":
    main()
