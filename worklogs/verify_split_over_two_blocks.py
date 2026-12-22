"""Construct and reverse the alternating two-block split."""

from collections import Counter
from itertools import pairwise, permutations, product
from random import Random

from verify_klein_loop_contractions import index
from verify_three_bank_involution import rotate
from verify_three_bank_positive_conjugator import INV, prefix, pure
from verify_three_letter_square_root import c, inv, mul, orbits, rank2


def merged(values, a, b):
    return {i: (a if x == b else x) for i, x in values.items()}


def connected(slots, marks):
    joined = dict(marks)
    for t in range(2):
        sub = [j for j in slots if j[0] == t]
        for j in sub[1:]:
            joined = merged(joined, joined[sub[0]], joined[j])
    return len(set(joined.values())) == 1


def alternating(slots, marks):
    joins = []
    while len(slots) > 2:
        assert len(slots) == 2 * len(set(marks.values()))
        for h in range(len(slots)):
            ring = slots[h:] + slots[:h]
            i, j, k = ring[:3]
            if marks[i] == marks[k] or not connected([i, k] + ring[3:], marks):
                continue
            assert i[0] == k[0] and j[0] != i[0]
            joins.append((i, k))
            marks = merged(marks, marks[i], marks[k])
            slots = [i] + ring[3:]
            break
        else:
            raise AssertionError
    assert len(set(marks.values())) == 1
    return joins


def pieces(n, blocks, tree):
    rot = []
    for t in range(2):
        d = {i: i for i in range(n)}
        for edges in tree:
            for a, b in edges:
                if a[0] == t:
                    d = merged(d, d[a[1]], d[b[1]])
        w = []
        for block in blocks:
            for label in sorted({d[i] for i in block}):
                w.append([i for i in block if d[i] == label])
        rot.append(rotate(n, w))
    s, v = rot
    e = rotate(n, blocks)
    assert mul(s, v) == e and prefix(s, e) and len(orbits(s, v)) == len(blocks)
    return s, inv(v)


def split(p, q, e):
    n = len(p)
    r = mul(inv(q), p)
    h = index(orbits(r))
    marks = {(t, i): h[j] for i, j in enumerate(inv(q)) for t, j in ((0, i), (1, j))}
    blocks = orbits(e)
    choices = [
        (k, ((0, i), (0, j)), ((1, i), (1, j)))
        for k, w in enumerate(blocks)
        for i, j in pairwise(w)
    ]

    def good(rows):
        return rank2(c(r), [[marks[i] + 1 for i in w] for w in rows]) == 1

    rows = [a + b for _, a, b in choices]
    assert good(rows)
    tree = [[] for _ in blocks]
    for i, (k, a, b) in enumerate(choices):
        rows[i] = a
        if not good(rows):
            rows[i] = b
        assert good(rows)
        tree[k].append(rows[i])
    for k, w in enumerate(blocks):
        d = marks.copy()
        for t, edges in enumerate(tree):
            if k != t:
                for a, b in edges:
                    d = merged(d, d[a], d[b])
        assert len(set(d.values())) == len(w)
        slots = [(t, i) for i in w for t in range(2)]
        tree[k] = alternating(slots, d)
        assert good([row for part in tree for row in part])
    s, t = pieces(n, blocks, tree)
    assert c(mul(p, s, inv(q), t)) == 1
    return s, t


def double(p, q, e, s, t, stats, labels=False):
    n = len(p)
    f = inv(p) + tuple(n + i for i in q)
    g = tuple(range(n, 2 * n)) + tuple(range(n))
    u = s + tuple(n + i for i in t)
    pi = mul(inv(f), u, g)
    assert len(orbits(f, g)) == 1 and c(f) + c(g) + c(mul(g, inv(f))) == 2 * n + 2
    assert c(pi) == 1 and c(f) + c(g) == c(u) + 1
    assert prefix(u, pi) == (c(mul(p, e, inv(q), inv(e))) == n + 1 - c(e))
    assert mul(s, inv(t)) == e
    assert mul(pi, pi)[:n] == mul(p, s, inv(q), t)
    v = mul(pi, inv(u))
    assert mul(v, v)[:n] == mul(p, e, inv(q), inv(e))
    if labels:
        part = index(orbits(g, u))
        assert len(set(part.values())) == c(e)
        for z in product(range(6), repeat=c(e)):
            w = tuple(z[part[i]] for i in range(n))
            x = tuple(INV[y] for y in w) + w
            assert all(x[j] == x[i] for i, j in enumerate(u)) and pure(x, orbits(g))
            assert pure(w, orbits(p) + orbits(q)) == pure(x, orbits(f))
            stats["word assignments"] += 1
    stats["actions"] += 1
    if mul(e, e) == tuple(range(n)):
        assert {i for i, j in enumerate(s) if i != j}.isdisjoint(
            i for i, j in enumerate(t) if i != j
        )
        assert mul(u, g, u, g, u, g, u, g) == tuple(range(2 * n))
        stats["dihedral"] += 1


def main():
    stats = Counter()
    rng = Random(43905)
    for n in range(2, 18):
        for _ in range(12):
            slots = [(t, i) for i in range(n) for t in range(2)]
            labels = list(range(n)) + [rng.randrange(n) for _ in range(n)]
            rng.shuffle(labels)
            marks = dict(zip(slots, labels, strict=True))
            if not connected(slots, marks):
                continue
            tree = alternating(slots, marks)
            pieces(n, [list(range(n))], [tree])
            stats["alternating"] += 1
    for n in range(1, 5):
        cyc = tuple(range(1, n)) + (0,)
        ps = [p for p in permutations(range(n)) if prefix(p, cyc)]
        for p, q in product(ps, repeat=2):
            if len(orbits(p, q)) != 1:
                continue
            for e in permutations(range(n)):
                if c(e) != c(p) + c(q) - 1:
                    continue
                a = index(orbits(e))
                words = [[a[i] + 1 for i in w] for w in orbits(p) + orbits(q)]
                if rank2(c(e), words):
                    continue
                s, t = split(p, q, e)
                double(p, q, e, s, t, stats, n <= 3)
    p = (0, 2, 1, 4, 3)
    q = (1, 2, 3, 4, 0)
    e = (2, 1, 3, 0, 4)
    for w in (e, inv(e)):
        assert c(mul(p, w, inv(q))) == c(mul(p, inv(q), w)) == 3
    assert c(mul(p, e, inv(q), inv(e))) == 3
    s, t = split(p, q, e)
    assert s == (3, 1, 2, 0, 4) and t == (2, 1, 0, 3, 4)
    double(p, q, e, s, t, stats, True)
    print(dict(stats))


if __name__ == "__main__":
    main()
