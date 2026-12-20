"""Test the shared-register words against direct nested interval insertions."""

from itertools import pairwise
from random import Random

from verify_crossing_interval_powers import full, inverse, join


def diff(x, y):
    return join(inverse(x), y)


def act(x, y):
    return join(x, y, inverse(x))


def path(xs):
    return sum(len(diff(a, b)) for a, b in pairwise([[]] + xs))


def schedule(h, times):
    q = h + len(times)
    pairs = []
    for t in range(1, h + 1):
        pairs.append((t, q + h - t + 1))
        pairs.extend((h + i, 2 * q - i + 1) for i, s in enumerate(times, 1) if s == t)
    return pairs


def read(words, pairs):
    factors = [(i, word) for i, word in enumerate(words, 1)]
    z, powers = {}, {}
    for i, j in pairs:
        pos = {a: b for b, (a, _) in enumerate(factors)}
        l, r = pos[i], pos[j]
        z[i] = join(*(w for _, w in factors[:l]))
        middle = join(*(w for _, w in factors[l : r + 1]))
        powers[i] = middle
        factors.insert(r + 1, (-j, middle))
        factors.insert(l, (-i, inverse(middle)))
    assert join(*(w for _, w in factors)) == join(*words)
    return z, powers


def expand(words, h, times, order=None):
    q = h + len(times)
    if order is None:
        order = schedule(h, times)
    ls = {i: [2 * q + i] for i in range(1, q + 1)}
    ls[q + 1] = []
    enlarged = []
    costs = {}
    for i, w in enumerate(words[:q], 1):
        r = [3 * q + i]
        middle = join(w, inverse(ls[i + 1]), inverse(r))
        enlarged.extend([ls[i], middle, r])
        costs[i] = (ls[i], middle, r)
    enlarged.extend(words[q:])
    pairs = [(3 * i - 1, 2 * q + j) for i, j in order]
    pairs.extend((3 * i - 2, 3 * i) for i in range(1, q + 1))
    assert full(pairs)
    _, old = read(words, order)
    _, new = read(enlarged, pairs)
    for i, (l, middle, r) in costs.items():
        assert new[3 * i - 1] == old[i]
        assert new[3 * i - 2] == join(l, inverse(old[i]), middle, r)
    old_price = sum(map(len, words)) + sum(map(len, old.values()))
    new_price = sum(map(len, enlarged)) + sum(map(len, new.values()))
    assert new_price <= 2 * old_price + 8 * q


def from_letters(h, times, words):
    q = h + len(times)
    z, powers = read(words, schedule(h, times))
    b, left, prefix = [], [], []
    for s in range(1, h + 1):
        left.append(join(prefix, z[s]))
        b.append(powers[s])
        prefix = join(prefix, act(z[s], b[-1]))
    a, u = [], []
    y = [[] for _ in range(h + 1)]
    for i, t in enumerate(times, h + 1):
        a.append(powers[i])
        u.append(join(*y[: t + 1], z[i]))
        y[t] = join(y[t], act(z[i], a[-1]))
    return b, left, a, u, join(*words[:q])


def to_letters(times, data):
    b, left, a, u, spare = data
    h = len(b)
    assert left[0] == []
    c = [[]]
    w = [[] for _ in range(h + 1)]
    for pos, word in zip(left, b, strict=True):
        c.append(join(act(pos, word), c[-1]))
    v = []
    for i, t in enumerate(times):
        v.append(join(c[t], u[i]))
        centered = [join(inverse(v[i]), x, u[i]) for x in c]
        assert not centered[t]
        aa = act(u[i], a[i])
        vv = act(v[i], a[i])
        for s in range(t, h + 1):
            w[s] = join(vv, w[s])
            if s > t:
                c[s] = join(act(c[t], aa), c[s], inverse(aa))
                centered[s] = act(a[i], centered[s])
        assert all(
            join(v[i], x, inverse(u[i])) == y for x, y in zip(centered, c, strict=True)
        )
        if i + 1 < len(times):
            r = diff(u[i], u[i + 1])
            l = diff(v[i], join(c[times[i + 1]], u[i + 1]))
            assert centered[times[i + 1]] == join(l, inverse(r))
            if t < times[i + 1]:
                extra = diff(a[i], r)
                for s in range(t + 1, h + 1):
                    raw = act(inverse(a[i]), centered[s])
                    next_raw = act(inverse(a[i]), centered[times[i + 1]])
                    assert join(inverse(l), centered[s], r) == act(
                        inverse(extra), diff(next_raw, raw)
                    )
    out = [join(w[s], left[s]) for s in range(h)]
    assert not out[0]
    p = left + v + [spare]
    p.extend(join(x, y) for x, y in reversed(list(zip(out, b, strict=True))))
    p.extend(join(x, y) for x, y in reversed(list(zip(u, a, strict=True))))
    words = [diff(x, y) for x, y in pairwise(p)]
    total = sum(map(len, a + b))
    register = total + sum(map(path, [left, v, out, u]))
    interval = total + sum(map(len, words))
    assert interval <= 3 * register + 2 * len(spare)
    assert register <= 9 * interval
    return words


def check(h, times, rng):
    q = h + len(times)
    letters = [[i] for i in range(1, 2 * q + 1)]
    raw = from_letters(h, times, letters)
    assert to_letters(times, raw) == letters
    expand(letters, h, times)
    for mixed in (False, True):
        if mixed:
            for _ in range(q):
                i, j = rng.sample(range(2 * q), 2)
                letters[i] = join(letters[i], inverse(letters[j]))
        data = (
            letters[:h],
            [[]] + letters[h : 2 * h - 1],
            letters[2 * h - 1 : q + h - 1],
            letters[q + h - 1 : -1],
            letters[-1],
        )
        words = to_letters(times, data)
        assert from_letters(h, times, words) == data
        expand(words, h, times)


def varied(order, rng):
    k = len(order)
    w = [order.index(i) for i in range(k)]
    pairs = [(i + 1, 2 * k - w[i]) for i in range(k)]

    def edge(j):
        target = next((l + 1 for l in range(j + 1, k) if w[l] > w[j]), None)
        return [-j - 1] + ([target] if target else [])

    g = [edge(j) for j in range(k)]
    prefixes = [join(*(g[j] for j in range(i) if w[j] > w[i])) for i in range(k)]
    for p, (i, j) in enumerate(pairwise(order)):
        selected = [x for x in range(min(i, j) + 1, max(i, j)) if w[x] > p + 1]
        desc = sum(w[a] > w[b] for a, b in pairwise(selected))
        raw = join(*(g[x] for x in selected))
        expected = raw if i < j else inverse(join(g[j], raw))
        assert expected == diff(prefixes[i], prefixes[j])
        assert len(expected) <= 4 + 2 * desc
    u = [[]] + [join(g[rng.randrange(k)], [k + i]) for i in range(1, k)]
    a = [act(inverse(x), inverse(y)) for x, y in zip(u, g, strict=True)]
    v = [join(y, x) for x, y in zip(u, prefixes, strict=True)]
    p = u + [[2 * k]] + [join(v[j], a[j]) for j in reversed(order)]
    words = [diff(x, y) for x, y in pairwise(p)]
    _, powers = read(words, pairs)
    assert [powers[i + 1] for i in range(k)] == a
    expand(words, 0, order, pairs)


def main():
    rng = Random(884991)
    tests = [
        (1, [1]),
        (1, [1] * 4),
        (5, [4]),
        (4, [3, 1, 1, 4]),
        (3, [1, 2, 3, 2, 3, 1]),
    ]
    for h in (2, 3, 4, 6):
        tests.append((h, rng.sample(range(1, h + 1), h)))
        tests.append((h, rng.choices(range(1, h + 1), k=7)))
    for h, times in tests:
        check(h, times, rng)
    for k in (1, 2, 5, 12, 35):
        varied(rng.sample(range(k), k), rng)
    print(
        "Shared registers, recentering, both basis changes and full-return insertions passed."
    )


if __name__ == "__main__":
    main()
