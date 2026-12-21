"""Check synchronization at both endpoints and intermediate prefixes."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_residue_complements import cycles, inv
from verify_simultaneous_forest import comp, orbits, plane, rows
from verify_three_forests import bits, det


def restricted(p, v):
    t = []
    for i in v:
        j = p[i]
        while j not in v:
            j = p[j]
        t.append(v.index(j))
    return tuple(t)


def registered_parallel(a, b, c):
    n = len(a)

    def read(a, b):
        p = [None] * n
        for v in cycles(a):
            u = restricted(b, v)
            full = tuple(list(range(1, len(v))) + [0])
            assert len(rows(u)) + len(rows(comp(inv(u), full))) == len(v) + 1
            for i, j in enumerate(u):
                p[v[i]] = v[j]
        return tuple(p)

    p = read(a, b)
    assert p == read(b, a)
    assert len(rows(p)) == sum(
        bool(set(x) & set(y)) for x, y in product(cycles(a), cycles(b))
    )
    r = len(set(orbits(p, c)))
    assert r == len(rows(p)) + len(rows(c)) - n
    assert r == len(rows(p)) + 2 - len(rows(a)) - len(rows(b))
    return p, r


def prefixes(c, rng):
    n = len(c)
    k = inv(c)
    if not rng:
        for t in permutations(range(n)):
            if len(rows(t)) + len(rows(comp(inv(t), k))) == n + len(rows(k)):
                yield t
        return
    t = tuple(range(n))
    yield t
    while t != k:
        z = rng.choice([z for z in cycles(comp(inv(t), k)) if len(z) > 1])
        i, j = rng.sample(list(z), 2)
        u = list(t)
        u[i], u[j] = u[j], u[i]
        t = tuple(u)
        yield t


def test(a, b, c, stats, rng=None):
    n = len(a)
    if any(
        len(set(orbits(p, q))) != 1 or not plane(p, q)
        for p, q in ((a, b), (a, c), (b, c))
    ):
        return
    if sum(len(rows(p)) for p in (a, b, c)) != n + 2:
        return
    x = comp(inv(a), c)
    y = comp(inv(b), c)
    if len(set(orbits(x, y))) != 1 or not plane(x, y):
        return
    if not det(bits(rows(x)[1:] + rows(y)[1:] + rows(c), n)):
        return
    assert det(bits(rows(a)[1:] + rows(b)[1:] + rows(c), n))
    p, r = registered_parallel(a, b, c)
    q, s = registered_parallel(x, y, c)
    t = len(set(orbits(p, q, c)))
    assert t <= min(r, s)
    stats["passed"] += 1
    stats["strict"] += t < min(r, s)
    stats["both"] += min(r, s) < len(rows(c))
    for u in prefixes(c, rng):
        stats["prefixes"] += 1
        f, h = comp(a, u), comp(b, u)
        assert len(set(orbits(f, h))) == 1
        size = n - len(rows(u))
        ra, rb = (len(rows(z)) - len(set(orbits(z, u))) for z in (a, b))
        assert len(rows(f)) == len(rows(a)) + size - 2 * ra
        assert len(rows(h)) == len(rows(b)) + size - 2 * rb
        g = ra + rb - size
        assert g >= 0
        assert len(rows(f)) + len(rows(h)) + len(rows(c)) == n + 2 - 2 * g
        if g:
            continue
        stats["tight"] += 1
        assert plane(f, h)
        assert det(bits(rows(f)[1:] + rows(h)[1:] + rows(c), n))
        z, _ = registered_parallel(f, h, c)
        if u == inv(c):
            assert z == comp(c, comp(inv(q), inv(c)))
        stats["extra"] += len(set(orbits(c, p, q, z))) < t


def insert(p, i):
    u = list(p) + [len(p)]
    u[-1], u[i] = u[i], u[-1]
    return tuple(u)


def generated(n, rng):
    a = b = c = (0,)
    for j in range(1, n):
        a, b, c = rng.sample([a, b, c], 3)
        i = rng.randrange(j)
        d = next(x for x in cycles(comp(inv(a), b)) if i in x)
        a, b, c = insert(a, i), insert(b, rng.choice(d)), c + (j,)
    return a, b, c


if __name__ == "__main__":
    stats = Counter()
    for n in range(1, 5):
        for a, b, c in product(permutations(range(n)), repeat=3):
            test(a, b, c, stats)
    rng = Random(427)
    for _ in range(100):
        a, b, c = generated(15, rng)
        test(a, b, c, stats, rng)
    print(dict(stats))
