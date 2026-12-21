"""Split marks by equations on the three known matchings, without a candidate."""

from collections import Counter
from itertools import permutations, product

from verify_simultaneous_forest import comp, inv, orbits, plane, rank, rows


def canon(l):
    d = {}
    return tuple(d.setdefault(v, len(d)) for v in l)


def split(perms, p):
    """One variable per input and output, two offsets per mark."""
    n = len(perms[0])
    rel = {}

    def reduce(x):
        for k in sorted(rel, reverse=True):
            if x >> k & 1:
                x ^= rel[k]
        return x

    for r, e in enumerate(perms):
        for i, j in enumerate(e):
            x = (1 << i) ^ (1 << (j + n))
            if r:
                for k in (i, j + n):
                    x ^= 1 << (2 * n + 2 * p[k] + r - 1)
            x = reduce(x)
            if x:
                rel[x.bit_length() - 1] = x
    return canon((b, reduce(1 << i)) for i, b in enumerate(p))


def trace(perms, marks):
    p = canon(marks)
    while 1:
        yield p
        q = split(perms, p)
        if q == p:
            return
        p = q


def anchored(c, x, y):
    return tuple(range(len(c))), comp(c, inv(x)), comp(c, inv(y))


def record(t, c):
    return t + tuple(t[j] for j in inv(c))


def profile(c, x, y, t):
    return [1 + max(p) for p in trace(anchored(c, x, y), record(t, c))]


def path(m):
    n = 3 * m + 1

    def f(k):
        lab = [(i + 2 - k) // 3 for i in range(n)]
        return tuple(
            i + 1 if i + 1 < n and lab[i + 1] == l else lab.index(l)
            for i, l in enumerate(lab)
        )

    return tuple(f(k) for k in range(3))


def test_growth():
    # Dyadic refinements recover the binary digits of floor(i/3).
    for m in (1, 2, 3, 4, 6, 8, 15, 16, 31, 32):
        c, x, y = path(m)
        n = len(c)
        i, a, b = anchored(c, x, y)
        for s, t in ((a, b), (a, c), (b, c), (x, y), (x, c), (y, c)):
            assert plane(s, t) and len(set(orbits(s, t))) == 1
        assert rank(rows(x) + rows(c) + rows(y)) == n
        p = tuple(j % 3 for j in i)
        steps = list(trace((i, a, b), record(p, c)))
        for k, t in enumerate(steps):
            u = tuple(j % (3 << k) for j in i)
            assert t == canon(record(u, c))
        assert len(steps) == m.bit_length() + 1
    return profile(c, x, y, p)


def test_general():
    stats = Counter()
    for n in range(1, 5):
        ps = list(permutations(range(n)))
        for a, b in product(ps, repeat=2):
            i = tuple(range(n))
            if len(set(orbits(a, b))) != 1 or not plane(a, b):
                continue
            cache = {}
            for c in ps:
                x, y = comp(inv(a), c), comp(inv(b), c)
                if rank(rows(c) + rows(x) + rows(y)) != n:
                    continue
                for t in {canon(u) for u in product(range(3), repeat=n)}:
                    z = record(t, c)
                    if z not in cache:
                        cache[z] = list(trace((i, a, b), z))
                    seq = cache[z]
                    for r in seq:
                        assert all(r[j] == r[n + c[j]] for j in i)
                    stats["checks"] += 1
                    stats["strict"] += len(seq) > 1
                    stats["discrete"] += max(seq[-1]) == n - 1
    return stats


if __name__ == "__main__":
    print("path", test_growth())
    print(dict(test_general()))
