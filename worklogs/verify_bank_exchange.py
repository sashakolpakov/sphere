"""Check the bank-exchange rank inequalities, eliminations and vertex potentials."""

import itertools as it
from collections import Counter
from math import gcd
from random import Random

S3 = tuple(it.permutations(range(3)))


def mul(*ps):
    y = ps[-1]
    for p in ps[-2::-1]:
        y = tuple(p[i] for i in y)
    return y


def inv(p):
    a = [0] * len(p)
    for i, j in enumerate(p):
        a[j] = i
    return tuple(a)


def cycles(p):
    seen = set()
    out = []
    for i in range(len(p)):
        if i not in seen:
            row = []
            while i not in seen:
                row.append(i)
                seen.add(i)
                i = p[i]
            out.append(tuple(row))
    return tuple(out)


def c(p):
    return len(cycles(p))


def labels(*ps):
    a = list(range(len(ps[0])))
    for p in ps:
        for i, j in enumerate(p):
            x, y = a[i], a[j]
            if x != y:
                a = [x if h == y else h for h in a]
    return tuple(a)


def rank(rows, prime=None):
    pivots = {}
    for row in rows:
        r = [a % prime for a in row] if prime else list(row)
        for i, x in enumerate(r):
            if not x:
                continue
            if i not in pivots:
                pivots[i] = r
                break
            v = pivots[i]
            r[:] = [a * v[i] - x * b for a, b in zip(r, v)]
            if prime:
                r[:] = [a % prime for a in r]
            else:
                d = gcd(*r)
                if d:
                    r[:] = [a // d for a in r]
    return len(pivots)


def matchings(n):
    def pairs(s):
        if not s:
            yield ()
        else:
            for j in s[1:]:
                for p in pairs(tuple(x for x in s[1:] if x != j)):
                    yield ((s[0], j), *p)

    for pairs0 in pairs(tuple(range(n))):
        e = [0] * n
        for i, j in pairs0:
            e[i], e[j] = j, i
        yield tuple(e)


def pi_product(values):
    p = S3[0]
    for x in values:
        p = mul(p, x)
    return p


def words_hold(rows, x):
    return all(pi_product(x[i] for i in row) == S3[0] for row in rows)


def bank_rows(p, e, u, v):
    n = len(p)
    q = tuple(i + n for i in u) + v
    r = tuple(range(n, 2 * n)) + tuple(range(n))
    t = p + tuple(i + n for i in e)
    return q, mul(r, q), mul(t, q)


def check(p, e, u, stats, exact_words):
    n = len(p)
    m = n // 2
    v = mul(inv(p), inv(u), e)
    w = mul(v, u)
    b = mul(inv(w), u)
    f = mul(inv(u), e, u)
    assert mul(w, f) == inv(p)
    q, rq, tq = bank_rows(p, e, u, v)
    assert mul(tq, tq) == tuple(range(2 * n))
    assert c(tq) == n
    o = len(set(labels(u, v)))
    oo = len(set(labels(u, mul(e, v, e))))
    assert o == len(set(labels(q, rq)))
    assert oo == len(set(labels(rq, tq)))
    assert len(set(labels(q, tq))) == 1
    raw = cycles(q) + cycles(rq) + cycles(tq)
    indicators = [[int(i in row) for i in range(2 * n)] for row in raw]
    r = rank(indicators)
    assert r <= len(raw) - o - oo
    stats["choices"] += 1
    plane = c(u) + c(v) == m - 1 + 2 * o and o == oo
    if r == 2 * n:
        stats["rational"] += 1
        assert c(w) == m + 1 and plane
    if c(w) != m + 1:
        return
    stats["tree"] += 1
    rows = cycles(u) + cycles(b)
    pairs = [i for i in range(n) if i < f[i]]
    col = {j: k for k, i in enumerate(pairs) for j in (i, f[i])}
    reduced = [[sum(col[j] == k for j in row) for k in range(m)] for row in rows]
    assert m - rank(reduced) == 2 * n - r
    if not plane:
        return
    stats["plane"] += 1
    a = labels(w)
    comp = labels(u, w)
    pinned = {a[comp.index(j)] for j in set(comp)}
    free = sorted(set(a) - pinned)
    assert len(free) == m + 1 - o
    equations = [
        [
            int(a[f[i]] == t)
            - int(a[i] == t)
            - int(a[u[f[i]]] == t)
            + int(a[u[i]] == t)
            for t in free
        ]
        for i in pairs
    ]
    for prime in (None, 2, 3):
        assert len(free) - rank(equations, prime) == m - rank(reduced, prime)
    if o == 1:
        assert rank(equations, 2) < m
    if rank(equations, 2) == len(free):
        stats["binary"] += 1
    if not exact_words:
        return
    actual = set()
    for ans in it.product(S3, repeat=m):
        x = tuple(ans[col[i]] for i in range(n))
        y = tuple(inv(x[i]) for i in mul(inv(u), e))
        good = words_hold(rows, x)
        assert good == words_hold(raw, x + y)
        if good:
            actual.add(x)
    potential = set()
    for ans in it.product(S3, repeat=len(free)):
        z = dict.fromkeys(pinned, S3[0])
        z.update(zip(free, ans))
        if all(
            mul(z[a[f[i]]], inv(z[a[i]])) == mul(z[a[u[f[i]]]], inv(z[a[u[i]]]))
            for i in pairs
        ):
            x = tuple(mul(inv(z[a[i]]), z[a[u[i]]]) for i in range(n))
            assert x not in potential
            potential.add(x)
    assert potential == actual
    stats["nonabelian"] += 1


def main():
    rng = Random(173)
    for m in range(1, 5):
        n = 2 * m
        p = tuple(range(1, n)) + (0,)
        stats = Counter()
        for e in matchings(n):
            if c(mul(e, inv(p))) != m + 1:
                continue
            perms = (
                it.permutations(range(n))
                if m <= 3
                else (tuple(rng.sample(range(n), n)) for _ in range(100))
            )
            for u in perms:
                check(p, e, u, stats, m <= 3)
        print(m, dict(sorted(stats.items())))


if __name__ == "__main__":
    main()
