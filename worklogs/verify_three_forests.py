"""Check the exact square in the three-cut calculation."""

from collections import Counter
from itertools import combinations, permutations, product

from verify_residue_complements import cycles, inv
from verify_simultaneous_forest import comp, orbits, plane, rank, rows


def det(a):
    n = len(a)
    if not n:
        return 1
    a = list(map(list, a))
    d = 1
    sign = 1
    for i in range(n):
        p = next((j for j in range(i, n) if a[j][i]), None)
        if p is None:
            return 0
        if p != i:
            a[p], a[i] = a[i], a[p]
            sign = -sign
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                top = a[j][k] * a[i][i] - a[i][k] * a[j][i]
                assert top % d == 0
                a[j][k] = top // d
        d = a[i][i]
    return d * sign


def gram(a):
    t = list(zip(*a, strict=True))
    return [[sum(i * j for i, j in zip(x, y, strict=True)) for y in t] for x in t]


def cuts(u, v):
    n = len(u)
    for s in combinations(range(n), n - rank(rows(u) + rows(v))):
        if rank(rows(u) + rows(v) + [1 << i for i in s]) == n:
            yield set(s)


def bits(r, n):
    return [[(x >> i) & 1 for i in range(n)] for x in r]


def check(a, b, c, stats):
    n = len(a)
    x = comp(inv(a), c)
    y = comp(inv(b), c)
    d = comp(inv(a), b)
    pairs = ((a, b), (a, c), (b, c), (x, y))
    if not all(len(set(orbits(p, q))) == 1 and plane(p, q) for p, q in pairs):
        return
    assert all(len(rows(p)) == len(rows(q)) for p, q in ((x, b), (y, a), (c, d)))
    m = det(bits(rows(x)[1:] + rows(y)[1:] + rows(c)[1:] + [(1 << n) - 1], n))
    stats[abs(m)] += 1
    left = bits(rows(a)[1:] + rows(b)[1:] + rows(d), n)
    t = inv(a)
    nr = len(rows(a)) + len(rows(b)) - 2
    right = left[:nr] + [[w[j] for j in t] for w in left[nr:]]
    left = list(zip(*left, strict=True))
    right = list(zip(*right, strict=True))
    assert det(left) and gram(left) == gram(right)
    diff = [[left[i][j] - right[c[i]][j] for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(nr, n):
            minor = [w[:j] + w[j + 1 :] for w in diff[:i] + diff[i + 1 :]]
            assert abs(det(minor)) == m * m
    if m:
        families = (cuts(x, y), cuts(y, c), cuts(x, c))
        assert any(not (p & q or p & r or q & r) for p, q, r in product(*families))


def install(cycles):
    a = list(range(sum(map(len, cycles))))
    for w in cycles:
        for i, j in zip(w, w[1:] + w[:1], strict=True):
            a[i] = j
    return tuple(a)


def example(k):
    triples = [(3 * i + 1, 3 * i + 2, 3 * i + 3) for i in range(k)]
    x = install([(a, b) for a, b, c in triples] + [(0, *(c for a, b, c in triples))])
    y = install(triples + [(0,)])
    c = install([(b, c) for a, b, c in triples] + [(0, *(a for a, b, c in triples))])
    a = comp(c, inv(x))
    b = comp(c, inv(y))
    stats = Counter()
    check(a, b, c, stats)
    assert stats == {1: 1}

    def rainbow(p, q, r):
        return [
            s for s in cuts(p, q) if all(len(s.intersection(t)) <= 1 for t in cycles(r))
        ]

    u = rainbow(x, y, c)
    v = rainbow(y, c, x)
    assert min(len(s & t) for s in u for t in v) == k - 2


def main():
    stats = Counter()
    for n in range(1, 5):
        for a, b, c in product(permutations(range(n)), repeat=3):
            check(a, b, c, stats)
    for k in (3, 4, 5):
        example(k)
    print("Absolute return determinant counts", dict(stats))


if __name__ == "__main__":
    main()
