def mul(*ps):
    r = ps[-1]
    for p in ps[-2::-1]:
        r = tuple(p[i] for i in r)
    return r


def inv(p):
    q = [0] * len(p)
    for i, a in enumerate(p):
        q[a] = i
    return tuple(q)


def cyc(p):
    q = set(range(len(p)))
    while q:
        i = q.pop()
        a = [i]
        j = p[i]
        while j != i:
            q.remove(j)
            a.append(j)
            j = p[j]
        yield tuple(a)


def ell(p):
    return len(p) - sum(1 for a in cyc(p))


def match(d, M):
    q = list(range(d))
    for a in M:
        for i, j in zip(a, a[1:] + a[:1]):
            q[i] = j
    return tuple(q)


def comps(*ps):
    q = set(range(len(ps[0])))
    while q:
        i = q.pop()
        a = [i]
        for j in a:
            for p in ps:
                k = p[j]
                if k in q:
                    a.append(k)
                    q.remove(k)
        yield a


def reduce(w):
    a = []
    for i in w:
        if i:
            if a and a[-1] == -i:
                a.pop()
            else:
                a.append(i)
    while a and a[0] == -a[-1]:
        a = a[1:-1]
    return tuple(a)


def neg(w):
    return tuple(-x for x in w[::-1])


def tg(R):
    R = [r for r in (reduce(w) for w in R) if r]
    while R:
        w = min(R, key=len)
        k = next(
            (i for i, t in enumerate(w) if sum(x == t or x == -t for x in w) == 1), None
        )
        if k == None:
            return R
        t = w[k]
        b = w[k + 1 :] + w[:k]
        a = neg(b)
        R.remove(w)
        R = [
            q
            for q in (
                reduce(
                    y for t1 in s for y in (a if t1 == t else b if t1 == -t else (t1,))
                )
                for s in R
            )
            if q
        ]
    return []


def brank(R):
    m = {}
    for row in R:
        z = 0
        for i in row:
            if i:
                z ^= 1 << abs(i)
        while z:
            a = z.bit_length()
            if a not in m:
                m[a] = z
                break
            z ^= m[a]
    return len(m)


def words(R):
    n = len(R[0][0])
    x = list(range(n))
    y = n - 1
    W = []
    for p, h, a, w in R:
        z = x.copy()
        for j in range(n):
            if p[j] == j:
                continue
            y += 1
            W.append((y, -x[p[j]], x[a[j]], -x[h[j]]))
            z[j] = y
        x = z
    W += [(j, -x[j]) for j in range(n)]
    return W


R71 = [
    (
        (1, 0, 3, 2, 4, 5, 6),
        (2, 3, 0, 1, 4, 5, 6),
        (3, 2, 1, 0, 4, 5, 6),
        (1, -2, -3, 4),
    ),
    (
        (0, 3, 2, 1, 6, 5, 4),
        (0, 4, 2, 6, 1, 5, 3),
        (0, 6, 2, 4, 3, 5, 1),
        (2, -4, -5, 7),
    ),
    (
        (0, 1, 3, 2, 6, 5, 4),
        (0, 1, 4, 6, 2, 5, 3),
        (0, 1, 6, 4, 3, 5, 2),
        (3, -4, -5, 7),
    ),
    (
        (0, 4, 2, 5, 1, 3, 6),
        (0, 5, 2, 4, 3, 1, 6),
        (0, 3, 2, 1, 5, 4, 6),
        (2, 4, -5, -6),
    ),
    (
        (0, 2, 1, 5, 4, 3, 6),
        (0, 5, 3, 2, 4, 1, 6),
        (0, 3, 5, 1, 4, 2, 6),
        (2, -3, 4, -6),
    ),
    (
        (1, 0, 4, 3, 2, 5, 6),
        (2, 4, 0, 3, 1, 5, 6),
        (4, 2, 1, 3, 0, 5, 6),
        (1, -2, -3, 5),
    ),
]


def check(R):
    n = len(R) + 1
    p, h, a, w = zip(*R)
    id = tuple(range(n))
    for x, y, z, v in R:
        t = {abs(k) - 1 for k in v}
        assert len(t) == 4
        assert all({i for i in range(n) if f[i] != i} == t for f in (x, y, z))
        assert all(mul(f, f) == id for f in (x, y, z)) and mul(x, y) == z
        assert all((i + 1 in v) == (z[i] + 1 in v) for i in t)
        assert sum(k > 0 for k in v) == 2
    assert mul(*p) == mul(*h) == id
    assert ell(mul(*a[::-1])) == n - 1
    W = words(R)
    assert brank(W) == 5 * (n - 1)
    assert tg(W) == []
    assert brank(w) == n - 1
    for i in range(n - 1):
        P = p[i:] + p[:i]
        H = h[i:] + h[:i]
        for j in range(1, n - 1):
            count = lambda *g: sum(1 for _ in comps(*g))
            c0 = count(*P[:j], *H[:j])
            c1 = count(*P[j:], *H[j:])
            t = count(mul(*P[:j]), mul(*H[:j]))
            assert c0 + c1 == t + 1
    print("All cuts and both groups pass.")


if __name__ == "__main__":
    check(R71)
