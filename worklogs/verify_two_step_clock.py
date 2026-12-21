"""Check the alternating square-cycle construction and specializations."""

from itertools import permutations
from random import Random

from verify_signed_dual_pair import connected, count, disjoint, inv, mul, plane


def test(s, a, c, h):
    k = mul(a, h, inv(a), inv(h))
    return h == mul(c, inv(s), k, inv(c), inv(k))


def alternating(h, k):
    n = len(h)
    return tuple(n + i for i in h) + tuple(k)


def sub(x, y):
    return mul(inv(x), y)


def verify(s, a, c, h, rng):
    n = len(s)
    k = mul(a, h, inv(a), inv(h))
    alpha = alternating(h, k)
    beta = inv(mul(alpha, alpha))
    assert count(alpha) == 1
    b = disjoint(a, c)
    ident = tuple(range(n))
    w = mul(alpha, inv(b), beta, b)
    assert w == alternating(ident, s)
    p = disjoint(alpha, beta)
    rows = list(range(4 * n))
    m = list(range(4 * n))
    q = list(range(4 * n))
    for i, l in enumerate(mul(inv(beta), b)):
        j = l + 2 * n
        rows[i], rows[j] = j, i
        switches = m if i < n else q
        switches[i], switches[i + 2 * n] = i + 2 * n, i
    r = tuple(rows)
    lrot = mul(p, r)
    x = mul(m, lrot)
    y = mul(q, lrot)
    assert count(r) == 2 * n and count(lrot) == 1
    assert count(x) == count(y) == n + 1
    assert count(mul(m, p)) == count(mul(q, p)) == n + 1
    assert plane(x, lrot) and plane(y, lrot)
    assert connected(m, q) == (n == 0)
    choices = list(permutations(range(4)))
    labels = [rng.choice(choices) for i in range(2 * n)]
    omitted = inv(a)[0]
    labels[omitted] = tuple(range(4))
    gradients = [sub(labels[i], labels[lrot[i] % (2 * n)]) for i in range(2 * n)]
    d = [mul(labels[alpha[i]], inv(labels[i])) for i in range(2 * n)]
    for i in range(2 * n):
        side = mul(gradients[i], sub(labels[r[i] % (2 * n)], labels[lrot[r[i]]]))
        other = mul(d[alpha[b[i]]], d[b[i]])
        assert (side == tuple(range(4))) == (other == d[i])
    if a == c == s:
        assert h == mul(k, inv(s), inv(k))
        assert mul(k, k) == mul(s, k, inv(s), inv(k), inv(s), k, s)
    if mul(a, a) == mul(c, c) == ident and mul(a, c) == inv(s):
        t = inv(s)
        z = mul(k, c, inv(k), a)
        assert mul(a, z, a) == inv(z)
        assert mul(z, t, t) == inv(h)
        assert z == mul(t, t, z, z, t, t, t, z, z, t, t)


def check():
    rng = Random(133)
    for n in range(1, 6):
        s = tuple((i + 1) % n for i in range(n))
        prefixes = [p for p in permutations(range(n)) if plane(s, p)]
        clocks = [p for p in permutations(range(n)) if count(p) == 1]
        for a in prefixes:
            for c in prefixes:
                for h in clocks:
                    if test(s, a, c, h):
                        verify(s, a, c, h, rng)
    for n in range(2, 51):
        s = tuple((i + 1) % n for i in range(n))
        a = c = tuple(range(n))
        h = inv(s)
        assert test(s, a, c, h)
        verify(s, a, c, h, rng)
    print("Verified alternating clocks, cycle counts, group and specializations.")


if __name__ == "__main__":
    check()
