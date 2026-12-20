"""Verify the twelve-site components and both label obstructions."""

from collections import Counter
from random import Random

from verify_residue_complements import cycles, inv, mul, prefix
from verify_three_active_roles import canonical, ids, path, rotations, two
from verify_two_roles_positive_lists import system


def repaired(v):
    w = list(v)
    i, j = [i for i, x in enumerate(v) if i == x]
    w[i], w[j] = j, i
    return tuple(w)


def remove(v, i):
    j = v[i]
    assert v[j] == i and i != j
    w = list(v)
    w[i], w[j] = i, j
    return tuple(w)


def around(t, u, x):
    rows = Counter()
    for c in cycles(mul(t, u)):
        w = canonical(tuple(x[i] for i in c))
        if w:
            rows[w] += 1
    return rows


def check_assignment(p, q, r, t, m, forward):
    n = 2 * m
    assert mul(t, t) == tuple(range(n)) and all(i != x for i, x in enumerate(t))
    assert mul(t, q, t) == r
    lab = ids(q, r)
    names = {}
    opposite = set()
    for i in range(n):
        u, v = lab[i], lab[t[i]]
        assert u != v
        if u not in names:
            k = len(names) // 2 + 1
            names[u], names[v] = k, -k
        assert names[u] == -names[v]
        if (i < m) != (t[i] < m):
            opposite.add(abs(names[u]))
    letters = [names[i] for i in lab]
    words = around(p, t, letters)
    assert not any(abs(j) in opposite for w in words for j in w)
    if opposite:
        return
    assert words == around(p[:m], t[:m], letters)
    changes = set()
    for i in range(m):
        if forward[i] == forward[t[i]]:
            changes.add(abs(letters[i]))
    for i in range(m):
        assert (forward[p[t[i]]] != forward[i]) == (abs(letters[i]) in changes)
    for w in words:
        assert sum(abs(i) in changes for i in w) % 2 == 0
    if changes:
        return
    assert all(t[i] // 2 == t[i ^ 1] // 2 for i in range(m))
    contracted = [tuple(g[i] // 2 for i in range(0, m, 2)) for g in (p, t)]
    old = around(*contracted, letters[:m:2])
    assert old + old == words


def pair_maps(q, r, u, v):
    maps = []
    for target in v:
        t = {u[0]: target}
        todo = [u[0]]
        for i in todo:
            for x, y in [(q, r), (r, q)]:
                j, k = x[i], y[t[i]]
                if j not in t:
                    t[j] = k
                    todo.append(j)
        if set(t.values()) == set(v) and all(
            t[q[i]] == r[t[i]] and t[r[i]] == q[t[i]] for i in u
        ):
            maps.append(t)
    return maps


def check(poles, rows, rng):
    a, lam, mu, read, words = rotations(poles, rows)
    b = repaired(path(a, lam))
    m = len(a)
    n = 2 * m
    forward = [int(lam[i] != (i ^ 1)) for i in range(m)]
    assert all(forward[a[i]] != forward[i] for i in range(m))
    p = two(a, b)
    full = tuple((i + m) % n for i in range(n))
    t = two(mu, mul(mu, lam))
    star = mul(t, full, t)
    assert mul(star, full) == two(lam, inv(lam))
    assert len(cycles(mul(star, full, p))) == m + 2
    assert around(p, t, read * 2) == Counter(
        canonical(w) for w in words * 4 if canonical(w)
    )
    for i in range(m):
        q = remove(full, i)
        r = mul(t, q, t)
        y = mul(q, p)
        Q = mul(p, q, p)
        assert len(cycles(y)) == 1 and prefix(Q, y) and prefix(r, y)
        assert len(cycles(mul(r, q, p))) == m
        assert len(set(ids(p, q))) == 1
        assert repaired(r) == star
        lab = ids(q, r)
        assert set(Counter(lab).values()) == {12}
        blocks = ids(mul(star, full), p)
        assert {i for i in range(n) if blocks[i] == 0} == set(range(m))
        orbit = cycles(y)[0]

        def rename(perm, orbit=orbit):
            return mul(inv(orbit), perm, orbit)

        P = mul(p, t)
        assert mul(P, r) == mul(Q, P)
        system(rename(P), rename(Q))
        check_assignment(p, q, r, t, m, forward)
    parts = {j: [i for i in range(n) if lab[i] == j] for j in set(lab)}
    e, f = lab[m - 1], lab[t[m - 1]]
    chords = [j for j in parts if j not in (e, f)]
    options = {}
    for u, first in parts.items():
        for v, second in parts.items():
            if u == v:
                assert all(
                    any(x == y for x, y in d.items())
                    or any(d[y] != x for x, y in d.items())
                    for d in pair_maps(q, r, first, second)
                )
            elif u in chords and v in chords or {u, v} == {e, f}:
                opts = pair_maps(q, r, first, second)
                assert len(opts) == (2 if u == e or u == f else 12)
                options[u, v] = opts

    for _ in range(120):
        test = [-1] * n
        rng.shuffle(chords)
        for u, v in [(e, f), *zip(chords[::2], chords[1::2], strict=True)]:
            for i, j in rng.choice(options[u, v]).items():
                test[i], test[j] = j, i
        check_assignment(p, q, r, tuple(test), m, forward)


if __name__ == "__main__":
    rng = Random(600102)
    check([(1, 2, 3)], [(1, 2, -3)], rng)
    check([(1, 2, 3), (4, 5, 6)], [(1, 2, 4), (3, 5, -6)], rng)
    check([(1, 2, 3), (4, 5, 6), (7, 8, 9)], [(1, 4, 7), (2, 5, 8), (3, -9, 6)], rng)
    check(
        [(1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11, 12)],
        [(-1, 4, 7), (10, 8, 6), (2, 11, 9), (12, 3, 5)],
        rng,
    )
    print(
        "Verified the path, twelve-site pairing factors, signs, word recovery and both obstructions."
    )
