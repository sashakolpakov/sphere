"""Check product recovery in the cubic mother using rightmost composition."""

from collections import Counter
from itertools import product
from math import factorial

from verify_cross_cycle_label_exchanges import reduced_group
from verify_residue_complements import cycles, inv, mul
from verify_ternary_symmetric_fibres import perm


def word(*args):
    z = tuple(range(len(args[0])))
    for a in args:
        z = mul(z, a)
    return z


def components(*g):
    un = set(range(len(g[0])))
    while un:
        s = {min(un)}
        q = list(s)
        for i in q:
            for a in g:
                j = a[i]
                if j not in s:
                    s.add(j)
                    q.append(j)
        un -= s
        yield tuple(q)


def comp(y, z, b, c):
    h = mul(b, c)
    a = word(y, h, y)
    d = word(z, h, inv(z), inv(h))
    assert word(b, h, b) == inv(h)
    assert word(b, a, b) == d
    return h, a, d


def candidates(y, z, b, c):
    h, a, d = comp(y, z, b, c)
    gg = (h, a, d)
    ff = (inv(h), d, a)
    o = list(components(*gg))

    def gen(w):
        if len(w) == len(y):
            yield tuple(w[i] for i in range(len(y)))
            return
        s = next(s for s in o if s[0] not in w)
        i = s[0]
        for j in range(len(y)):
            if j in w:
                continue
            v = w.copy()
            todo = [(i, j)]
            for x, t in todo:
                if x in v:
                    if v[x] != t:
                        break
                    continue
                if t in v or (t == x) != (b[x] == x):
                    break
                v[x] = t
                v[t] = x
                for g, f in zip(gg, ff):
                    todo.append((g[x], f[t]))
            else:
                yield from gen(v)

    return list(gen({}))


def valid(y, z, b):
    return word(b, y, b) == word(z, b, inv(z))


def group(z, b):
    k = mul(b, z)
    x = reduced_group(len(z), [(i + 1, k[i] + 1, -z[i] - 1) for i in range(len(z))])
    return len(x[0])


def close(y, z, gg, F):
    h, a, d = gg
    ff = inv(h), d, a
    iz = inv(z)
    w = {i: i for i in F}
    while True:
        old = len(w)

        def add(i, j):
            assert w.setdefault(i, j) == j
            assert w.setdefault(j, i) == i

        for i, j in list(w.items()):
            for g, f in zip(gg, ff):
                add(g[i], f[j])
            if z[i] in w:
                add(z[j], y[w[z[i]]])
            if y[j] in w:
                add(iz[i], iz[w[y[j]]])
        if len(w) == old:
            return w


y = perm(15, (0, 7), (1, 8), (2, 14), (3, 10), (4, 11), (5, 12), (6, 13))
z = perm(15, (0, 1, 14), (2, 3), (7, 9, 8, 11, 12), (10, 13))
b = perm(15, (0, 9), (1, 11), (2, 12), (3, 13), (4, 8), (5, 10), (6, 7))
c = perm(15, (0, 9), (1, 10), (2, 13), (3, 8), (4, 12), (5, 7), (6, 11))


def copies(r, flags):
    def join(x):
        return tuple(15 * i + j for i in range(r) for j in x) + (15 * r, 15 * r + 1)

    u = tuple(15 * i + j for i, v in enumerate(flags) for j in (c if v else b)) + (
        15 * r,
        15 * r + 1,
    )
    t = perm(15 * r + 2, tuple(range(14, 15 * r, 15)) + (15 * r, 15 * r + 1))
    return join(y), mul(join(z), t), u


def check(r):
    yy, zz, _ = copies(r, (0,) * r)
    assert len(list(components(yy, zz))) == 1
    assert sum(len(cycles(x)) for x in (yy, zz, mul(yy, zz))) == 15 * r + 4
    F = [*range(14, 15 * r, 15), 15 * r, 15 * r + 1]
    stock = {}
    for flags in (
        product(range(2), repeat=r)
        if r < 6
        else [(0,) * r, (1,) * r, tuple(i % 2 for i in range(r))]
    ):
        u = copies(r, flags)[2]
        v = copies(r, [1 - x for x in flags])[2]
        assert valid(yy, zz, u) and valid(yy, zz, v)
        assert group(zz, u) == 0 and group(zz, v) == 0
        stock[flags] = u
        gg = comp(yy, zz, u, v)
        assert sorted(map(len, components(*gg))) == [1, 1] + [4] * (2 * r) + [7] * r
        record = close(yy, zz, gg, F)
        assert tuple(record[i] for i in range(len(u))) == u
        if r <= 4 and not any(flags):
            cand = candidates(yy, zz, u, v)
            assert len(cand) == factorial(r)
            assert [a for a in cand if valid(yy, zz, a)] == [u]
    if r < 6:
        counts = Counter(mul(u, v) for u in stock.values() for v in stock.values())
        assert len(counts) == 3**r
        for h, m in counts.items():
            moved = sum(j != i for i, j in enumerate(h))
            assert moved % 12 == 0 and m == 2 ** (r - moved // 12)
        for u, v in product(stock.values(), repeat=2):
            comp(yy, zz, u, v)


if __name__ == "__main__":
    for r in (1, 2, 3, 4, 5, 13):
        check(r)
    print(
        "Verified orbit reversal, factorial ambiguity, closure, product counts and group tests."
    )
