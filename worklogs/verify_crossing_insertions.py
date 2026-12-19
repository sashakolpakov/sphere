"""Check simultaneous insertion across old blue pairs, including reversed reads."""

from collections import Counter
from itertools import product
from math import log2

from verify_free_end_stack import (
    distance,
    move,
    orbit,
    orbits,
    potential,
    regions,
    relative,
    reverse_cut,
    splice,
    trace,
    trans,
)


def example(g):
    p = [j for i in range(g) for j in (4 * i + 1, 4 * i)]
    p += list(range(4 * g - 2, 0, -4)) + list(range(3, 4 * g, 4))
    q = [j for i in range(g) for j in (4 * i, 4 * i + 2, 4 * i + 1, 4 * i + 3)]
    return p, q


def blue(p, q, a, b, rev):
    u, v = len(p) + 2, len(p) + 3
    return splice(p, a, v, u), splice(q, b, *([u, v] if rev else [v, u]))


def red(rows, s, r, yx):
    p, q = rows
    x, y, v = len(p) - 2, len(p) - 1, len(p) + 1
    return splice(splice(p, v, x), s, y), splice(q, r, *([y, x] if yx else [x, y]))


def count(perm):
    return sum(1 for _ in orbits(perm))


def check_blue(gamma, delta, a, b, rev):
    u, v = len(gamma) + 2, len(gamma) + 3
    if rev:
        expected = gamma.copy()
        expected[v] = expected[b]
        expected[b] = v
        pred = next(i for i in expected if expected[i] == a)
        expected[pred] = u
        expected[u] = a
    else:
        old = {**gamma, u: u}
        expected = {i: trans(old[trans(i, b, u)], a, u) for i in old}
        expected[v] = v
    assert delta == expected


def reading(p, q, anchor, role, record):
    rev, su, temp, width, first, second, detail = record
    u = len(p) + 2
    red_slots = regions(p, False)
    gamma = relative(p, q)
    a = b = s0 = None
    if role == 0:
        a = anchor
    elif role == 1 or (role == 3 and temp):
        b = anchor
    elif role == 2:
        s0 = anchor
    elif rev:
        b = move(orbit(gamma, anchor), anchor, -second)
    else:
        a, b, s0 = reverse_cut(gamma, anchor, second, detail)

    if rev:
        if a is not None:
            s0 = move(red_slots[a], a, width)
        if b is None:
            b = move(orbit(gamma, s0), s0, -first)
        else:
            s0 = move(orbit(gamma, b), b, first)
        a = move(red_slots[s0], s0, -width)
        s = u if su else s0
        r = temp or move(orbit(gamma, b), b, second)
    else:
        if s0 is not None:
            a = move(red_slots[s0], s0, -width)
        if a is None:
            a = move(orbit(gamma, b), b, -first)
        if b is None:
            b = move(orbit(gamma, a), a, first)
        s = u if su else move(red_slots[a], a, width)
        delta = relative(*blue(p, q, a, b, rev))
        r = temp or move(orbit(delta, s), s, -second)
    return a, b, s, r


def interval(row, i, j):
    k = row.index(i)
    row = row[k + 1 :] + row[:k]
    return row[: row.index(j)]


def word(row, i, j, old_size):
    stack = []
    for m in interval(row, i, j):
        if m >= old_size or m % 4 >= 2:
            continue
        if stack and stack[-1] == m ^ 1:
            stack.pop()
        else:
            stack.append(m)
    return stack


def check(p, q, a, b, rev, s, r, yx, stats):
    n = len(p)
    x, y, u, v = range(n, n + 4)
    gamma = relative(p, q)
    mid = blue(p, q, a, b, rev)
    delta = relative(*mid)
    after = red(mid, s, r, yx)
    gain = count(relative(*after)) - count(gamma)
    assert gain <= 2
    stats[gain] += 1
    if gain < 2:
        return
    assert word(after[0], v, u, n + 4) == [x]
    assert not word(after[1], v, u, n + 4)
    for row, new in zip((p, q), after):
        for i in range(2, n, 4):
            assert word(row, i, i + 1, n) == word(new, i, i + 1, n)
    s0 = a if s == u else s
    temp = r if r in (u, v) else None
    width = distance(regions(p, False)[a], a, s0)
    detail = None
    if rev:
        t1, t2, z = (v, s, x) if yx else (s, v, y)
        half = relative(splice(mid[0], t1, z), splice(mid[1], r, z))
        k1 = abs(distance(orbit(delta, t1), t1, r))
        k2 = abs(distance(orbit(half, t2), t2, r))
        first = distance(orbit(gamma, b), b, s0)
        second = distance(orbit(gamma, b), b, a if r == u else b if r == v else r)
        assert max(abs(first), abs(second)) <= 2 * k1 + k2
    else:
        first = distance(orbit(gamma, a), a, b)
        second = 0 if r == v else distance(orbit(delta, r), r, s)
        if not temp:
            cut = trace(gamma, delta, r, second)
            if cut:
                assert cut[2] == a or cut[1] == b
                detail = (cut[0], cut[2] == a)
                stats["cut", second > 0, detail[1]] += 1
    record = (rev, s == u, temp, width, first, second, detail)
    for role, anchor in enumerate((a, b, s0, b if temp else r)):
        assert reading(p, q, anchor, role, record) == (a, b, s, r)
    logs = sum(log2(1 + abs(i)) for i in (width, first, second))
    assert logs <= 2 * (potential(*after) - potential(p, q) + 8) + 1e-9
    stats["order", rev, yx] += 1


def main():
    stats = Counter()
    for g in (1, 2):
        for p, q in (example(g), example(g)[::-1]):
            for a, b, rev in product(p, q, (False, True)):
                orders = blue(p, q, a, b, rev)
                check_blue(relative(p, q), relative(*orders), a, b, rev)
                compatible = regions(p, False)[a] + [4 * g + 2]
                for s, r, yx in product(compatible, orders[1], (False, True)):
                    check(p, q, a, b, rev, s, r, yx, stats)
    assert all(stats["order", i, j] for i, j in product(range(2), repeat=2))
    for g in (1, 2, 5, 11, 100):
        p, q = example(g)
        assert count(relative(p, q)) == 2 * g
        n = len(p)
        args = (n - 4, 2, True, 2, n + 3, False)
        check(p, q, *args, stats)
        after = red(blue(p, q, *args[:3]), *args[3:])
        assert count(relative(*after)) == 2 * g + 2
        inside = set(interval(after[0], n, n + 1))
        assert all((i in inside) != (i + 1 in inside) for i in range(2, n, 4))
    print("Verified four anchors and unbounded crossing pattern", dict(stats))


if __name__ == "__main__":
    main()
