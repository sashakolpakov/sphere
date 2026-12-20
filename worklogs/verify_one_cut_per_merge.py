"""Read a one-cut tree backwards, including the individual free words."""

from itertools import pairwise
from random import Random

from verify_four_positions_per_site import (
    chart,
    coordinates,
    inserted,
    inverse,
    metric,
    mul,
    variation,
)


def front(u, w, ys, forward):
    n = len(u)
    p, _ = inserted(u, w)
    a = []
    b = []
    q = []
    y = []
    for i in range(n):
        if forward:
            f = [2 * n + i + 1]
            z = mul(
                f, inverse(p[i]), p[i - 1] if i else [], inverse(q[-1]) if i else []
            )
        else:
            z = ys[i]
        y.append(z)
        a.extend((n - 1 - i, n + u[i]))
        b.extend((z, w[i]))
        q.append(mul(*reversed(y), p[i]))
        if forward:
            assert q[-1] == f
    pp, _ = inserted(a, b)
    assert pp[1::2] == q and not any(pp[::2])
    for i in range(n - 1):
        assert mul(inverse(q[i]), inverse(y[i + 1]), q[i + 1]) == mul(
            inverse(p[i]), p[i + 1]
        )
    price = metric(w) + variation(p)
    absprice = metric(b + pp)
    assert price <= 2 * absprice
    if forward:
        assert absprice <= price + 3 * n
    return a, b


def check(a, w):
    n = len(a)
    p, _ = inserted(a, w)
    t = list(range(2 * n))
    x = {(j, j + 1): [6 * n + j] for j in range(1, 2 * n - 1, 2)}
    y = {j: x[j, j + 1] for j in range(1, 2 * n - 1, 2)}
    b = n - 1
    for i in reversed(range(n)):
        g = inverse(w[i])
        c = inverse(p[i])
        lo = 2 * (n - 1 - a[i])
        hi = 2 * (2 * n - 1 - i)
        h = [6 * n + hi]
        u = [6 * n + hi + 1]
        j = t.index(lo)
        assert t[j + 1] == lo + 1 and t[-1] == hi - 1
        x[lo, hi] = u
        x[lo + 1, hi] = mul(u, g)
        x[hi - 1, hi + 1] = mul(inverse(h), u, g, c)
        y[lo] = u
        y[hi] = mul(inverse(h), u, g)
        y[hi - 1] = mul(u, g, c)
        b += metric([c, g, h, u, x[hi - 1, hi + 1]])
        t = t[: j + 1] + [hi] + t[j + 1 :] + [hi + 1]
    assert len(x) == len(y) == 4 * n - 1
    z = [x[l, r] if l < r else inverse(x[r, l]) for l, r in pairwise(t)]
    q = coordinates(t, z, iter([[]] * (4 * n - 1)))[0]
    for j, value in y.items():
        assert value == (q[j] if t.index(j) < t.index(j + 1) else inverse(q[j]))
    assert metric(w + p) <= b <= 2 * metric(w + p) + 5 * n
    assert metric(z + q) <= 8 * b and b <= 8 * metric(z + q)
    return [n - 1 - t[t.index(2 * (2 * n - 1 - i)) - 1] // 2 for i in range(n)]


def main():
    rng = Random(72)
    count = 0
    for m in [2, 3, 6, 11, 17]:
        for _ in range(5):
            t = rng.sample(range(m), m)
            u = list(range(1, 2 * m, 2)) + [2 * j for j in t]
            for forward in [True, False]:
                w = chart(len(u) * 2, rng)
                a, b = front(u, w[: 2 * m], w[2 * m :], forward)
                recovered = check(a, b)
                assert (
                    a == recovered
                    and [(j - 2 * m) // 2 for j in recovered[1::2][m:]] == t
                )
                count += 1
    print(count, "prefix identities, tree recoveries and all final words passed.")


if __name__ == "__main__":
    main()
