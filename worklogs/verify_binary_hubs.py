"""Verify the binary hub criterion using the two positive lists."""

from collections import Counter
from random import Random

from verify_all_commuting_registers import invariants
from verify_one_conjugator_words import count, positive
from verify_register_first_return import hom
from verify_residue_complements import cycles, inv, mul


def perm(lists):
    p = [-1] * sum(map(len, lists))
    for a in lists:
        for i, j in zip(a, a[1:] + a[:1], strict=True):
            assert p[i] == -1
            p[i] = j
    return tuple(p)


def names(n, flip):
    a = [2 * i + flip[i] for i in range(n)]
    b = [2 * i + 1 - flip[i] for i in range(n)]
    return a, b


def data(p, flip, t):
    n = len(p)
    a, b = names(n, flip)
    u, v = 2 * n, 2 * n + 1
    sites = range(2 * n + 2)
    pos = [[2 * i] for i in sites]
    neg = [[2 * i + 1] for i in sites]
    rows = [[2 * i, 2 * i + 1] for i in sites]
    start = 4 * n + 4
    for i in range(n):
        m = start + 4 * i
        rows.append(list(range(m, m + 4)))
        pos[v].append(m)
        neg[a[p[i]]].append(m + 1)
        pos[a[i]].append(m + 2)
        neg[b[i]].append(m + 3)
    # Reverse index P^-1 at V.
    pos[v][1:] = [start + 4 * inv(p)[i] for i in reversed(range(n))]
    start += 4 * n
    for i in range(2 * n):
        m = start + 2 * i
        pos[u].append(m)
        neg[i].insert(1, m + 1)
    for i in range(n):
        if flip[i]:
            neg[a[i]][1:] = reversed(neg[a[i]][1:])
    for c in cycles(inv(t)):
        rows.append([k for i in c for k in (start + 2 * i, start + 2 * i + 1)])
    H = perm(pos + neg)
    s = perm(rows)
    return H, s


def recover(s, j):
    u = max(cycles(j), key=len)
    n = (len(u) - 1) // 2
    sign = {u[0]: True}
    queue = [u[0]]
    for i in queue:
        for k, x in ((s[i], not sign[i]), (j[i], sign[i])):
            if k not in sign:
                queue.append(k)
            assert sign.setdefault(k, x) == x
    h0 = inv(j)
    h = tuple(h0[i] if sign[i] else j[i] for i in range(len(s)))
    (origin,) = [i for i in u if h[s[i]] == s[i]]
    slots = []
    i = h[origin]
    while i != origin:
        slots.append(i)
        i = h[i]
    si = inv(s)
    t = tuple(slots.index(si[si[i]]) for i in slots)
    dig = []
    owner = {}
    for k, i in enumerate(slots):
        a = s[i]
        ng = [a, h[a], h[h[a]]]
        for q in ng:
            owner[q] = k // 2
        (x,) = [si[q] for q in ng if si[q] not in u and s[q] == si[q]]
        dig.append(x)
    flip = tuple(h[i] == i for i in dig[::2])
    p = tuple(owner[si[h[dig[2 * i + flip[i]]]]] for i in range(n))
    return p, flip, t


def action(h, s):
    hi = inv(h)
    return tuple(hi[i] if i % 2 == 0 else h[i] for i in range(len(h)))


def check(p, flip, t, stats):
    n = len(p)
    a, b = names(n, flip)
    d = [inv(t)[b[i]] for i in inv(p)]
    assert sum(i >= j for i, j in zip(d, d[1:] + d[:1], strict=True)) == 1
    H, s = data(p, flip, t)
    r = mul(s, H, inv(s))
    assert count(r, H) == 2 and count(r, s) == 1
    assert 2 * len(cycles(H)) + len(cycles(mul(H, r))) == len(s) + 4
    assert len(s) == 12 * n + 4
    plus = [i for i in range(len(s)) if i % 2 == 0]
    minus = [s[i] for i in plus]
    A = tuple(plus.index(r[i]) for i in plus)
    B = inv(tuple(minus.index(r[i]) for i in minus))
    h = tuple(plus.index(inv(s)[inv(s)[i]]) for i in plus)
    k, words = positive(A, B, h)
    cid = {i: j for j, c in enumerate(cycles(t), 1) for i in c}
    rel = [[cid[2 * i], cid[2 * i + 1], -cid[d[i]]] for i in range(n)] + [
        [cid[i] for i in d]
    ]
    m = len(cycles(t))
    assert invariants(k, words) == invariants(m, rel)
    j = action(H, s)
    if n >= 2:
        z = list(range(len(s)))
        Random(19 + n).shuffle(z)
        assert recover(mul(z, s, inv(z)), mul(z, j, inv(z))) == (p, tuple(flip), t)
    rsize, rwords = positive(j, j, s)
    assert invariants(rsize, rwords) == invariants(m, rel)
    stats["abelian"] += 1
    if n <= 5:
        assert hom(k, words, {}) == hom(m, rel, {})
        stats["noncommutative"] += 1
    if m == n + 1:
        assert (
            2 * m + 2 * (3 * n + 2) + len(cycles(mul(inv(s), inv(j), s, j)))
            == len(s) + 2
        )
        if invariants(m, rel)[0] == 0:
            assert count(s, mul(inv(j), s, j)) == 1
        stats["balanced"] += 1
        primal = [[i + 1 for i in c] for c in cycles(t)]
        primal.extend(
            [2 * n + 1, -(a[p[i]] + 1), a[i] + 1, -(b[i] + 1)] for i in range(n)
        )
        assert invariants(m, rel) == invariants(2 * n + 1, primal)


def sample(n, rng):
    p = tuple(rng.sample(range(n), n))
    flip = [False] * n
    for c in cycles(p):
        for i in c:
            flip[i] = rng.choice((False, True)) if i == c[0] else flip[c[0]]
    a, b = names(n, flip)
    t = [b[i] for i in inv(p)]
    for c in cycles(p):
        seg = [a[i] for i in (reversed(c) if flip[c[0]] else c)]
        l = rng.randrange(len(t) + 1)
        t[l:l] = seg
    l = rng.randrange(len(t))
    return p, flip, tuple(t[l:] + t[:l])


def main():
    rng = Random(5192)
    stats = Counter()
    for n in range(1, 11):
        for _ in range(30):
            check(*sample(n, rng), stats)
        p = tuple(range(n))
        flip = [False] * n
        for _ in range(4):
            ix = rng.sample(range(n), n)
            cyc = [2 * i for i in ix]
            t = perm([cyc] + [[2 * i + 1] for i in range(n)])
            check(p, flip, t, stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
