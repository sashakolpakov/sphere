"""Check isolated-three-letter-words-in-the-permutation-test.md."""

from itertools import count
from random import Random

from verify_four_positions_per_site import (
    chart,
    inserted,
    inverse,
    metric,
    mul,
    variation,
)
from verify_one_cut_per_merge import front
from verify_permutation_crossing_coordinates import coordinates


def assert_basis(words):
    """Fold the word loops directly. An n-petal rose certifies generation."""
    edges = {}
    pending = []
    fresh = count(1)
    for word in words:
        v = 0
        for i, x in enumerate(word):
            t = next(fresh) if i + 1 < len(word) else 0
            pending.extend([(v, x, t), (t, -x, v)])
            v = t
    parent = list(range(next(fresh)))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    while pending:
        v, x, t = pending.pop()
        v, t = find(v), find(t)
        d = edges.setdefault(v, {})
        if x not in d:
            d[x] = t
            continue
        other = find(d[x])
        if other != t:
            keep, drop = sorted([other, t])
            parent[drop] = keep
            pending.extend((keep, y, u) for y, u in edges.pop(drop, {}).items())
    assert all(find(i) == 0 for i in range(len(parent)))
    assert set(edges[0]) == {
        sgn * i for sgn in (-1, 1) for i in range(1, len(words) + 1)
    }


def rank(xs):
    return [sorted(xs).index(x) for x in xs]


def split(order, words):
    stream = count(1 + len(words))
    keys, w, starts = [], [], []
    for j, word in zip(order, words, strict=True):
        s = len(word)
        f = [[]] + [[next(stream)] for _ in range(s - 1)] + [[]]
        starts.append(len(w))
        for i in reversed(range(s)):
            keys.append((j, i))
            w.append(mul(inverse(f[i]), [word[i]], f[i + 1]))
        assert mul(*reversed(w[starts[-1] :])) == word
    return rank(keys), w, starts


def exact(u, w, p, a, b):
    r = len(u)
    t, z = [], []
    for j in range(r):
        t.extend([r + j, u.index(j)])
        z.append(inverse(a[j]))
        if j + 1 < r:
            z.append(b[j])
    assert_basis(z)
    assert [mul(a[j], inverse(b[j])) for j in u] == w
    q = coordinates(t, z, iter([[]] * (2 * r - 1)))[0]
    assert q[r:] == b[:-1]
    for k, j in enumerate(u):
        rise = k + 1 < r and u[k + 1] > j
        assert (q[k] if rise else inverse(q[k])) == mul(inverse(p[k + 1]), p[k], a[j])
    assert metric(z + q) == sum(
        len(a[j]) + 2 * len(b[j]) + len(mul(inverse(p[k + 1]), p[k], a[j]))
        for k, j in enumerate(u)
    )
    return t, z, q


def check(u0, w0):
    n = len(u0)
    price = metric(w0) + variation(inserted(u0, w0)[0])
    order, words = front(u0, w0, [], True)
    # front() uses 2*n+i+1 for fresh letters. Close the gap in indices.
    words = [[x - (n if x > 0 else -n) if abs(x) > n else x for x in v] for v in words]
    assert_basis(words)
    u, w, starts = split(order, words)
    r = len(u)
    assert r == price + 2 * n - 1
    assert_basis(w)
    p = inserted(u, w)[0] + [[]]
    a, b = [None] * r, [None] * r
    for k, j in enumerate(u):
        assert len(p[k]) <= 1 and len(mul(inverse(p[k]), p[k + 1])) <= 1
        if j == r - 1:
            a[j] = w[k]
        else:
            a[j] = (w[k][:1] if len(w[k]) == 3 else []) + [r + j + 1]
        b[j] = mul(inverse(w[k]), a[j])
    t, z, q = exact(u, w, p, a, b)
    assert max(map(len, z[::2] + q[:r])) <= 2 and max(map(len, z[1::2])) <= 3
    assert metric(z + q) <= 10 * r - 6
    lo = t[1::2]
    assert rank([lo.index(k) for k in starts[1::2]]) == u0
    return sum(len(x) == 3 for x in z)


def main():
    rng = Random(496925)
    cases = long = 0
    for n in [1, 2, 3, 5, 8, 11]:
        for _ in range(8):
            u = rng.sample(range(n), n)
            w = chart(n, rng) if n > 1 else [[-1]]
            long += check(u, w)
            cases += 1
            ww = chart(2 * n - 1, rng) if n > 1 else [[1]]
            a = ww[:n]
            b = ww[n:] + [[]]
            v = [mul(a[j], inverse(b[j])) for j in u]
            exact(u, v, inserted(u, v)[0] + [[]], a, b)
    assert long
    print(
        cases,
        "order recoveries and",
        2 * cases,
        "crossing identities with basis folds passed,",
        long,
        "isolated triples.",
    )


if __name__ == "__main__":
    main()
