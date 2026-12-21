"""Verify both tests against the actual index-two subgroup and recover pi."""

from collections import Counter
from math import prod
from random import Random

from verify_all_commuting_registers import invariants
from verify_cross_cycle_label_exchanges import smith
from verify_parallel_packet_cacti import det
from verify_residue_complements import cycles, inv, mul
from verify_two_hub_rotations import c, cyc, o


def delta(p, q):
    return [[-int(i in e) for i in range(len(p))] for e in cycles(p)] + [
        [int(i in e) for i in range(len(p))] for e in cycles(q)
    ]


def systems(p, q, s):
    b = delta(p, q)
    for sign in (1, -1):
        a = [x for i, x in enumerate(b) if i not in ({0} if sign == 1 else {0, c(p)})]
        yield [
            [sum((x[i] + sign * x[s[i]]) * y[i] for i in range(len(p))) for y in a]
            for x in a
        ]


def invs(a):
    z = smith(a) if a else []
    return len(a) - len(z), [i for i in z if i != 1]


def ords(a):
    d, h = invs(a)
    return 0 if d else prod(h)


def words(p, q, s):
    n = len(p)
    rows = [[1]]
    for i, j in enumerate(s):
        rows.append([n + j + 1, -j - 1, n + i + 1, -inv(p)[i] - 1])
        rows.append([j + 1, -n - j - 1, i + 1, -n - inv(q)[i] - 1])
    return rows


def schreier(n, rows):
    # s has parity zero and t has parity one. Pin the outward t_1 arrow.
    lift = [[n + 1]]
    for row in rows:
        for start in (0, 1):
            side = start
            z = []
            for x in row:
                parity = int(abs(x) > n)
                if x < 0:
                    side ^= parity
                z.append(x + (1 if x > 0 else -1) * 2 * n * side)
                if x > 0:
                    side ^= parity
            assert side == start
            lift.append(z)
    return invariants(4 * n, lift)


def canonical(p, q, s, m):
    n = len(p)
    a = delta(p, q)[1:]
    u = [[x + y for x, y in zip(z, (z[j] for j in s))] for z in a]
    # Twice the inverse of M_+ by cofactors.
    h = (
        [
            [
                (1 if (i + j) % 2 == 0 else -1)
                * det([z[:i] + z[i + 1 :] for k, z in enumerate(m) if k != j])
                for j in range(len(m))
            ]
            for i in range(len(m))
        ]
        if len(m) > 1
        else [[1]]
    )

    def dot(x, y):
        return sum(i * j for i, j in zip(x, y))

    y = [[dot(x, col) for col in zip(*u)] for x in h]
    ans = []
    for i, col in enumerate(zip(*u)):
        z = [dot(col, r) - 2 * (i == j) for j, r in enumerate(zip(*y))]
        assert sorted(z) == [0] * (n - 1) + [2]
        ans.append(z.index(2))
    assert sorted(ans) == list(range(n))
    return tuple(ans)


def verify(p, q, s, stats):
    n = len(p)
    v = c(p) + c(q)
    f = c(mul(p, q))
    assert o(p, q) == 1 and v + f == n + 2
    m, h = systems(p, q, s)
    rows = words(p, q, s)
    assert invariants(2 * n, rows) == invs(m)
    stats["H"] += 1
    if ords(m) != 2:
        return
    assert det(m) == 2 and schreier(n, rows) == invs(h)
    stats["kernel"] += 1
    stats["nontrivial K_ab"] += int(ords(h) != 1)
    pi = canonical(p, q, s, m)
    assert c(pi) == f and c(mul(pi, pi)) == 2 * f - 1
    labels = list(zip(*delta(p, q)))
    assert [labels[i] for i in s] == [labels[i] for i in pi]
    parts = [
        [i for row in cycles(p) for i in row if labels[i] == val]
        for val in sorted(set(labels))
    ]
    j = cyc(n, *parts)
    b = len(parts)
    k = b - v + 2
    assert o(j, pi) == k
    a = f - c(s)
    assert a == n - c(mul(s, inv(pi))) and c(mul(s, s)) == 2 * f - 1 - 2 * a
    for sign in (1, -1):
        cols = delta(p, q)
        if sign < 0:
            del cols[c(p)]
        del cols[0]
        for z in cycles(pi):
            if sign == 1 and len(z) % 2:
                continue
            col = [0] * n
            for i, x in enumerate(z):
                col[x] = (-sign) ** i
            cols.append(col)
        assert len(cols) == n and det(cols) ** 2 == (1 if sign == 1 else ords(h))
    if v + c(mul(s, s)) + c(mul(p, s, q, s)) != 2 * n + 2:
        return
    stats["cycle"] += 1
    stats["off tree"] += int(k > 1)
    stats["changed"] += int(a > 0)
    assert c(mul(p, pi, q, pi)) == v - 1
    assert c(mul(p, pi, q, s)) == v - 1 + a
    r, d = mul(p, inv(j)), mul(q, j)
    d1 = mul(j, pi, d, inv(pi), inv(j))
    base = mul(j, pi, inv(j), pi)
    final = mul(r, d1, base)
    assert c(base) == 2 * k - 1 and final == mul(p, pi, q, pi)
    assert 2 * n - c(r) - c(d) == 2 * b - v
    assert 2 * n - c(r) - c(d) + c(base) - c(final) == 4 * (k - 1)


def main():
    stats = Counter()
    p = (6, 2, 1, 4, 5, 3, 0)
    q = (1, 4, 6, 0, 3, 2, 5)
    s = (5, 6, 4, 3, 2, 0, 1)
    verify(p, q, s, stats)
    assert stats["cycle"] == 1 and tuple(map(ords, systems(p, q, s))) == (2, 9)
    verify(q, p, s, stats)
    p = (4, 3, 1, 2, 0)
    q = (2, 4, 3, 0, 1)
    s = (2, 3, 0, 1, 4)
    assert tuple(map(ords, systems(p, q, s))) == (18, 1)
    assert c(mul(p, q)) == c(mul(p, s, q, s))
    verify(p, q, s, stats)
    verify((4, 2, 3, 1, 0), (3, 0, 1, 2, 4), (2, 4, 0, 1, 3), stats)
    rng = Random(76523)
    for n in range(1, 9):

        def perm(n=n):
            return tuple(rng.sample(range(n), n))

        for _ in range(72):
            while True:
                p, q = perm(), perm()
                if o(p, q) == 1 and c(p) + c(q) + c(mul(p, q)) == n + 2:
                    break
            l = perm()
            for s in (perm(), cyc(n, *zip(l[::2], l[1::2]))):
                verify(p, q, s, stats)
    print(dict(stats))
    assert min(stats.values()) > 0


if __name__ == "__main__":
    main()
