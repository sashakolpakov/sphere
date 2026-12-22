"""Check bounded insertions and recovery of the positive quotient."""

from collections import Counter
from random import Random

from verify_all_commuting_registers import invariants
from verify_half_turn_group import actual
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def insert(v, root, second):
    t = len(v)
    w = list(v)
    w[root] = t
    w.extend((t + 1, v[root]) if second else (v[root], t + 1))
    return tuple(w)


def data(v, root):
    n = len(v)
    q = n // 2
    b = tuple(i ^ 1 for i in range(n))
    other = mul(inv(v), b, v)
    assert c(v) + c(mul(b, v)) + o(b, other) == q + 3
    assert o(b, v) == 1
    plus = [None] * q
    for x in [root] + list(range(n)):
        if plus[x // 2] is not None:
            continue
        while plus[x // 2] is None:
            plus[x // 2] = x
            x = b[other[x]]
        assert x == plus[x // 2]
    l = tuple(other[i] // 2 for i in plus)
    p = tuple(v[i] // 2 for i in plus)
    assert c(l) == o(b, other)
    assert o(p, l) == 1
    return b, plus, p, l


def lift(v, root):
    n = len(v)
    q = n // 2
    b, plus, p, l = data(v, root)
    w = mul(b, v)
    if c(w) % 2 == 0:
        return None
    part = {x: i for i, orbit in enumerate(orbs(p)) for x in orbit}
    s = tuple(range(q))
    for orbit in orbs(l):
        row = [x for x in orbit if x != root // 2]
        for y in row[:0:-1]:
            x = row[0]
            a, h = part[x], part[y]
            if a != h:
                s = mul(s, cyc(q, (x, y)))
                part = {i: a if g == h else g for i, g in part.items()}
    if len(set(part.values())) != 1:
        return None
    t = mul(s, inv(l))
    assert c(s) + c(t) == q + c(l)
    assert c(mul(p, inv(s))) == 1
    u = [None] * n
    for j, i in enumerate(plus):
        u[i] = plus[s[j]]
        u[i ^ 1] = plus[t[j]] ^ 1
    u = mul(cyc(n, (root, root ^ 1)), tuple(u))
    a = mul(v, inv(u))
    assert c(a) == 1
    assert mul(*([a] * q)) == b
    assert u[root] == b[root]
    assert c(u) + c(v) + c(w) == n + 2
    assert o(u, b) == c(u) - q + 1
    return u


def checked(v, stats):
    n = len(v)
    b = tuple(i ^ 1 for i in range(n))
    old = actual(v, b, 0)
    expected = invariants(n, old)
    stats["original lift", lift(v, 0) is not None] += 1
    if c(mul(b, v)) % 2 == 0:
        v = insert(v, 0, True)
        data(v, 0)
    if len(v) % 4 == 2:
        v = insert(v, 0, False)
        data(v, 0)
    root = len(v)
    v = insert(v, 0, False)
    b, _, _, _ = data(v, root)
    stats["pairs added", (len(v) - n) // 2] += 1
    assert len(v) % 4 == 2
    u = lift(v, root)
    w = mul(b, v)
    raw = [
        [x + 1 for x in row] for g in (u, v, w) for row in orbs(g) if root not in row
    ]
    raw.append([root + 1])
    assert invariants(len(v), raw) == expected


def main():
    stats = Counter()
    rng = Random(48164)
    for q in range(1, 9):
        n = 2 * q
        b = tuple(i ^ 1 for i in range(n))
        for _ in range(230):
            v = tuple(rng.sample(range(n), n))
            if o(b, v) == 1 and c(v) + c(mul(b, v)) + o(b, mul(inv(v), b, v)) == q + 3:
                checked(v, stats)
    print(stats)
    assert len(stats) == 5


if __name__ == "__main__":
    main()
