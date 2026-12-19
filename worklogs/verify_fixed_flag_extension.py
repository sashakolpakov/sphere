"""Check the fixed symmetric quotient and the local insertion on return words."""

from collections import Counter
from math import gcd
from random import Random

from verify_doubled_triangle_mother import count, inv, mul, orbits
from verify_universal_periodic_anchor import ConeAnchor, strip


def power(p, n):
    a = tuple(range(len(p)))
    while n:
        if n & 1:
            a = mul(a, p)
        p = mul(p, p)
        n //= 2
    return a


def periodic(t):
    anchor = ConeAnchor(strip((0, 1, 2) * t)).anchor
    sign = {0: 1}
    q = [0]
    for i in q:
        for j in anchor[i]:
            if j not in sign:
                q.append(j)
                sign[j] = -sign[i]
            assert sign[j] == -sign[i]
    assert len(q) == len(anchor) == 36 * t + 12
    h = tuple(3 * i + (a + sign[i]) % 3 for i in range(len(q)) for a in range(3))
    v = tuple(3 * j + a for row in anchor for a, j in enumerate(row))
    return h, v, sign


def marker(h, v):
    # Replace one edge by a pair of vertices joined twice. Work on darts.
    f = mul(h, v)
    size = {i: len(c) for c in orbits(f) for i in c}
    assert set(size.values()) <= {4, 6, 8, 10, 12}
    a = next(i for i in range(len(v)) if size[i] == 10 and size[v[i]] == 6)
    b = v[a]
    n = len(h)
    h = list(h)
    v = list(v)
    r = [None] * n

    def link(row, i, j):
        row[i] = j
        row[j] = i

    h.extend(n + i for i in (1, 2, 0, 4, 5, 3))
    v.extend([None] * 6)
    r.extend([None] * 6)
    for i, j in [(a, n), (b, n + 3), (n + 1, n + 5), (n + 2, n + 4)]:
        link(v, i, j)
    for i, j in [(0, 3), (1, 5), (2, 4)]:
        link(r, n + i, n + j)
    for step in range(6):
        old = h[:]
        new = {}
        for i in (n + 2, n + 4) if step < 5 else (n + 19, r[n + 19]):
            for x in (i, old[i], old[old[i]]):
                p = len(h)
                h[x] = p
                h.extend([p + 1, x])
                v.extend([None, None])
                r.extend([None, None])
                new[x] = p
        for i, j in new.items():
            link(v, j, new[old[i]] + 1)
            link(r, j, new[r[i]] + 1)
    assert len(h) == n + 78
    return tuple(h), tuple(v), r[n:]


def check_image(h, v):
    f = mul(h, v)
    n = len(f)
    assert count(h, v) == 1 and count(h) + count(f) == 2 + n // 2
    profile = Counter(map(len, orbits(f)))
    assert profile[14] == profile[22] == 1 and profile[3] == 4
    assert set(profile) <= {3, 4, 5, 6, 8, 10, 12, 14, 22}
    (cycle,) = [c for c in orbits(f) if len(c) == 14]
    length = {i: len(c) for c in orbits(f) for i in c}
    for bank in [cycle[::2], cycle[1::2]]:
        assert gcd(*(length[h[i]] for i in bank)) == 1
    assert sum(bool(set(c) & {h[i] for i in cycle}) for c in orbits(f)) == 14

    assert sorted(length[h[i]] for i in cycle) == [3] * 4 + [4] * 4 + [5] * 4 + [10, 22]
    P = power(f, 1320)
    assert {i for i in range(n) if P[i] != i} == set(cycle)
    u = mul(h, power(f, 22), inv(h))
    Q = mul(inv(u), P, u)
    (x,) = set(cycle) & {u[i] for i in cycle}
    assert u[x] == x
    comm = mul(inv(P), inv(Q), P, Q)
    assert {i for i in range(n) if comm[i] != i} == {x, P[x], Q[x]}
    assert n % 4 == 2
    return profile


def check_words(h, v, sign, H, V, tail, perm):
    n = len(h)
    mate = {i: j for p in perm for i, j in (p, p[::-1])}
    c = tuple(3 * mate[i] + k for i in range(len(sign)) for k in range(3))
    C = c + tuple(tail)
    T = mul(C, H)
    for involution in (C, T, V):
        assert all(j != i and involution[j] == i for i, j in enumerate(involution))
    assert mul(C, T) == H
    assert any(len(a) == 2 for a in orbits(mul(C, V)))
    # For each old departure record the very next old departure.
    step = mul(C, V)
    for i, j in enumerate(mul(c, v)):
        x = step[i]
        while x >= n:
            x = step[x]
        assert x == j
    # Every inserted generator dies by successive one-unknown relations.
    star = {j: i for i, row in enumerate(orbits(H)) for j in row}
    variables = {j: min(star[j], star[C[j]]) for j in range(n, len(C))}
    live = set(variables.values())
    assert len(live) == 13
    rows = [
        [variables[j] for j in circuit] for circuit in orbits(step) if min(circuit) >= n
    ]
    while live:
        words = [[j for j in row if j in live] for row in rows]
        singles = {row[0] for row in words if len(row) == 1}
        assert singles
        live -= singles


def check_coarse():
    sites = [(i, b, e) for i in range(3) for b in range(2) for e in range(2)]
    x = tuple(sites.index(((i - 1) % 3, b, e)) for i, b, e in sites)
    y = tuple(sites.index((i, b ^ (i != 0), e ^ (i != 1))) for i, b, e in sites)
    z = tuple(sites.index(((-i) % 3, b, e ^ 1)) for i, b, e in sites)
    group = {tuple(range(12))}
    todo = list(group)
    for a in todo:
        for b in (x, y, z):
            p = mul(a, b)
            if p not in group:
                group.add(p)
                todo.append(p)
    assert len(group) == 96
    assert len({tuple(i // 2 for i in p[::2]) for p in group}) == 24
    a = mul(inv(x), y, x)
    for r in y, z, mul(a, z, a):
        assert r[0] == 1


def main():
    check_coarse()
    rng = Random(246)
    for t in (1, 2, 24, 48):
        h, v, sign = periodic(t)
        H, V, tail = marker(h, v)
        assert len(H) == 6 * (18 * t + 19)
        check_image(H, V)
        black = [i for i in sign if sign[i] == 1]
        white = [i for i in sign if sign[i] == -1]
        for _ in range(3):
            rng.shuffle(white)
            check_words(h, v, sign, H, V, tail, list(zip(black, white)))
        print(f"t={t}: d={len(H)}, marker, image and returns checked")


if __name__ == "__main__":
    main()
