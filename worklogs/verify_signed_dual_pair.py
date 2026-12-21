"""Checks for the order-two signed pairing and the one-join transfer."""

from itertools import permutations
from random import Random


def inv(a):
    r = list(a)
    for i, j in enumerate(a):
        r[j] = i
    return tuple(r)


def mul(*args):
    r = args[-1]
    for p in reversed(args[:-1]):
        r = tuple(p[i] for i in r)
    return r


def cycle_names(p):
    names = {}
    for i in range(len(p)):
        j = i
        while j not in names:
            names[j] = i
            j = p[j]
    return tuple(names[i] for i in range(len(p)))


def count(p):
    return len(set(cycle_names(p)))


def connected(p, q):
    seen = set()
    todo = [0]
    while todo:
        i = todo.pop()
        if i not in seen:
            seen.add(i)
            todo.extend([p[i], q[i]])
    return len(seen) == len(p)


def plane(p, q):
    return connected(p, q) and count(p) + count(q) + count(mul(p, inv(q))) == len(p) + 2


def disjoint(a, b):
    return a + tuple(len(a) + i for i in b)


def verify(f, d, n, j):
    m = len(n)
    assert mul(n, n) == tuple(range(m)) and all(i != u for i, u in enumerate(n))
    assert plane(f, d) and plane(f, mul(n, d, n))
    a = disjoint(f, mul(n, inv(d), n))
    b = disjoint(d, mul(n, inv(f), n))
    c = tuple((i + m) % (2 * m) for i in range(2 * m))
    assert plane(a, c) and plane(b, c)
    assert not connected(a, b)
    h = list(range(2 * m))
    h[a[j]], h[c[j]] = c[j], a[j]
    h = tuple(h)
    aa = mul(h, a)
    assert plane(aa, b) and plane(aa, c)
    assert mul(h, aa) == a
    assert mul(n, f, n) == inv(tuple(i - m for i in b[m:]))
    assert mul(n, d, n) == inv(tuple(i - m for i in a[m:]))
    assert cycle_names(aa)[j] == cycle_names(aa)[j + m]
    # Compare symbolic tree-pinned relators with the signed lifts. Use
    # different indices for each oriented lifted letter, retaining signs.
    y = cycle_names(f)
    x = cycle_names(d)
    yy = lambda i: 0 if y[i] == y[j] else 1 + y[i]
    xx = lambda i: 0 if x[i] == x[n[j]] else 1 + x[i] + m
    xx1 = lambda i: 0 if x[i] == x[n[j]] else 1 + x[i] + 2 * m
    yy1 = lambda i: 1 + y[i] + 3 * m
    A = [yy(i) for i in range(m)] + [-xx1(n[i]) for i in range(m)]
    B = [xx(i) for i in range(m)] + [-yy1(n[i]) for i in range(m)]
    for p, t in [(aa, A), (b, B)]:
        assert all(t[i] == t[p[i]] for i in range(2 * m))
    assert len(set(A)) == count(aa) and len(set(B)) == count(b)
    assert A[j] == B[n[j]] == 0
    for i in range(m):
        lift = (yy(i), xx(i), yy1(n[i]), xx1(n[i]))
        assert lift == (A[i], B[i], -B[c[i]], -A[c[i]])
        opposite = (yy1(i), xx1(i), yy(n[i]), xx(n[i]))
        assert opposite == (-B[c[n[i]]], -A[c[n[i]]], A[n[i]], B[n[i]])


def pairing_family(r):
    # F full. D one big block and r-1 leaves. The matching joins
    # all leaves to the big block and has one internal pair there.
    m = 2 * r
    f = tuple((i + 1) % m for i in range(m))
    d = tuple(r if i == 0 else i if i < r else f[i] for i in range(m))
    n = tuple((i + r) % m for i in range(m))
    z = cycle_names(d)
    assert count(d) == r
    assert z[n[0]] == z[0]
    assert all(z[n[i]] == z[0] and z[i] != z[0] for i in range(1, r))
    return f, d, n


if __name__ == "__main__":
    rng = Random(713)
    for r in range(1, 31):
        f, d, n = pairing_family(r)
        for j in {0, r, 2 * r - 1, rng.randrange(2 * r)}:
            verify(f, d, n, j)
    extra = 0
    for m in (2, 4):
        n = tuple(i ^ 1 for i in range(m))
        for f in permutations(range(m)):
            for d in permutations(range(m)):
                if plane(f, d) and plane(f, mul(n, d, n)):
                    for j in range(m):
                        verify(f, d, n, j)
                    extra += 1
    print("Verified 30 order-two examples and", extra, "small signed pairings.")
