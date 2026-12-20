"""Verify the three banks and conjugator formula as cyclic free words."""

from random import Random

from verify_double_coset_paths import clock, count, cycles, inv, mul, orbits, perm, rank
from verify_one_walk_free_group import inverse
from verify_one_walk_free_group import mul as words
from verify_uniform_eight_cycle import transitive


def factors(s, rng):
    n = len(s)
    p = d = last = perm(n)
    for c in cycles(s):
        for j in c[1:]:
            t = perm(n, [c[0], j])
            slot = rng.randrange(3)
            if slot == 0:
                p = mul(t, p)
            elif slot == 1:
                d = mul(inv(p), t, p, d)
            else:
                last = mul(inv(d), inv(p), t, p, d, last)
    assert mul(p, d, last) == s
    assert count(p) + count(d) + count(last) == 2 * n + count(s)
    return p, d


def banks(p, d, lam, flip):
    n = len(p)
    I = range(n)
    y = [n + lam[i] + n * (lam[i] in flip) for i in I]
    z = [2 * n + lam[i] - n * (lam[i] in flip) for i in I]
    a = [0] * (3 * n)
    q = mul(inv(d), inv(p))
    for i in I:
        a[i] = y[i]
        a[y[i]] = z[p[i]]
        a[z[i]] = q[i]
    return tuple(a), q


def rows(p, labels):
    return [words(*(labels[i] for i in group)) for group in cycles(p)]


def cyclic(w):
    while w and w[0] == -w[-1]:
        w = w[1:-1]
    return min((w[i:] + w[:i] for i in range(len(w))), default=[])


def compare(a, b):
    assert sorted(map(cyclic, a)) == sorted(map(cyclic, b))


def index(p):
    names = [None] * len(p)
    for c in cycles(p):
        for i in c:
            names[i] = 1 + c[0]
    return names


def check(p, d, r, f, lam, flip):
    n = len(p)
    I = range(n)
    h = clock(n) + tuple(2 * n + i for i in I) + tuple(n + i for i in I)
    a, q = banks(p, d, perm(n), set())
    b, l = banks(r, f, lam, flip)
    for A in (a, b):
        assert transitive(A, h)
        assert count(A) + count(h) + count(mul(h, A)) == 3 * n + 2
    t = mul(inv(a), b)
    assert tuple(i % n for i in b[:n]) == lam
    assert {j % n for j in b[:n] if j >= 2 * n} == flip
    if flip:
        v = [0] * n + [int(i in flip) for i in I] * 2
        assert any(v) and all(v[i] == v[h[i]] for i in range(3 * n))
        for group in cycles(t):
            assert sum(v[a[i]] + v[i] for i in group) % 2 == 0
        return
    c = mul(lam, r, inv(lam))
    m = mul(inv(p), c)
    mu = mul(lam, inv(l), q)
    e = mul(f, inv(d))
    k = mul(m, lam, e)
    assert mul(inv(p), mu, p) == k
    assert t == lam + tuple(n + i for i in m) + tuple(2 * n + i for i in inv(mu))
    z = [[]] * n + [[1 + i] for i in I] * 2
    raw = rows(t, [words(z[a[i]], inverse(z[i])) for i in range(3 * n)])
    reduced = rows(lam, z[n:]) + rows(m, [[p[i] + 1, -1 - i] for i in I])
    reduced += [inverse(w) for w in rows(mu, z[n:])]
    compare(raw, reduced)
    a_rows = [[1 + i for i in group] for P in (b, mul(h, b), t) for group in cycles(P)]
    assert n - rank(raw) == 3 * n - rank(a_rows)

    components = list(orbits(p, c))
    u = index(p)
    v = [x + n for x in index(c)]
    w = [v[j] for j in lam]
    s = [[-v[i], u[i]] for i in I]
    assert not any(rows(m, [words(s[p[i]], inverse(s[i])) for i in I]))
    alt = rows(lam, [[u[i], -w[i]] for i in I]) + rows(k, [[u[i], -w[e[i]]] for i in I])
    compare(rows(lam, s) + rows(mu, s), alt)
    defect = n + 2 * len(components) - count(p) - count(c) - count(m)
    assert defect >= 0
    if defect:
        assert rank(raw) < n
    else:
        assert n - rank(raw) == count(p) + count(c) - len(components) - rank(alt)
    if c == p:
        letters = [[x] for x in u]
        compare(rows(mu, letters), rows(mul(lam, e), letters))


def main():
    rng = Random(603215)
    for n in range(1, 26):
        s = clock(n)
        for _ in range(12):
            p, d = factors(s, rng)
            r, f = factors(s, rng)
            lam = tuple(rng.sample(range(n), n))
            check(p, d, r, f, lam, set())
            check(p, d, r, f, lam, set(rng.sample(range(n), rng.randint(1, n))))
            # Any rotation of p carries the prefix and its complement to another pair.
            shift = perm(n)
            for _ in range(rng.randrange(n)):
                shift = mul(shift, s)
            r = mul(inv(shift), p, shift)
            f = factors(mul(inv(r), s), rng)[0]
            check(p, d, r, f, shift, set())
    print("Verified block recovery, binary obstructions, ranks and cyclic free words.")


if __name__ == "__main__":
    main()
