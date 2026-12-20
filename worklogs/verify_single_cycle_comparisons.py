"""Check single-cycle comparisons, binary decoding and kernel recovery."""

from itertools import chain
from random import Random

from verify_one_letter_conjugators import conjugate
from verify_one_walk_free_group import inverse, mul
from verify_two_block_free_identity import inserted


def linear(w):
    out = 0
    for x in w:
        out ^= 1 << (abs(x) - 1)
    return out


def candidate(q):
    n = len(q)
    pivots = {}

    def clear(w):
        v = 0
        while w and (j := w.bit_length()) in pivots:
            a, b = pivots[j]
            w ^= a
            v ^= b
        return w, v

    for i in range(1, n):
        a, b = clear(linear(q[i]))
        assert a
        pivots[a.bit_length()] = a, b ^ (1 << i)

    def dual(w):
        v = 0
        while w:
            j = w.bit_length()
            a, b = pivots.get(j, (1 << (j - 1), 0))
            w ^= a
            v ^= b
        return v

    terms = [0] * n
    prefix = 0
    for x in chain.from_iterable(q):
        t = dual(linear([x]))
        u = prefix if x > 0 else prefix ^ t
        while u:
            j = u.bit_length() - 1
            terms[j] ^= t
            u ^= 1 << j
        prefix ^= t
    assert not prefix
    pos = list(range(n))
    for i in range(1, n):
        for j in range(i + 1, n):
            if terms[i] >> j & 1:
                pos[i] += 1
                pos[j] -= 1
    assert sorted(pos) == list(range(n))
    return sorted(range(n), key=pos.__getitem__)


def recover(a, g, order):
    n = len(a)
    pos = {i: j for j, i in enumerate(order)}
    sigma = [pos[(i + 1) % n] for i in order]
    a = [a[i] for i in order]
    g = [g[i] for i in order]
    d = []
    t = []
    for i, k in enumerate(sigma):
        d.append(mul(t, a[i], g[i]))
        t = mul(d[-1], inverse(a[k]), inverse(g[i]))
    assert t == []
    p = r = []
    old = 0
    names = []
    for i, k in enumerate(sigma):
        names.append(old)
        old = sigma[old]
        assert mul(inverse(a[i]), inverse(p), r, d[i]) == g[i]
        p = mul(p, a[i])
        r = mul(r, conjugate(d[i], a[k]))
    assert p == r and [order[j] for j in names] == list(range(n))
    change = [mul(inverse(u), v) for u, v in zip(d, d[1:] + [[]])]
    b = sum(map(len, a + g))
    assert sum(map(len, change)) + len(d[0]) <= 2 * b
    assert len(mul(*change, p)) + sum(map(len, change + a)) <= 4 * b


def check(j, h, pi, small):
    m = len(j)
    n = 2 * m
    r = [2 * i for i in range(m)]
    s = [(2 * i - 1) % n for i in range(m)]
    x = [[m + i + 1] for i in range(m)]
    if small:
        x[0] = []
    v = [mul(inverse(x[0]), u) for u in h]
    a = [None] * n
    g = [None] * n
    for i, (l, k) in enumerate(zip(r, s)):
        a[l] = mul(inverse(x[i]), j[i])
        if small:
            a[k] = inverse(x[i])
            g[k] = mul(inverse(x[i]), inverse(h[i]))
            g[l] = []
        else:
            a[k] = conjugate(v[i], inverse(x[i]))
            g[k] = mul(v[i], x[i])
            g[l] = inverse(v[(i + 1) % m])
    if small:
        d, p = a, g
        z = [m + 1]
        a = [conjugate(inverse(u), mul(w, z)) for u, w in zip(p, d)]
        g = [mul(inverse(p[i]), p[(i + 1) % n]) for i in range(n)]
        assert max(map(len, d)) <= 6 and max(map(len, p)) <= 2
    else:
        assert max(map(len, a)) <= 6 and max(map(len, g)) <= 3
        assert sum(map(len, a + g)) <= 16 * m
    q = [mul(a[i], conjugate(g[i], inverse(a[(i + 1) % n]))) for i in range(n)]
    for i, (l, k) in enumerate(zip(r, s)):
        assert q[l] == mul(inverse(x[i]), j[i], x[(i + 1) % m])
        assert q[k] == conjugate(v[i], inverse(j[i]))
    order = candidate(q)
    assert order == r + [s[i] for i in reversed(pi)]
    assert not mul(*(q[i] for i in order))
    recover(a, g, order)


def main():
    rng = Random(90172)
    for _ in range(200):
        m = rng.randrange(1, 23)
        indices = list(range(1, m + 1))
        pi = rng.sample(indices, m)
        w = inserted(pi, [-1] * m)
        if max(map(len, w.values())) > 5:
            pi = []
            for i in range(0, m, 4):
                part = indices[i : i + 4]
                rng.shuffle(part)
                pi.extend(part)
            w = inserted(pi, [-1] * m)
        # First list is in pi order, second list in natural order.
        for small in [True, False]:
            check(
                [w[i] for i in pi],
                [[i] for i in pi],
                [pi.index(i) for i in indices],
                small,
            )
    # A commutator in the conjugator is invisible in degree two.
    q = [[1], [2], [-2, -1]]
    q[0] = conjugate([1, 2, -1, -2], q[0])
    assert candidate(q) == [0, 1, 2] and mul(*q)
    print("Cycle order, exact free products, substitutions and costs verified.")


if __name__ == "__main__":
    main()
