"""A prefix path gives a swap certificate from any independent H words."""

from itertools import pairwise
from random import Random

from verify_all_interval_columns import INNER, tree_marks
from verify_interval_swap_orbits import full, inverse, mul


def follow(pairs, bits, h):
    n = len(pairs)
    u = [[] for _ in range(2 * n + 1)]
    nbr = [[] for _ in u]
    for (l, r), b, w in zip(pairs, bits, h):
        l += 1
        r += 1
        assert u[l - 1] == u[l] and u[r - 1] == u[r]
        for a in [0, 1]:
            d = mul(inverse(u[r]), (inverse(w) if b < a else w) * abs(b - a), u[l])
            nbr[l - a].append((r - a, d))
            nbr[r - a].append((l - a, inverse(d)))
        for t in range(l, r):
            u[t] = mul(w, u[t])
    p = {0: []}
    t = 0
    while t < 2 * n:
        ((j, v),) = [(j, w) for j, w in nbr[t] if j not in p]
        p[j] = mul(v, p[t])
        t = j
    assert len(p) == 2 * n + 1
    return [mul(inverse(p[i]), p[i + 1]) for i in range(2 * n)]


def recover(pairs, bits, v):
    w = v[:]
    h = []
    for (l, r), b in zip(pairs, bits):
        assert not mul(*w[l + 1 - b : r + 1 - b])
        y = mul(*w[:l])
        h.append(mul(y, w[r], inverse(w[l]), inverse(y)))
        w[l], w[r] = w[r], w[l]
    assert full(h)
    assert follow(pairs, bits, h) == v
    return h


def endpoints(circle, order):
    return [(circle.index(i), circle.index(-i)) for i in order]


def join(circle, order, a, u):
    m = len(a)
    marks = tree_marks(circle)
    g = [[]]
    z = []
    v = []
    extra = []
    for j, t in enumerate(circle):
        w = a[t] if t > 0 else []
        g[-1] = mul(g[-1], inverse(w))
        if j in marks:
            i = m + len(extra) + 1
            extra.append(i)
            g[-1] = mul(g[-1], w)
            z.extend([i, t, -i])
            v.extend([[100 + i], w, inverse(w)])
            g.extend([[], [], [-100 - i]])
        else:
            z.append(t)
            v.append(w)
            g.append([])
        if j < len(u):
            g[-1] = mul(g[-1], u[j])
    assert not tree_marks(z)
    d = len(v)
    new = []
    words = []
    for j, t in enumerate(z):
        if j:
            new.extend([d // 2 + j, -d // 2 - j])
            words.extend([mul([-300 - abs(z[j - 1])], g[j], [-200 - abs(t)]), []])
        words.append([200 + abs(t)] + v[j] + [300 + abs(t)])
        new.append(t)
    assert not tree_marks(new)
    assert [t for t in new[::3] if abs(t) <= m] == circle
    pairs = endpoints(new, list(range(d // 2 + 1, 3 * d // 2)) + extra + order)
    recover(pairs, [0] * len(pairs), words)
    assert sum(map(len, words)) <= 18 * m + 4 * (
        sum(map(len, a.values())) + sum(map(len, u))
    )
    # The nine-position version also preserves connectedness.
    labels = []
    for j, t in enumerate(z):
        local = [None] * 9
        local[1] = t
        for k, (l, r) in enumerate(INNER):
            name = d // 2 + 4 * j + k + 1
            local[l] = name
            local[r] = -name
        labels.extend(local)
    assert not tree_marks(labels)
    return pairs


def main():
    rng = Random(92)
    for m in [1, 2, 5, 9]:
        p = list(range(1, m + 1))
        circle = []
        for i in p:
            circle.insert(rng.randrange(len(circle) + 1), i)
            circle.append(-i)
        rng.shuffle(p)
        a = {i: [i] for i in p}
        x = []
        live = set()
        for t in circle:
            x.append([j for j in p[: p.index(abs(t))] if j in live])
            live.symmetric_difference_update({abs(t)})
        u = [mul(inverse(x1), x2) for x1, x2 in pairwise(x)]
        pairs = join(circle, p, a, u)
        rng.shuffle(pairs)
        bits = rng.choices([0, 1], k=len(pairs))
        for h in (
            [[j + 1] for j in range(len(pairs))],
            [[j + 1] * 3 for j in range(len(pairs))],
        ):
            assert recover(pairs, bits, follow(pairs, bits, h)) == h
    print(
        "Verified uniform swaps, both connected transfers and recovery on the prefix path."
    )


if __name__ == "__main__":
    main()
