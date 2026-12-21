"""Recover the three original rotations and check both signed charts."""

from itertools import permutations, product
from random import Random

from verify_signed_dual_pair import count, cycle_names, inv, mul, plane, verify
from verify_three_strip_appendix import reduced, reverse


def common(b, c):
    # Multiply b by a tree sublist of a shortest word for b^-1 c.
    z = mul(inv(b), c)
    u = list(b)
    for i in range(len(b)):
        if i != cycle_names(z)[i]:
            continue
        j = inv(z)[i]
        while i != j:
            if cycle_names(u)[i] != cycle_names(u)[j]:
                u[i], u[j] = u[j], u[i]
            j = inv(z)[j]
    return tuple(u)


def encode(a, b, c, j=0):
    k = len(a)
    u = common(b, c)
    assert count(u) == 1 and plane(u, c) and plane(u, b)
    e, h = 2 * k, 2 * k + 1
    f = list(a) + [k + i for i in u] + [k + u[j], a[j]]
    f[j] = e
    f[k + j] = h
    d = list(b) + [k + i for i in c] + [h, b[j]]
    d[j] = e
    v = tuple(range(k, 2 * k)) + tuple(range(k)) + (h, e)
    return tuple(f), tuple(d), v


def decode(f, d, v, e):
    h = v[e]
    hats = set()
    j = f[e]
    while j != h:
        hats.add(j)
        j = f[j]
    old = sorted(set(range(len(v))) - hats - {e, h})
    assert {v[i] for i in old} == hats

    def restrict(p):
        def nxt(i):
            j = p[i]
            while j not in old:
                j = p[j]
            return old.index(j)

        return tuple(nxt(i) for i in old)

    return restrict(f), restrict(d), tuple(old.index(v[d[v[i]]]) for i in old)


def words(a, b, c, j):
    # C2 generator r with the signed x pin, old variables u,w.
    k = len(a)
    f, d, v = encode(a, b, c, j)
    ua, wb = cycle_names(a), cycle_names(b)
    u = [() if i == ua[j] else (2 + i,) for i in ua]
    w = [() if i == wb[j] else (2 + k + i,) for i in wb]
    r = (1,)
    y = [reduced(r, t) for t in u] + [r] * (k + 2)
    t = [reduced(i, h) for i, h in zip(u, w, strict=True)]
    z = [reduced(reverse(r), reverse(t[min(i, c[i])]), reverse(r)) for i in range(k)]
    x = w + z + [(), ()]
    assert all(y[i] == y[f[i]] and x[i] == x[d[i]] for i in range(len(f)))
    for i in range(k):
        rel = reduced(y[i], x[i], y[v[i]], x[v[i]])
        assert rel == reduced(r, t[i], reverse(t[min(i, c[i])]), reverse(r))
    assert reduced(y[-1], x[-1], y[-2], x[-2]) == (1, 1)


if __name__ == "__main__":
    rng = Random(21)
    for k in (2, 4, 6, 8, 10, 14):
        c = tuple(i ^ 1 for i in range(k))
        if k <= 4:
            ps = [p for p in permutations(range(k)) if plane(p, c)]
            tests = [(a, b) for a, b in product(ps, repeat=2) if plane(a, b)]
        else:
            # Start with a rotation and alter its companion by splitting a cycle.
            tests = []
            for _ in range(200):
                order = list(range(k))
                rng.shuffle(order)
                translate = tuple(order)
                a = mul(translate, tuple((i + 1) % k for i in range(k)), inv(translate))
                if not plane(a, c):
                    continue
                b = list(a)
                for _ in range(k):
                    i, j = rng.sample(range(k), 2)
                    b[i], b[j] = b[j], b[i]
                    if plane(a, b) and plane(b, c):
                        tests.extend([(a, tuple(b)), (tuple(b), a)])
                    else:
                        b[i], b[j] = b[j], b[i]
            tests.append((tuple((i + 1) % k for i in range(k)),) * 2)
        assert tests
        rng.shuffle(tests)
        for a, b in tests[:60]:
            j = rng.randrange(k)
            f, d, v = encode(a, b, c, j)
            assert plane(f, d) and plane(f, mul(v, d, v))
            assert decode(f, d, v, 2 * k) == (a, b, c)
            words(a, b, c, j)
            verify(f, d, v, j)
    print(
        "Verified the two signed rotations, single-mark recovery and free product relators."
    )
