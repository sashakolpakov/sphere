"""Direct checks on the factorial masked order-three family."""

from itertools import permutations
from math import factorial
from random import Random

from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs, plane


def prefix_order(y, z):
    n = len(y)
    p = y
    while c(p) > 1:
        labels = {v: i for i, b in enumerate(orbs(p)) for v in b}
        i, j = next(
            (b[0], v)
            for b in orbs(mul(inv(p), z))
            for v in b
            if labels[b[0]] != labels[v]
        )
        p = mul(p, cyc(n, (i, j)))
    for q in y, z:
        assert c(q) + c(mul(inv(q), p)) == n + 1
    return p


def build(alpha, beta):
    m = len(beta)
    n = 12 * m
    u, d, w, h, p, r = [tuple(range(k, n, 6)) for k in range(6)]
    # The h,p,r columns on the second bank contain k,q,s.
    k, q, s = h, p, r
    a = [(u[i], h[i], d[i], w[i]) for i in range(2 * m)]
    t = [(u[alpha[i]], w[i], d[i]) for i in range(2 * m)]
    old = tuple(t)
    long = []
    z = []
    prev = inv(alpha)
    for i in orbs(alpha)[0]:
        if i < m:
            long.extend((u[i], p[i], h[i]))
            z.append((u[i], w[prev[i]], h[i], r[i], p[i], d[i]))
        else:
            long.extend((u[i], s[i], q[i], k[i]))
            z.append((u[i], w[prev[i]], k[i], s[i], d[i]))
    plus = []
    for i, b in enumerate(beta):
        j = b + m
        a.append((p[i], q[j], r[i], s[j]))
        t.extend(((p[i], q[j], h[i]), (s[j], r[i], k[j])))
        plus.append((p[i], q[j], h[i], s[j], r[i], k[j]))
    a, t = cyc(n, *a), cyc(n, *t)
    z = cyc(n, *z)
    y = inv(cyc(n, long, tuple(w[i] for i in orbs(prev)[0])))
    assert z == mul(a, inv(t))
    assert y == inv(mul(t, a))
    assert t == mul(t, t, t, t)
    assert mul(t, t) == mul(y, t, z)
    assert mul(z, inv(y)) == mul(a, a)
    assert (c(z), c(y), c(mul(a, a))) == (3 * m, 3 * m + 2, 6 * m)
    assert o(y, z) == 1 and plane(y, z)
    assert tuple((t[p[i]] - 4) // 6 - m for i in range(m)) == beta
    return y, z, t, frozenset(h[:m]), old, plus


def reduced(word):
    out = []
    for x in word:
        if out and x == -out[-1]:
            out.pop()
        else:
            out.append(x)
    while len(out) >= 2 and out[0] == -out[-1]:
        out = out[1:-1]
    return out


def test_groups(z, t, pins, old, plus):
    # Eliminate a letter only once a free cancellation leaves it alone.
    killed = set()
    while True:
        changed = False
        for i, j in enumerate(t):
            row = [i + 1, j + 1] + ([] if i in pins else [-z[i] - 1])
            rem = reduced(x for x in row if abs(x) - 1 not in killed)
            if len(rem) == 1:
                killed.add(abs(rem[0]) - 1)
                changed = True
        if not changed:
            break
    assert len(killed) == len(z)
    # The assignments in the unmasked test give a free quotient.
    images = {v: 0 for b in old for v in b}
    for j, (p, q, h, s, r, k) in enumerate(plus, 1):
        images.update({p: j, q: -j, h: 0, s: -j, r: j, k: 0})
    for i, j in enumerate(t):
        assert not reduced(x for x in (images[i], images[j], -images[z[i]]) if x)


def main():
    rng = Random(54832)
    total = 0
    for m in range(1, 7):
        alpha = cyc(2 * m, rng.sample(range(2 * m), 2 * m))
        refs = set()
        roots = set()
        for beta in permutations(range(m)):
            y, z, t, pins, old, plus = build(alpha, beta)
            refs.add((y, z, pins))
            roots.add(t)
            test_groups(z, t, pins, old, plus)
            total += 1
        assert len(refs) == 1 and len(roots) == factorial(m)
        prefix_order(y, z)
    print(f"{total} masked roots, six fixed coefficient pairs and six full orders")


if __name__ == "__main__":
    main()
