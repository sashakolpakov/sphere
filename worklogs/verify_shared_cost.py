"""Check linear excess at fully simple outputs via free substitutions."""

from itertools import combinations

from verify_forced_double_merges import BLOCK
from verify_residue_complements import cycles, inv, mul, prefix
from verify_two_hub_rotations import c, o, plane


def place(r, ix, n):
    out = list(range(n))
    for i, j in enumerate(r):
        out[ix[i]] = ix[j]
    return tuple(out)


def split_pair(n, *pairs):
    a = list(range(n))
    for i, j in pairs:
        a[i], a[j] = a[j], a[i]
    return tuple(a)


def local():
    _, u, v, w = [f + tuple(12 + i for i in f) for f in BLOCK]
    t = split_pair(24, (1, 13))
    h = split_pair(24, (9, 21), (10, 22))
    return mul(u, t), mul(v, t), mul(w, h)


def example():
    other = iter(range(24, 46))
    ix = [i if i in (1, 13) else next(other) for i in range(24)]
    u, v, a = [place(r, range(24), 46) for r in local()]
    x, y, b = [place(r, ix, 46) for r in local()]
    t = split_pair(46, (1, 13))
    return a, mul(u, mul(t, x)), mul(v, mul(t, y)), b


def copies(k):
    n = 45 * k + 1
    ps = [tuple(range(n))] * 4
    for i in range(k):
        names = [0] + list(range(1 + 45 * i, 46 + 45 * i))
        ps = [mul(p, place(q, names, n)) for p, q in zip(ps, example(), strict=True)]
    return ps


def reduce_word(w):
    out = []
    for i in w:
        if out and out[-1] == -i:
            out.pop()
        else:
            out.append(i)
    while out and out[0] == -out[-1]:
        out = out[1:-1]
    return out


def eliminate(*ps, root=None):
    rel = [[i + 1 for i in z] for x in ps for z in cycles(x) if root not in z]
    for _ in range(len(ps[0]) - (root is not None)):
        cand = [
            (len(r), i, j)
            for i, r in enumerate(rel)
            for j, g in enumerate(r)
            if r.count(g) + r.count(-g) == 1
        ]
        _, i, j = min(cand)
        r = rel.pop(i)
        g = r[j]
        h = r[j + 1 :] + r[:j]
        s = {-g: h, g: [-k for k in h[::-1]]}
        rel = [
            z for r in rel if (z := reduce_word([y for x in r for y in s.get(x, [x])]))
        ]
    assert not rel


def cost(u, v, w):
    s = {i for i, j in enumerate(w) if i != j}
    verts = sum(bool(s.intersection(z)) for p in (u, v) for z in cycles(p))
    seen = set(s)
    q = 0
    while seen:
        q += 1
        t = {seen.pop()}
        while True:
            old = set(t)
            for p in (u, v):
                for z in cycles(p):
                    if t.intersection(z):
                        t.update(s.intersection(z))
            if t == old:
                break
        seen.difference_update(t)
    return len(w) - c(w) + 1 + len(s) - verts + q


def check(ps):
    a, u, v, b = ps
    n = len(a)
    for p in range(4):
        xs = [mul(inv(ps[p]), ps[j]) for j in range(4) if j != p]
        assert sum(map(c, xs)) == n + 2
        for x, y in combinations(xs, 2):
            assert o(x, y) == 1 and plane(x, y)
            assert all(
                len(set(t).intersection(s)) <= 1 for t in cycles(x) for s in cycles(y)
            )
    x, y, z = [mul(p, inv(a)) for p in ps[1:]]
    assert prefix(a, inv(z)) and c(x) + c(y) == c(u) + c(v)
    assert plane(u, v) and o(u, v) == 1
    if n == 46:
        eliminate(x, y, z)
        eliminate(x, y, z, root=0)
    return cost(x, y, inv(a)), cost(u, v, b)


if __name__ == "__main__":
    eliminate(*local())
    for t in range(1, 5):
        ls = check(copies(t))
        print(t, 45 * t + 1, ls)
        assert ls == (23 * t + 1, 23 * t + 1)
