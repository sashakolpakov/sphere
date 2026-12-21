"""Direct checks of shifted interval phase reduction, including width one."""

from collections import Counter
from random import Random


def cycles(p):
    done = set()
    for x in p:
        if x in done:
            continue
        c = []
        while x not in done:
            c.append(x)
            done.add(x)
            x = p[x]
        yield c


def count(p):
    return sum(1 for _ in cycles(p))


def inverse(p):
    a = {v: k for k, v in p.items()}
    assert a.keys() == p.keys()
    return a


def first(p, keep):
    out = {}
    for c in cycles(p):
        a = [i for i in c if i in keep]
        for u, v in zip(a, a[1:] + a[:1]):
            out[u] = v
    return out


def dim(rows, n):
    basis = {}
    for x in rows:
        while x:
            h = x.bit_length()
            if h not in basis:
                basis[h] = x
                break
            x ^= basis[h]
    return n - len(basis)


def times(x, y):
    return {k: x[v] for k, v in y.items()}


def prod(p, q):
    return {(s, i): (s, (p if s == 0 else q)[i]) for s in (0, 1) for i in p}


def orbit(p, q):
    a = {i: i for i in p}
    for u in [p, q]:
        for x, y in u.items():
            b, c = a[x], a[y]
            if b != c:
                a = {i: b if a[i] == c else a[i] for i in p}
    return len(set(a.values()))


def check(p, g, k, h, st):
    n = len(p)
    ig = inverse(g)
    alpha0 = {}
    raw = {}
    for i in p:
        for j in range(k[i]):
            m = p[i]
            a = (j + h[i]) % k[i]
            raw[i, j] = (m if a else ig[m], a)
            alpha0[i, j] = (m, a if k[m] > 1 else -1)
        if k[i] == 1:
            alpha0[i, -1] = i, 0
    inverse(alpha0)
    inverse(raw)
    ends = {(i, k[i] - 1): (0, i) for i in p}
    starts = {(i, 0 if k[i] > 1 else -1): (1, i) for i in p}
    markers = ends | starts
    if any(not set(ends).intersection(c) for c in cycles(raw)):
        return
    et = {x: v[0] for (x, _), v in first(raw, ends).items()}
    if count(et) + count(times(ig, et)) != n + 1:
        return
    st["valid"] += 1
    st["eta_full"] += count(et) == 1
    st["eta_identity"] += count(et) == n
    st["singleton"] += min(k.values()) == 1
    r = count(et) - 1
    alpha = {markers[x]: markers[y] for x, y in first(alpha0, markers).items()}
    m = times(prod({i: i for i in p}, ig), alpha)
    assert count(m) == count(et)
    mat = []
    test = []
    modified = []
    om = {i: (1 << i) ^ (1 << g[i]) for i in g}
    for i in p:
        row = 0
        x = i, k[i] - 1
        while True:
            row ^= 1 << x[0]
            x = raw[x]
            if x in ends:
                break
        mat.append(row)
        tt = 0
        for j in p:
            if row >> j & 1:
                tt ^= (1 << j) ^ (1 << p[j])
        x = m[0, i]
        y = 0
        while x[0]:
            y ^= om[x[1]]
            x = m[x]
        assert x == (0, et[i])
        assert tt == y ^ (1 << i) ^ (1 << et[i])
        test.append(tt)
        modified.append(om[i] ^ y)
    b = dim(mat, n)
    assert dim(test, n) <= b + count(p)
    assert dim(modified, n) <= b + count(p) + r
    l = first(alpha, {(1, i) for i in p})
    lm = first(m, set(l))
    assert count(l) >= count(p)
    assert n + 1 - count(l) - count(lm) <= 1 + n - count(et) + b
    assert count(l) - count(p) <= 1 + n - count(et) + b
    if all(alpha[0, i][0] == 1 for i in p):
        st["alternating"] += 1
        x = {i: alpha[0, i][1] for i in p}
        y = {i: alpha[1, i][1] for i in p}
        R = times(ig, x)
        J = times(inverse(x), y)
        w = orbit(y, R)
        square = times(R, R)
        loss = n - count(J) - count(square) + count(times(J, square))
        h = n + 2 * w - count(y) - count(R) - count(et)
        s = count(y) - count(p) - w + 1
        assert et == times(y, R)
        assert count(J) - n + w + count(square) - count(R) <= count(p) + b
        assert min(h, s) >= 0 and h + s <= loss + b
    lam = times(g, inverse(et))
    a = times(prod(lam, {i: i for i in p}), alpha)
    D = times(prod(ig, ig), a)
    assert all(sum(t == 0 for t, i in c) == 1 for c in cycles(D))
    packet_count = orbit(p, lam)
    oldg = g
    cuts = []
    while len(g) > 1:
        i = next((i for i in g if a[0, i][0] == 0), None)
        if i is None:
            break
        j = a[0, i][1]
        assert j == g[i]
        cuts.append((i, j))
        t = {q: q for q in g}
        t[i], t[j] = j, i
        keep = {x for x in D if x[1] != i}
        D = first(D, keep)
        a = first(times(prod(t, t), a), keep)
        g = first(g, set(g) - {i})
        assert a == times(prod(g, g), D)
    st["deletions"] += len(cuts)
    if len(g) > 1:
        x = {i: a[0, i][1] for i in g}
        y = {i: a[1, i][1] for i in g}
        R = times(inverse(g), x)
        assert inverse(R) == times(inverse(g), y)
        assert times(R, R) == times(inverse(y), x)
        assert count(R) <= count(p) + b + r
        assert count(R) - packet_count + 1 <= b + 2 * r + 1
        g = times(x, inverse(R))
        st["nonempty_root"] += 1
    for i, j in reversed(cuts):
        a = inverse(g)[j]
        g = {**g, a: i, i: j}
    assert g == oldg


def main():
    rng = Random(2029)
    st = Counter()
    for n in range(1, 18):
        g = {i: (i + 1) % n for i in range(n)}
        for _ in range(2000):
            a = list(g)
            rng.shuffle(a)
            p = dict(enumerate(a))
            k = {}
            for c in cycles(p):
                d = rng.randrange(1, 7)
                k.update(dict.fromkeys(c, d))
            h = {i: rng.randrange(k[i]) for i in p}
            check(p, g, k, h, st)
        for _ in range(100):
            a = list(g)
            rng.shuffle(a)
            pi = dict(zip(a, a))
            for i in range(1, n, 2):
                u, v = a[i - 1], a[i]
                pi[u], pi[v] = v, u
            p = times(g, pi)
            k = {i: len(c) + 2 for c in cycles(p) for i in c}
            h = {i: 1 for i in p}
            check(p, g, k, h, st)
    print(st)


if __name__ == "__main__":
    main()
