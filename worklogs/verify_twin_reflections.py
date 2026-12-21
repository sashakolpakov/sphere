"""Numerical and group checks for twin_reflections.md."""

from fractions import Fraction
from math import gcd
from random import Random


def inv(g):
    r = list(g)
    for i, j in enumerate(g):
        r[j] = i
    return tuple(r)


def mul(*args):
    r = args[-1]
    for a in reversed(args[:-1]):
        r = tuple(a[i] for i in r)
    return r


def C(k, a=1):
    return tuple((i + a) % k for i in range(k))


def nc(g):
    s = set(range(len(g)))
    t = 0
    while s:
        i = next(iter(s))
        t += 1
        while i in s:
            s.remove(i)
            i = g[i]
    return t


def plane(p, q):
    s = set()
    todo = [0]
    while todo:
        i = todo.pop()
        if i in s:
            continue
        s.add(i)
        todo.extend((p[i], q[i]))
    return len(s) == len(p) and nc(p) + nc(q) + nc(mul(inv(p), q)) == len(p) + 2


def rank(mat):
    piv = {}
    for row in mat:
        for j in range(len(row)):
            if not row[j]:
                continue
            if j not in piv:
                piv[j] = [Fraction(x, row[j]) for x in row]
                break
            row = [x - row[j] * y for x, y in zip(row, piv[j])]
    return len(piv)


def banks(p, q, exchange=True):
    k = len(p)
    return tuple([i + k * exchange for i in p] + [i + k * (not exchange) for i in q])


def table(tau, a, f):
    k = len(tau)
    e = C(k, 0)
    c = C(k)
    p = C(k, a)
    q = C(k, a + 1)
    return banks(inv(f), f), banks(c, e), banks(e, tau, False), banks(mul(q, tau), p)


def matrix(s, pi, X, Y):
    O = mul(s, X, inv(s))
    H = mul(inv(pi), Y, pi)
    g = inv(s)
    j = inv(O)
    mat = []
    for i in range(len(s)):
        l, m = g[X[i]], g[j[X[i]]]
        r = [0] * len(s)
        for z in (l, s[m], i, pi[H[i]]):
            r[z] += 1
        for z in (s[l], m, pi[i], H[i]):
            r[z] -= 1
        mat.append(r)
    return mat


def test(k, a, gamma, rng):
    d = gcd(k, 2 * a + 1)
    l = k // d
    t = [None] * d
    for i in range(d):
        if t[i] is None:
            t[i] = t[gamma[i]] = rng.randrange(l)
    tau = tuple(gamma[i % d] + d * ((t[i % d] - i // d) % l) for i in range(k))
    e = C(k, 0)
    p = C(k, a)
    q = C(k, a + 1)
    S = mul(p, q)
    assert mul(tau, tau) == e and mul(tau, S, tau) == inv(S)
    zeta = mul(q, tau, p)
    eta = mul(p, tau, q)
    s, pi, x, y = table(tau, a, e)
    o = mul(s, x, inv(s))
    v = mul(x, y)
    assert plane(s, pi)
    assert mul(inv(pi), y, pi) == mul(y, inv(o), x)
    ok = nc(mul(gamma, C(d, a), gamma, C(d, -a))) == 1
    assert (
        (nc(mul(tau, zeta)) == 1)
        == (nc(mul(tau, eta)) == 1)
        == plane(x, inv(y))
        == plane(o, v)
        == ok
    )
    if ok:
        assert rank(matrix(s, pi, x, y)) == 2 * k - 1 - (d - 1) // 2
    return ok


if __name__ == "__main__":
    rng = Random(432)
    for k, a in [(1, 0), (9, 1), (15, 2), (21, 3), (15, 7), (27, 4), (35, 2)]:
        d = gcd(k, 2 * a + 1)
        hits = 0
        for _ in range(10):
            r = list(range(d))
            rng.shuffle(r)
            g = list(range(d))
            for i, j in zip(r[1::2], r[2::2]):
                g[i] = j
                g[j] = i
            hits += test(k, a, tuple(g), rng)
        print(k, a, d, hits)


def binary_rank(a):
    piv = {}
    for r in a:
        x = sum((v % 2) << i for i, v in enumerate(r))
        while x:
            p = x.bit_length()
            if p not in piv:
                piv[p] = x
                break
            x ^= piv[p]
    return len(piv)


def components(*args):
    rest = set(range(len(args[0])))
    while rest:
        s = set()
        q = [min(rest)]
        while q:
            i = q.pop()
            if i in s:
                continue
            s.add(i)
            q.extend(g[i] for g in args)
        rest -= s
        yield s


if __name__ == "__main__":
    for k, a in [(9, 1), (15, 2), (21, 3), (15, 7), (27, 4), (35, 2)]:
        d = gcd(k, 2 * a + 1)
        S = C(k, 2 * a + 1)
        tau = tuple((-i) % k for i in range(k))
        for g in [(), (1,), tuple(range(1, k // 2, 2))]:
            f = list(range(k))
            for i in g:
                for t, j in [(i, i + 1), (tau[i], tau[i + 1])]:
                    f[t], f[j] = f[j], f[t]
            f = tuple(f)
            assert mul(f, tau) == mul(tau, f)
            b = sum(tau[min(r)] not in r for r in components(S, f)) // 2
            s, pi, x, y = table(tau, a, f)
            assert (
                plane(s, pi)
                and plane(x, inv(y))
                and plane(mul(s, x, inv(s)), mul(x, y))
            )
            assert 2 * k - 1 - binary_rank(matrix(s, pi, x, y)) >= b + 1


def splicing(d):
    from itertools import permutations
    from math import factorial

    g = tuple((-i) % d for i in range(d))
    identity = C(d, 0)
    hits = 0
    for u in permutations(identity):
        gp = mul(u, g, inv(u))
        if nc(mul(g, gp)) != 1:
            continue
        hits += 1
        orig, swaps = u, list(identity)
        while nc(u) > 1:
            a = next(components(u))
            i = next(i for i in a if g[i] not in a)
            j = g[i]
            assert swaps[i] == i and swaps[j] == j
            swaps[i], swaps[j] = j, i
            u = mul(orig, tuple(swaps))
            assert mul(u, g, inv(u)) == gp
        assert mul(u, tuple(swaps)) == orig
    m = d // 2
    assert hits == (2**m * factorial(m)) ** 2


def several_fixed(k, a):
    from itertools import permutations

    e = C(k, 0)
    S = C(k, 2 * a + 1)
    for g in permutations(e):
        if mul(g, g) != e:
            continue
        r = sum(i == j for i, j in enumerate(g))
        if r < 3:
            continue
        s, pi, x, y = table(g, a, e)
        o = mul(s, x, inv(s))
        v = mul(x, y)
        ok = 2 * nc(mul(g, S)) == k + 2 - r and nc(v) == 1
        assert ok == (nc(v) == 1 and plane(x, inv(y)) and plane(o, v))
        if ok:
            assert mul(inv(pi), y, pi) == mul(y, inv(o), x)
            assert (
                2 * k - 1 - rank(matrix(s, pi, x, y)) == len(list(components(g, S))) - 1
            )
            return True
    return False


if __name__ == "__main__":
    for d in (1, 3, 5, 7):
        splicing(d)
    assert several_fixed(5, 0)
    print("Verified splicing, block paths, and rational and binary ranks.")


def block_bounds(k, a, tau, f):
    d = gcd(k, 2 * a + 1)
    S = C(k, 2 * a + 1)
    o = len(list(components(S, tau)))
    two_g = 2 * o - d - 1
    assert two_g >= 0 and mul(f, tau) == mul(tau, f)
    s, pi, x, y = table(tau, a, f)
    assert plane(s, pi) and plane(x, inv(y)) and nc(mul(x, y)) == 1
    defect = 2 * k - 1 - binary_rank(matrix(s, pi, x, y))
    gradient = [
        [int(i % d == j) - int(tau[i] % d == j) for j in range(d)] for i in range(k)
    ]
    diff = [[gradient[i][j] - gradient[f[i]][j] for j in range(d)] for i in range(k)]
    R = d - o - binary_rank(diff)
    assert defect >= 1 + two_g + R
    assert R >= len(list(components(S, f))) - len(list(components(S, f, tau)))
    edges = {i: tuple(sorted((i % d, tau[i] % d))) for i in range(k) if i != tau[i]}
    distinct = {z for z in edges.values() if z[0] != z[1]}
    b = len(distinct) - d + o
    r = sum(i == j for i, j in enumerate(tau))
    assert 0 <= b <= 3 * (r - 1)
    unseen = set(edges)
    U = 0
    while unseen:
        queue = [min(unseen)]
        loop = False
        for i in queue:
            if i not in unseen:
                continue
            unseen.remove(i)
            queue.extend([tau[i], f[i]])
            if edges[i][0] == edges[i][1]:
                loop = True
            else:
                queue.extend(j for j in unseen if edges[j] == edges[i])
        U += not loop
    assert U <= R + b
    return defect, R, b, U


if __name__ == "__main__":
    tau = (0, 5, 10, 3, 4, 1, 6, 11, 8, 9, 2, 7, 12, 13, 14)
    f = (0, 2, 1, 3, 4, 10, 6, 7, 8, 9, 5, 11, 12, 13, 14)
    assert block_bounds(15, 2, tau, f) == (2, 1, 1, 2)
    for k, a in [(9, 1), (15, 2), (21, 3), (15, 7), (27, 4), (35, 2)]:
        tau = tuple((-i) % k for i in range(k))
        f = list(range(k))
        for i in range(1, k // 2, 2):
            for h, j in [(i, i + 1), (tau[i], tau[i + 1])]:
                f[h], f[j] = f[j], f[h]
        block_bounds(k, a, tau, tuple(f))
    print(
        "Verified gradient and simple graph bounds, including a triangle with equality."
    )
