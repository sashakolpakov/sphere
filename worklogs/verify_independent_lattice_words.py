"""Check the two sets of gaps and independent lattice words on commuting orbits."""

from itertools import product
from math import gcd

from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def local():
    base = ((1, 2, -1, -2), (3, 4, -3, -4), (1, 4), (2, 3), (2, 1, 4, 3))
    ends = {i: [] for i in range(-4, 5) if i}
    turns = []
    for w in base:
        start = len(turns)
        for i in w:
            p = len(turns)
            ends[i].append(p)
            ends[-i].append(p + 1)
            turns.extend((p - 1, p + 2))
        turns[start] = len(turns) - 1
        turns[-1] = start
    order = {
        i: [a[j] for j in (0, 1, 3, 2)][:: 1 if i > 0 else -1] for i, a in ends.items()
    }
    expect = [[1, 7, 5, 3], [9, 15, 13, 11]]
    r = {a: b for row in order.values() for a, b in zip(row, row[1:] + row[:1])}
    f = parts(tuple(r[i] for i in turns))
    assert len(f) == 10 and all(c in f for c in expect)
    for pair in (1, 3):
        for e, y in zip((-pair, pair + 1, pair, -pair - 1), expect[pair // 2]):
            assert ends[e][int(e > 0)] == y
    return order, turns


def connected(order, turns):
    r = {a: b for row in order.values() for a, b in zip(row, row[1:] + row[:1])}
    assert len(parts(tuple(r[j] for j in range(len(turns))), turns)) == 1
    assert 8 - len(turns) // 2 + cycles(tuple(r[j] for j in turns)) == 2


def tour(a, b, start, u, v):
    assert mul(a, b) == mul(b, a)
    n = len(a)
    d, e = 1 if u >= 0 else -1, 2 if v >= 0 else -2
    moves = {1: a, 2: b, -1: inv(a), -2: inv(b)}
    gaps = (-1, 2, 1, -2)
    u, v = abs(u), abs(v)
    if gaps[(gaps.index(-d) + 1) % 4] != e:
        d, e = e, d
        u, v = v, u
    assert gaps[(gaps.index(-d) + 1) % 4] == e
    i = start
    path = []
    t = 0
    for _ in range(u + v):
        step = d if t < u else e
        path.append((i, t, step))
        i = moves[step][i]
        t += v if step == d else -u
    if i != start:
        return None
    assert t == 0
    primitive = all(
        path[(u + v) // l][0] != start
        for l in range(2, gcd(u, v) + 1)
        if gcd(u, v) % l == 0
    )
    assert (len({(i, t) for i, t, _ in path}) == u + v) == primitive
    if not primitive:
        return None
    by_site = [{} for _ in range(n)]
    for (_, _, before), (i, t, step) in zip(path[-1:] + path[:-1], path):
        by_site[i][t] = (-before, step)
    for j in (d, e):
        for x in range(n):
            out = sorted((t for t, z in by_site[x].items() if z[1] == j), reverse=True)
            acc = sorted(t for t, z in by_site[moves[j][x]].items() if z[0] == -j)
            assert [t + (v if j == d else -u) for t in out] == acc[::-1]
    return by_site


def check(site, extra):
    orders, turns = local()
    for off, row in ((0, site), (2, extra)):
        add = {i: [] for i in orders}
        for t, (i, j) in sorted(row.items()):
            i += off if i > 0 else -off
            j += off if j > 0 else -off
            p = len(turns)
            add[i].append(p)
            add[j].insert(0, p + 1)
            turns.extend([p + 1, p])
        for i, more in add.items():
            pos = 1 if i > 0 else 3
            orders[i][pos:pos] = more
    connected(orders, turns)


def main():
    check({}, {})
    count = 0
    old = {}
    for m, q, w in ((1, 1, 0), (3, 1, 1), (2, 3, 0), (4, 3, 2), (5, 2, 3)):
        a = perm(m * q, *[tuple(range(j * m, (j + 1) * m)) for j in range(q)])
        b = tuple((x + m if x + m < m * q else (x + w) % m) for x in range(m * q))
        for u, v in product(range(-9, 10), repeat=2):
            if not (u or v):
                continue
            slots = tour(a, b, 0, u, v)
            if slots:
                for row in slots:
                    check(row, old)
                    old = row
                count += 1
    print(count, "primitive words checked, including both signs and repeated sites.")


if __name__ == "__main__":
    main()
