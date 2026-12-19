"""Check the three reversed bijections and the two-tree deletion record."""

from itertools import product
from random import Random

from verify_involution_square_trees import construct
from verify_relative_involutions import binary_rank, compose, cycles, inverse, mixed
from verify_visible_component_pins import flag_matchings, regina, transports

TYPES = (
    (0, 26, 15),
    (1, 10),
    (2, 9),
    (3, 12, 29),
    (4, 23, 25),
    (5, 6),
    (7, 20, 27),
    (8, 28, 19),
    (11, 24, 16),
    (13, 22),
    (14, 21),
    (17, 18),
)
TYPE = {r: t for t, part in enumerate(TYPES) for r in part}
MATCH = {1: 2, 2: 1, 6: 7, 7: 6, 9: 10, 10: 9}
LENGTH = {1: 4, 2: 4, 6: 9, 7: 9, 9: 6, 10: 6}


def old_table(rows):
    b, c = transports(rows)
    k = compose(c, b)
    y = compose(k, inverse(c))
    z = compose(b, k)
    w = compose(y, z)
    j = compose(inverse(k), z)
    return k, y, z, w, j


def role_table():
    k, y, z, w, j = old_table([(0,)] * 4)
    assert tuple(tuple(t) for t in cycles(w)) == TYPES
    pairs = [tuple(sorted([TYPE[t], TYPE[j[t]]])) for t in range(30)]
    assert {tuple(sorted([pairs[i], pairs[k[i]], pairs[z[i]]])) for i in range(30)} == {
        ((0, 5), (1, 2), (3, 4)),
        ((1, 2), (5, 8), (6, 7)),
        ((0, 8), (3, 4), (6, 7)),
        ((4, 11), (6, 7), (9, 10)),
        ((0, 8), (3, 11), (9, 10)),
    }
    assert compose(y, k, z) == compose(k, k)


def count(p):
    return sum(1 for _ in cycles(p))


def prefix_check(early, late):
    tags = {i: t for t, part in enumerate(cycles(early)) for i in part}
    # Transposition triangle equality detects noncrossing with inherited orders.
    delta = compose(late, inverse(early))
    assert count(early) + count(delta) == len(early) + count(late)
    out = [None] * len(late)
    for part in cycles(late):
        by_tag = {}
        for i in part:
            by_tag.setdefault(tags[i], []).append(i)
        for sub in by_tag.values():
            for i, j in zip(sub, sub[1:] + sub[:1]):
                out[i] = j
    assert out == early


def verify(sphere):
    rows = flag_matchings(sphere)
    rows = (tuple(range(len(rows[0]))), *rows)
    rows = tuple(rows[r] for r in (3, 0, 2, 1))
    m = len(rows[0])
    q = 30 * m
    k, y, z, w, j = old_table(rows)
    types = [TYPE[i // (6 * m) * 6 + i % 6] for i in range(q)]
    wi = inverse(w)
    for part in cycles(w):
        a = types[part[0]]
        assert all(types[i] == a for i in part)
        if a in MATCH:
            assert len(part) == LENGTH[a]
            assert all(types[j[i]] == MATCH[a] and j[w[i]] == wi[j[i]] for i in part)
    bb, yy, zz, _, _ = construct(rows)
    kk = compose(bb, zz)
    jj = compose(inverse(kk), zz)
    ww = compose(yy, zz)
    n = len(kk)
    new = list(range(q, n))
    s = list(range(n))
    t = s.copy()
    zi = inverse(zz)
    for h in new:
        i = zi[h]
        s[h], s[i] = i, h
        t[h], t[k[i]] = k[i], h
    assert compose(k + new, s) == kk and compose(s, j + new, s) == jj
    assert compose(t, y + new, t) == list(yy)
    assert compose(z + new, s) == list(zz)
    first = compose(w + new, s)
    second = compose(y + new, t, y + new, first)
    assert compose(t, second) == ww
    for prev in (w + new, first, second):
        prefix_check(prev, ww)
    assert compose(inverse(w + new), first) == s and compose(ww, inverse(second)) == t
    assert binary_rank(kk, zz) == n
    known = {s[i]: s[j[i]] for i in range(q) if types[i] in MATCH}
    union = {
        i
        for part in cycles(ww)
        if any(a < q and types[a] in MATCH for a in part)
        for i in part
    }
    assert all(len(part) >= 4 for part in cycles(ww) if part[0] in union)
    p = list(range(n))
    Random(832).shuffle(p)
    other = compose(p, jj, inverse(p))
    partial = {p[i]: i for i in union}
    assert all(partial[other[p[i]]] == u for i, u in known.items())
    known.update((s[h], s[h]) for h in new)
    assert all(jj[i] == a for i, a in known.items())
    assert all({i, kk[i], zz[i]}.intersection(known) for i in range(n))
    print(f"{m} black flags, {n - q} joins, {len(known)} arrows meet all {n} rows.")


def compare():
    roots = [mixed(bits) for bits in product((0, 1), repeat=3)]
    assert len({r[:3] for r in roots}) == 1
    for _, _, z, k in roots:
        for *_, l in roots:
            if l != k:
                delta = [int(i != j) for i, j in zip(k, l)]
                weights = {delta[i] + delta[k[i]] + delta[z[i]] for i in range(len(k))}
                assert 1 not in weights and 3 in weights


if __name__ == "__main__":
    role_table()
    compare()
    for tri in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        verify(tri)
