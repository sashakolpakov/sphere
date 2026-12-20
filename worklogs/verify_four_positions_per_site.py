"""Check padding identities on actual free words in forward and reverse coordinates."""

from itertools import chain, pairwise
from random import Random

from verify_permutation_crossing_coordinates import (
    coordinates,
    inverse,
    metric,
    mul,
    read,
)
from verify_projected_gap_words import direct


def chart(n, rng):
    w = [[i + 1] for i in range(n)]
    for _ in range(n + 2):
        a, b = rng.sample(range(n), 2)
        w[a] = mul(w[a], inverse(w[b]))
    rng.shuffle(w)
    return w


def variation(p):
    return metric(mul(inverse(a), b) for a, b in pairwise(p))


def inserted(u, w):
    state = {}
    p = []
    j = []
    for i, a in enumerate(u):
        old = sorted(state)
        p.append(mul(*(state[s] for s in old if s < a)))
        if i + 1 < len(u):
            l, h = sorted((a, u[i + 1]))
            j.append(mul(*(state[s] for s in old if l < s < h)))
        state[a] = w[i]
    assert abs(variation(p) - metric(j)) <= metric(w)
    return p, j


def pad(u, x, forward):
    n = len(u)
    a = [u.index(i) for i in range(n)]
    t = list(chain.from_iterable((n + j, i) for j, i in enumerate(a)))
    w = [None] * n
    for j, i in enumerate(a):
        w[i] = mul(x[2 * j], inverse(x[2 * j + 1] if j + 1 < n else []))
    p, j = inserted(u, w)
    W, R = metric(w), variation(p)
    z = [q if l < r else inverse(q) for (l, r), q in zip(pairwise(t), x, strict=True)]
    y = coordinates(t, z, iter([[]] * (2 * n - 1)))[0]
    d = []
    for i in range(2 * n - 1):
        l, r = sorted((t.index(i), t.index(i + 1)))
        d.append(direct(t, x, l, r, i, i + 2)[0])
    assert d[: n - 1] == j and metric(d[n - 1 :]) <= 2 * W
    X, Y = metric(x), metric(y)
    assert W <= X and abs(metric(d) - Y) <= 2 * X
    assert W + R <= 4 * (X + Y)
    if forward:
        assert X + Y <= 12 * (W + R)
    return t, w


def doubled(t, w, forward):
    n = len(t)
    u = list(range(1, 2 * n, 2)) + [2 * j for j in t]
    e = w[:n]
    f = [None] * n
    for i, j in enumerate(t):
        f[j] = mul(w[n + i], e[j])
    u0 = [f[j] for j in t[:-1]]
    v0 = [e[j] for j in t[1:]]
    p, _ = inserted(u, w)
    a, _, tri, _ = read(t, u0, v0)
    assert len(a) == 2 * n
    assert [mul(inverse(y), x) for x, y in pairwise(p[n:])] == [q[0] for q in tri]
    W, R = metric(w), variation(p)
    U, V = metric(u0), metric(v0)
    T = sum(map(metric, tri))
    assert max(U, V) <= min(T, W)
    assert T <= 4 * (W + R)
    if forward:
        assert W + R <= 6 * T + 5
    return u


def main():
    rng = Random(941)
    count = 0
    for n in [2, 3, 4, 7, 12, 21]:
        for t in [list(range(n)), list(reversed(range(n)))] + [
            rng.sample(range(n), n) for _ in range(6)
        ]:
            e = chart(2 * n - 2, rng)
            e.insert(t[0], [2 * n - 1])
            e.insert(n + t[-1], [2 * n])
            w = e[:n] + [mul(e[n + j], inverse(e[j])) for j in t]
            u = doubled(t, w, True)
            assert doubled(t, chart(2 * n, rng), False) == u
            x = []
            for j in range(2 * n):
                y = [2 * n + 1 + j] if j + 1 < 2 * n else []
                x.append(mul(w[u.index(j)], y))
                if y:
                    x.append(y)
            b, again = pad(u, x, True)
            assert again == w
            assert pad(u, chart(4 * n - 1, rng), False)[0] == b
            assert b == list(
                chain.from_iterable(
                    (2 * n + 2 * j, n + t.index(j), 2 * n + 2 * j + 1, j)
                    for j in range(n)
                )
            )
            assert [b[1::4].index(n + i) for i in range(n)] == t
            count += 1
    print(
        count, "four-position orders, both inverses and both metric comparisons passed."
    )


if __name__ == "__main__":
    main()
