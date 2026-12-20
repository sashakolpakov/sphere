"""Read the vacancy process in both directions, also when crossing rows coincide."""

from itertools import pairwise
from random import Random

from verify_live_factor_mother import build
from verify_one_walk_free_group import inverse, mul


def metric(items):
    return sum(map(len, items))


def path(a, b):
    return range(min(a, b), max(a, b))


def coordinates(t, z, extra):
    m = len(t)
    x = {(0, r): [] for r in (False, True)}
    fresh = {}
    s = [t.index(k) for k in range(m)]

    def take(k):
        x[k] = next(extra)
        fresh[k] = x[k]

    q = []
    for k, (a, b) in enumerate(pairwise(s)):
        w = mul(*(z[i] for i in reversed(path(a, b)) if k in path(t[i], t[i + 1])))
        q.append(w)
        diff = w if a < b else inverse(w)
        if (a, True) in x:
            x[b, False] = mul(x[a, True], inverse(diff))
        else:
            if (b, False) not in x:
                take((b, False))
            x[a, True] = mul(x[b, False], diff)
    for k in ((s[0], False), (s[-1], True)):
        if k not in x:
            take(k)
    assert len(fresh) == m - 1 and len(x) == 2 * m
    triples = []
    for i, (a, b) in enumerate(pairwise(t)):
        triples.append(
            (
                mul(x[i + 1, False], inverse(x[i, False])),
                mul(x[i + 1, b < a], z[i], inverse(x[i, a < b])),
                mul(x[i + 1, True], inverse(x[i, True])),
            )
        )
    return q, x, fresh, triples


def row(t, triples):
    u, v = [], []
    for (x, y), (a, c, b) in zip(pairwise(t), triples, strict=True):
        if x < y:
            u.append(mul(inverse(a), c))
            v.append(mul(c, inverse(b)))
        else:
            u.append(mul(inverse(c), b))
            v.append(mul(a, inverse(c)))
    return u, v


def read(t, u, v):
    m = len(t)
    entries = dict(zip(t[1:], v, strict=True))
    traces = []
    gaps = []
    for i, x in enumerate(t):
        assert x not in entries
        letters = [entries.get(k, []) for k in range(m)]
        p = [
            inverse(mul(*letters[k:x])) if k <= x else mul(*letters[x:k])
            for k in range(m + 1)
        ]
        traces.append(p)
        if i + 1 < m:
            y = t[i + 1]
            gaps.append(mul(*letters[min(x, y) + 1 : max(x, y)]))
            entries[x] = u[i]
            del entries[y]
    x = {(0, r): [] for r in (False, True)}
    triples = []
    z = []
    for i, (a, b) in enumerate(pairwise(t)):
        delta = [
            mul(y, inverse(w)) for w, y in zip(traces[i], traces[i + 1], strict=True)
        ]
        l, c, r = delta[0], delta[min(a, b) + 1], delta[-1]
        assert delta == [l] * (min(a, b) + 1) + [c] * abs(a - b) + [r] * (m - max(a, b))
        assert gaps[i] == (inverse(c) if a < b else c)
        triples.append((l, c, r))
        x[i + 1, False] = mul(l, x[i, False])
        x[i + 1, True] = mul(r, x[i, True])
        z.append(mul(inverse(x[i + 1, b < a]), c, x[i, a < b]))
    return x, z, triples, gaps


def verify(t, rng):
    m = len(t)
    words = [[i] for i in range(1, 2 * m - 1)]
    for _ in range(m):
        a, b = rng.sample(range(m - 1), 2) if m > 2 else (0, 1)
        if m > 2:
            words[a] = mul(words[a], inverse(words[b]))
    z = words[: m - 1]
    q, x, _, triples = coordinates(t, z, iter(words[m - 1 :]))
    u, v = row(t, triples)
    xx, zz, again, gaps = read(t, u, v)
    assert (x, z, triples) == (xx, zz, again)
    T = sum(map(metric, triples))
    L = metric(u + v + gaps)
    assert T <= 9 * metric(z + q) and L <= 3 * T and T <= 3 * L
    # Use freely chosen words in the crossing subgroup for the unpinned ends.
    pars = [mul(*rng.choices(z, k=4)) for _ in range(m - 1)]
    _, x0, _, small = coordinates(t, z, iter(pars))
    lifted = [[m + j] + w for j, w in enumerate(pars)]
    _, x1, _, large = coordinates(t, z, iter(lifted))
    assert sum(map(metric, large)) <= sum(map(metric, small)) + 6 * (m - 1)
    # In this free factor the Schreier tree can take every edge leaving
    # the base outside the crossing alphabet, then extend radially.
    for key, w in x1.items():
        assert w == x0[key] or (w[0] >= m and w[1:] == x0[key])
    assert read(t, *row(t, large))[:3] == (x1, z, large)
    if m <= 6:
        positions = [i for i in range(m) if i != t[0]]
        orig = {k: j for j, k in enumerate(positions, 1)}
        basis = {orig[k]: w for k, w in zip(t[1:], v, strict=True)}
        trace = [(i + 1, i) for i in range(m - 1)]
        for i, (a, b) in enumerate(pairwise(t)):
            basis[i + m] = u[i]
            trace.extend([(i + m, a), (-orig[b], b)])
            orig[a] = i + m
        trace.extend((-orig[k], 0) for k in range(m) if k != t[-1])
        build(trace, basis, actual=m == 2)
    rng.shuffle(words)
    u, v = words[: m - 1], words[m - 1 :]
    xx, zz, tri, _g = read(t, u, v)
    assert row(t, tri) == (u, v)
    _, _, fresh, _ = coordinates(t, zz, iter(words))
    _, x, _, ret = coordinates(t, zz, iter(xx[k] for k in fresh))
    assert xx == x and ret == tri


def main():
    rng = Random(719)
    for t in ([0, 1], [1, 0], [1, 3, 0, 2], [3, 2, 1, 0], [3, 0, 5, 2, 4, 1]):
        verify(t, rng)
    for m in [3, 5, 8, 13, 23]:
        for _ in range(5):
            verify(rng.sample(range(m), m), rng)
    print("Vertical and horizontal words, both inverses and matching transfer passed.")


if __name__ == "__main__":
    main()
