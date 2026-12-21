"""Check signed folding and imprimitive lifts in pinning-cycle-products-in-the-folded-schreier-graph.md."""

from itertools import combinations, permutations
from math import comb

from verify_local_pair_slopes import roots
from verify_transport_folds import (
    blocks,
    permutation,
    plane,
    rows,
)
from verify_transport_folds import inverse as inv
from verify_transport_folds import multiply as mul
from verify_two_block_return_endomorphism import eliminate


def letters(t):
    z = [0] * len(t)
    for j, cyc in enumerate(rows(t), 1):
        assert len(cyc) % 2 == 0
        for h, i in enumerate(cyc):
            z[i] = (-1) ** h * j
    return z


def fold(s, t, pins):
    k = mul(s, t)
    v = blocks(s)
    w = [j + 1 + max(v) for j in blocks(mul(k, t))]
    parent = list(range(max(w) + 1))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def link(i, j):
        if root(i) == root(j):
            return False
        parent[root(i)] = root(j)
        return True

    for i in pins:
        link(v[i], w[i])
    z = letters(t)
    arcs = [(w[i], v[j], z[i]) for i, j in enumerate(k)]
    arcs += [(b, a, -c) for a, b, c in arcs]
    while True:
        seen = {}
        changed = False
        for i, j, c in arcs:
            h = seen.setdefault((root(i), c), j)
            changed |= link(h, j)
        if not changed:
            break
    numbering = {r: j for j, r in enumerate(sorted({root(i) for i in parent}))}
    return tuple([numbering[root(i)] for i in vv] for vv in (v, w))


def witness(s, t, pins):
    v, w = fold(s, t, pins)
    n = max(v + w) + 1
    one = tuple(range(2 * n))
    z = letters(t)
    k = mul(s, t)
    c = {}
    for r in range(1, max(z) + 1):
        part = {}
        for i, j in enumerate(k):
            if abs(z[i]) != r:
                continue
            a, b = w[i], v[j]
            if z[i] < 0:
                a, b = b, a
            assert part.setdefault(a, b) == b
        unused = sorted(set(range(n)) - set(part.values()))
        part.update(zip(sorted(set(range(n)) - part.keys()), unused, strict=True))
        c[r] = tuple(2 * part[i // 2] + i % 2 for i in one)
        c[-r] = inv(c[r])
    flip = [tuple(i ^ (i // 2 == j) for i in one) for j in range(n)]
    y = [mul(p, flip[w[0]]) for p in flip]
    c = {r: mul(p, flip[w[0]]) for r, p in c.items()}
    x = [mul(y[a], inv(c[r])) for a, r in zip(v, z, strict=True)]
    u = [mul(x[i], x[j]) for i, j in enumerate(t)]
    for i, j in enumerate(k):
        assert y[v[j]] == mul(c[z[i]], mul(inv(y[w[i]]), c[-z[i]]))
        assert u[i] == mul(y[v[i]], inv(y[w[i]]))
        assert u[j] == mul(x[t[i]], x[i])
    assert all(u[i] == one for i in pins)
    assert (n == 1) == all(p == one for p in u)
    assert len(set(y)) == n and y[w[0]] == one
    return n


def lift(pi):
    s, t = [], []
    for j, l in enumerate(pi):
        i, b = 12 * j, 12 * l
        s.extend([(i + 1, i + 2), (i + 4, i + 5), (i + 8, i + 11), (i + 9, i + 10)])
        t.extend(
            [
                (i, i + 4, i + 2, i + 1),
                (i + 3, b + 8, i + 5, b + 10),
                (i + 6, i + 11, i + 9, i + 7),
            ]
        )
    s.append(tuple(12 * j + r for j in range(len(pi)) for r in (0, 3, 6, 7)))
    return permutation(*s), permutation(*t)


def words(s, t, pins):
    z = letters(t)
    return [
        [z[i] for i in cyc]
        for cyc in rows(mul(s, t))
        if not set(pins).intersection(cyc)
    ]


def free_rank(words, n):
    pivots = {}
    for w in words:
        b = 0
        for i in w:
            b ^= 1 << (abs(i) - 1)
        while b:
            h = b.bit_length()
            if h in pivots:
                b ^= pivots[h]
            else:
                pivots[h] = b
                break
    return n - len(pivots)


def check():
    tot = 0
    for t, s in roots():
        base = [r[0] for r in rows(mul(s, t))]
        for count in range(len(base) + 1):
            for pins in combinations(base, count):
                witness(s, t, pins)
                tot += 1
    print("Verified imprimitive witnesses for", tot, "choices of action and pins")
    s = permutation((0, 1, 4), (2, 7, 3), (5, 6))
    t = permutation((0, 1, 2, 3), (4, 5, 6, 7))
    assert witness(s, t, ()) == 6 and witness(s, t, (0,)) == 1
    eliminate(words(s, t, (0,)), 2)
    for n in range(1, 7):
        hits = 0
        s0, t0 = lift(tuple(range(n)))
        d = mul(t0, t0)
        for pi in permutations(range(n)):
            s, t = lift(pi)
            assert s == s0 and mul(t, t) == d and plane(s, d)
            assert len(set().union(*fold(s, t, ()))) == 6 * n + 2
            assert len(set().union(*fold(s, t, (0,)))) == 1
            a = tuple((j + 1) % n for j in pi)
            r = n + 1 - len(rows(a)) - len(rows(pi))
            assert len(rows(mul(s, t))) == 3 * n + 1 - r
            ws = words(s, t, (0,))
            assert free_rank(ws, 3 * n) == r
            if r == 0:
                eliminate(ws, 3 * n)
                hits += 1
        assert hits == comb(2 * n, n) // (n + 1)
        print(n, "copies,", hits, "trivial quotients")


if __name__ == "__main__":
    check()
