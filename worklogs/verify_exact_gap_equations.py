"""Check exact gap equations in both directions and active word splitting."""

from itertools import pairwise
from random import Random

from verify_one_walk_free_group import inverse, mul


def full(rows):
    pivots = {}
    for w in rows:
        x = 0
        for c in w:
            x ^= 1 << abs(c)
        while x and x.bit_length() in pivots:
            x ^= pivots[x.bit_length()]
        if not x:
            return False
        pivots[x.bit_length()] = x
    return True


def query(circle, b, d):
    pos = {t: i for i, t in enumerate(circle)}
    return {
        i: mul(
            *(
                b[j] if pos[j] < pos[i] else d[j]
                for j in sorted(b, key=lambda t: pos[-t])
                if pos[i] < pos[-j] < pos[-i]
            )
        )
        for i in b
    }


def ordered(circle, a, u, order):
    assert full(a.values())
    rank = {i: k for k, i in enumerate(order)}
    x = [[]]
    for w in reversed(u):
        x.append(mul(x[-1], inverse(w)))
    x.reverse()
    h = {
        t: mul(y, a[t] if t > 0 else inverse(a[-t]), inverse(y))
        for t, y in zip(circle, x)
    }
    live = {}
    total = []
    for j, t in enumerate(circle):
        i = abs(t)
        p = mul(*(live[k] for k in order[: rank[i]] if k in live))
        if t > 0:
            live[i] = mul(inverse(p), h[t], p)
        else:
            start = circle.index(i)
            mid = mul(
                *(h[s] for s in circle[start + 1 : j][::-1] if rank[abs(s)] < rank[i])
            )
            assert x[j] == mul(mid, x[start])
            gap = []
            for k in range(start, j):
                s = circle[k]
                if rank[abs(s)] < rank[i]:
                    gap = mul(gap, inverse(a[s]) if s > 0 else a[-s])
                gap = mul(gap, u[k])
            assert gap == []
            assert h[t] == mul(p, inverse(live.pop(i)), inverse(p))
        total = mul(h[t], total)
        assert total == mul(*(live[k] for k in order if k in live))
    assert total == []


def arbitrary(circle, rng):
    order = list(range(1, len(circle) // 2 + 1))
    rng.shuffle(order)
    m = len(order)
    factors = {i: [i, i, i, m + 1] for i in order}
    y = {i: rng.choices([m + 2, -m - 3], k=rng.randrange(3)) for i in order}
    a = {i: mul(inverse(y[i]), factors[i], y[i]) for i in order}
    live = set()
    x = []
    for t in circle:
        i = abs(t)
        x.append(mul(*(factors[j] for j in order[: order.index(i)] if j in live), y[i]))
        live.symmetric_difference_update({i})
    u = [mul(inverse(r), s) for r, s in pairwise(x)]
    ordered(circle, a, u, order)
    split(circle, a, u, order)


def check(circle, a, u):
    ordered(circle, a, u, sorted(a))
    pos = {t: i for i, t in enumerate(circle)}
    assert full(a.values())
    for i in a:
        p = []
        for j in range(pos[i], pos[-i]):
            t = circle[j]
            if t < 0 and pos[-t] < pos[i]:
                p = mul(p, a[-t])
            p = mul(p, u[j])
        assert p == []
    extra = max(abs(x) for w in list(a.values()) + u for x in w)
    b = {i: w for i, w in a.items()}
    d = {i: [] for i in a}
    new = []
    for j, t in enumerate(circle):
        new.append(t)
        if j < len(u):
            name = len(b) + 1
            new.extend([name, -name])
            b[name] = [extra + j + 1]
            d[name] = u[j]
    assert new[::3] == circle
    assert full([b[j] + d[j] for j in b])
    assert not any(query(new, b, d).values())


def test(gaps, rng):
    m = len(gaps)
    circle = []
    a = {}
    b = {}
    d = {}
    for i, g in enumerate(gaps, 1):
        circle.insert(g, i)
        circle.append(-i)
        before = rng.choices(list(range(-m - 3, -m)), k=rng.randrange(4))
        b[i] = [i] + before
        d[i] = rng.choices(list(range(m + 4, m + 8)), k=rng.randrange(4))
        a[i] = mul(b[i], inverse(d[i]))
    q = query(circle, b, d)
    u = [[] for _ in range(2 * m - 1)]
    for j, t in enumerate(circle):
        if t < 0:
            if j < len(u):
                u[j] = d[-t]
        else:
            if j:
                u[j - 1] = mul(u[j - 1], q[t])
            u[j] = inverse(q[t])
    check(circle, a, u)
    split(circle, a, u)
    arbitrary(circle, rng)


def split(circle, a, u, order=None):
    m = len(a)
    runs = {}
    aa = {}
    last = m + 8
    for i, w in a.items():
        start = len(aa) + 1
        runs[i] = list(range(start, start + len(w)))
        x = []
        for j, c in enumerate(w):
            last += 1
            y = [last] if j + 1 < len(w) else []
            aa[start + j] = inverse(x) + [c] + y
            x = y
    new = []
    uu = []
    for j, t in enumerate(circle):
        group = runs[t][::-1] if t > 0 else [-z for z in runs[-t]]
        new.extend(group)
        uu.extend([[] for _ in group[1:]])
        if j < len(u):
            uu.append(u[j])
    if order is None:
        check(new, aa, uu)
    else:
        ordered(new, aa, uu, [t for i in order for t in runs[i]])
    assert max(map(len, aa.values())) <= 3
    end_marks = {g[-1] for g in runs.values()}
    count = 1
    names = {}
    for t in new:
        if t < 0:
            names[-t] = count
            count += int(-t in end_marks)
    assert [
        (1 if t > 0 else -1) * names[abs(t)] for t in new if abs(t) in end_marks
    ] == circle


def main():
    rng = Random(984012)
    for m in (1, 2, 5, 11, 18):
        for _ in range(5):
            test([rng.randrange(2 * i - 1) for i in range(1, m + 1)], rng)
    print("Exact gap products, arbitrary orders, rank and nested splitting verified.")


if __name__ == "__main__":
    main()
