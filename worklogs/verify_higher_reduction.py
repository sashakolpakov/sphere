"""Test higher-root suppression by counting actual S3-valued lifts."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_higher_roots import orbits, size
from verify_ternary_cubic import cycles, inv, mul, perm

G = tuple(permutations(range(3)))
ONE = G[0]


def power(x, t):
    if t < 0:
        return power(inv(x), -t)
    return mul(*([x] * t + [tuple(range(len(x)))]))


def numerical(x, q, d):
    w = tuple(power(x, k)[i] for i, k in enumerate(d))
    y = mul(q, inv(x))
    p = mul(w, inv(q))
    return w, p, y


def first(g, keep):
    res = []
    for start in keep:
        j = g[start]
        while j not in keep:
            j = g[j]
        res.append(keep.index(j))
    return tuple(res)


def labels(x, q, d, t):
    y = mul(q, inv(x))
    z = inv(x)
    windows = []
    for i in range(len(x)):
        row = []
        for _ in range(d[i]):
            row.append(i)
            i = z[i]
        windows.append(row)
    rows = list(cycles(y))
    for h in product(G, repeat=len(x)):
        r = [mul(*(h[i] for i in row)) for row in windows]
        if any(mul(h[i], r[y[i]]) != mul(r[i], h[i]) for i in range(len(x))):
            continue
        if all(
            (
                r[c[0]] == ONE
                if t[c[0]] is None
                else mul(*(h[i] for i in c)) == power(r[c[0]], t[c[0]])
            )
            for c in rows
        ):
            yield h


def projected(x, q, d, t, e):
    return Counter(tuple(h[i] for i in e) for h in labels(x, q, d, t))


def check_fixed(x, q, d, t):
    n = len(x)
    w, _, y = numerical(x, q, d)
    e = [i for i in range(n) if w[i] != i]
    c = [i for i in range(n) if w[i] == i]
    if not c or not e:
        return False
    k = first(x, c)
    j = first(y, c)
    h = mul(y, perm(n, *[v for v in cycles(x) if v[0] in c]))
    hc = first(h, c)
    assert hc == mul(j, k)
    assert all(set(row) & set(e) for row in cycles(h))
    if size(j) + size(k) != len(c) + len(orbits(j, k)):
        return False
    xn = first(x, e)
    qn = first(q, e)
    dn = [d[i] for i in e]
    wn, pn, yn = numerical(xn, qn, dn)
    assert wn == first(w, e) and yn == first(h, e)
    assert size(pn) + size(qn) + size(wn) == len(e) + 2
    cost = {}
    for row in cycles(h):
        ks = [v for v in cycles(x) if v[0] in c and v[0] in row]
        ts = [t[v[0]] for v in cycles(y) if v[0] in row]
        if ts.count(None) > 1:
            return False
        u = None if None in ts else sum(ts) - len(ks)
        for i in row:
            cost[i] = u
    assert projected(x, q, d, t, e) == Counter(labels(xn, qn, dn, [cost[i] for i in e]))
    return True


def check_unit(x, q, d, t):
    n = len(x)
    w, p, y = numerical(x, q, d)
    e = [i for i in range(n) if d[i] != 1]
    if not e or len(e) == n:
        return False
    xn = first(x, e)
    dn = [d[i] for i in e]
    wn, pn, yn = numerical(xn, mul(first(y, e), xn), dn)
    qn = mul(yn, xn)
    assert wn == first(w, e) and pn == first(p, e)
    assert size(pn) + size(qn) + size(wn) == len(e) + 2 * len(orbits(pn, qn))
    cost = {}
    factor = 1
    for row in cycles(y):
        u = t[row[0]]
        if set(row).isdisjoint(e):
            if u is not None:
                factor *= sum(power(h, len(row) - u) == ONE for h in G)
            continue
        for i in row:
            cost[i] = None if u is None else u - len(set(row) - set(e))
    assert projected(x, q, d, t, e) == Counter(
        {h: factor for h in labels(xn, qn, dn, [cost[i] for i in e])}
    )
    return True


def main():
    rng = Random(359992)
    ok = [0, 0]
    for n in (3, 4, 5):
        for _ in range(60):
            x = tuple(rng.sample(range(n), n))
            d = [0] * n
            for row in cycles(x):
                m = rng.choice([v for v in range(1, len(row) + 1) if len(row) % v == 0])
                for i in row:
                    d[i] = m
            q = tuple(rng.sample(range(n), n))
            w, p, y = numerical(x, q, d)
            if size(p) + size(q) + size(w) != n + 2 or len(orbits(p, q)) > 1:
                continue
            t = {}
            for row in cycles(y):
                power_j = rng.choice((None, -1, 0, 1, 2))
                for i in row:
                    t[i] = power_j
            ok[0] += check_fixed(x, q, d, t)
            ok[1] += check_unit(x, q, d, t)
    # One noncommutative example with three tree edges and nonidentity K.
    x = perm(5, (0, 1), (2, 3, 4))
    q = perm(5, (0, 2, 3, 4))
    d = [1, 1, 3, 3, 3]
    w, p, y = numerical(x, q, d)
    assert size(p) + size(q) + size(w) == 7
    for i in [-1, None, 2]:
        t = [1] * 5
        for row in cycles(y):
            if 3 in row:
                for j in row:
                    t[j] = i
        assert check_fixed(x, q, d, t)
    assert min(ok) > 0
    print("Both reductions preserve S3-valued lifts with the predicted multiplicities.")


if __name__ == "__main__":
    main()
