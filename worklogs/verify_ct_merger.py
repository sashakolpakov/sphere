"""Direct checks of rightmost-first CT mergers, words and first returns."""

from collections import Counter
from itertools import pairwise
from random import Random


def mul(a, b):
    return tuple(a[i] for i in b)


def labels(p):
    lab = {}
    for i in range(len(p)):
        if i in lab:
            continue
        x = i
        while x not in lab:
            lab[x] = i
            x = p[x]
        assert x == i
    return tuple(lab[i] for i in range(len(p)))


def count(p):
    return len(set(labels(p)))


def connected(a, b):
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in (a[x], b[x]):
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == len(a)


def check_charts(state):
    a, b, c = state
    n = len(c)
    e = tuple(range(n))
    t = mul(a, b)
    assert t == mul(b, a)
    for i in range(n):
        assert len({i, a[i], b[i], t[i]}) == 4
    for g in a, b:
        assert mul(g, g) == e and connected(c, g)
        assert count(c) + count(mul(c, g)) == n // 2 + 2


def square_words(state):
    a, b, c = state
    t = mul(a, b)
    d = [x + 1 for x in labels(c)]
    return [
        (d[i], -d[a[i]], d[t[i]], -d[b[i]])
        for i in range(len(c))
        if i == min(i, a[i], b[i], t[i])
    ]


def reduced(word):
    w = []
    for x in word:
        if w and w[-1] == -x:
            w.pop()
        else:
            w.append(x)
    while w and w[0] == -w[-1]:
        w = w[1:-1]
    return tuple(w)


def first_return(p, n):
    out = []
    for i in range(n):
        j = p[i]
        while j >= n:
            j = p[j]
        out.append(j)
    return tuple(out)


def candidates(state, mode):
    a, b, c = state
    t = mul(a, b)
    tc = labels(mul(t, c))
    for swap, g in enumerate((b, a)):
        gc = labels(mul(g, c))
        for p in range(len(c)):
            for s in range(len(c)):
                if p != s and gc[p] == gc[s] and (tc[p] != tc[s]) == mode:
                    yield swap, p, s


def step(state, choice, stats):
    swap, p, s = choice
    a, b, c = state
    n = len(c)
    u, v, x, y = range(n, n + 4)
    aa, bb = (v, u, y, x), (y, x, v, u)
    if swap:
        aa, bb = bb, aa
    cc = [*c, v, c[p], c[s], y]
    cc[p], cc[s] = u, x
    nxt = a + aa, b + bb, tuple(cc)
    check_charts(nxt)
    assert first_return(nxt[2], n) == c
    assert count(nxt[2]) == count(c) + 1
    paths = {"a": ((u,), (x, y)), "b": ((u, y, v), (x,)), "t": ((u,), (x, v, y))}
    if swap:
        paths["a"], paths["b"] = paths["b"], paths["a"]
    for name, g, j in (
        ("a", a, nxt[0]),
        ("b", b, nxt[1]),
        ("t", mul(a, b), mul(*nxt[:2])),
    ):
        old = mul(c, g)
        new = mul(nxt[2], j)
        want = list(old)
        if name == "t" or (name == "a") == swap:
            want[g[p]], want[g[s]] = c[s], c[p]
        for start, middle in zip((g[p], g[s]), paths[name], strict=True):
            path = (start, *middle, want[start])
            assert all(new[i] == j for i, j in pairwise(path))
        if name != "t" and (name == "a") != swap:
            assert new[v] == v
        assert first_return(new, n) == tuple(want)
        if name == "t":
            split = labels(old)[g[p]] == labels(old)[g[s]]
            assert count(new) - count(old) == (1 if split else -1)
        else:
            assert count(new) == count(old) + 1
    words = square_words(nxt)
    assert words[:-1] == square_words(state)
    fresh = y + 1
    z = labels(c)[s] + 1
    assert sum(abs(x) == fresh for x in words[-1]) == 1
    assert not reduced(
        [x if abs(x) != fresh else (z if x > 0 else -z) for x in words[-1]]
    )
    stats["splits" if split else "merges"] += 1
    stats["reversed" if swap else "direct"] += 1
    stats["same C" if labels(c)[p] == labels(c)[s] else "different C"] += 1
    if c[p] == s or c[s] == p:
        stats["adjacent"] += 1
    if c[p] == p or c[s] == s:
        stats["singleton"] += 1
    return nxt


def binary_rank(rows):
    v = {}
    for x in rows:
        while x and x.bit_length() in v:
            x ^= v[x.bit_length()]
        if x:
            v[x.bit_length()] = x
    return len(v)


def check_output(state, old, root):
    a, b, c = state
    t = mul(a, b)
    r = mul(c, t)
    assert count(r) == 1
    n = len(c)
    order = [root]
    for _ in range(n - 1):
        order.append(r[order[-1]])
    name = {x: i for i, x in enumerate(order)}
    mu, nu = (tuple(name[g[i]] for i in order) for g in (a, b))
    successor = tuple(range(1, n)) + (0,)
    w = mul(successor, mul(mu, nu))
    assert w == tuple(name[c[i]] for i in order)
    assert mul(successor, mu) == mul(w, nu)
    assert mul(successor, nu) == mul(w, mu)
    m = len(old[2])
    for g, h in zip((mu, nu, w), old, strict=True):
        for x in range(m):
            i = g[name[x]]
            while order[i] >= m:
                i = g[i]
            assert order[i] == h[x]

    # The omitted cycle in each of the three packet lists contains the same root.
    rows = []
    for g in (mu, nu, mul(mu, nu)):
        p = mul(successor, g)
        idx = labels(p)
        words = dict.fromkeys(idx, 0)
        for j in range(n):
            words[idx[j]] ^= (1 << j) ^ (1 << g[j])
        rows.extend(x for k, x in words.items() if k != idx[0])
    sq = []
    for word in square_words(old):
        row = 0
        for x in word:
            row ^= 1 << (abs(x) - 1)
        sq.append(row)
    nullity = count(old[2]) - 1 - binary_rank(sq)
    assert 3 * n // 4 - binary_rank(rows) == nullity
    if nullity == 0:
        assert n // 4 <= 3 * m // 4 + 1 - count(old[2])


def main():
    rng = Random(3421)
    stats = Counter()
    a = (1, 0, 3, 2)
    b = (3, 2, 1, 0)
    for base in ((1, 2, 3, 0), (1, 2, 0, 3), (2, 1, 0, 3), (2, 3, 0, 1)):
        for size in (1, 2, 4, 8, 15):
            for _ in range(4):
                state = a, b, base
                check_charts(state)
                for _ in range(size - 1):
                    opts = list(candidates(state, False)) or list(
                        candidates(state, True)
                    )
                    state = step(state, rng.choice(opts), stats)
                old = state
                t = mul(old[0], old[1])
                for _ in range(count(mul(old[2], t)) - 1):
                    opts = list(candidates(state, True))
                    assert opts
                    assert any(
                        i == (state[0] if flip else state[1])[state[2][p]]
                        for flip, p, i in opts
                    )
                    state = step(state, rng.choice(opts), stats)
                for root in (0, rng.randrange(len(state[2]))):
                    check_output(state, old, root)
                    stats["readings"] += 1
    print(dict(stats))


if __name__ == "__main__":
    main()
