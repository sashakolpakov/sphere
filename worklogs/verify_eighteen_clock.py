"""From the repo root:
PYTHONPATH=worklogs uv run --offline --no-project --with regina python3 -B worklogs/verify_eighteen_clock.py
"""

from math import isqrt
from random import Random

from verify_ternary_clock import (
    back,
    pad,
    stretch,
    symbols,
    validate,
    word,
)
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs, plane

B = cyc(
    18, (0, 9), (1, 4), (2, 6), (3, 7), (5, 8), (10, 13), (11, 15), (12, 16), (14, 17)
)
T = cyc(18, tuple(range(18)))
Z0 = mul(B, T)
Y0 = mul(T, B, inv(T))
ZPARTS = orbs(Z0)
L = (0, 0, 0, 1, 0, 2, 0, -1, -2, 0, 0, 0, 3, 0, 4, 0, -3, -4)


def check_words():
    assert ZPARTS == [
        (0, 4, 8),
        (1, 6, 3),
        (2, 7, 5),
        (9, 13, 17),
        (10, 15, 12),
        (11, 16, 14),
    ]
    assert [L[B[i]] for i in range(18)] == [-x for x in L]
    assert o(Z0, tuple(j if L[i] == 0 else i for i, j in enumerate(B))) == 1
    assert tuple(L[Z0[i]] for i in range(18) if L[Z0[i]]) == (
        -1,
        -2,
        1,
        2,
        -3,
        -4,
        3,
        4,
    )
    words = []
    W = mul(T, T, T, Z0)
    for C in orbs(W):
        w = []
        for i in C:
            j = i
            for a in (inv(Z0), Z0, Z0):
                j = a[j]
                if L[j]:
                    w.append(L[j])
                j = B[j]
            assert j == W[i]
        words.append(tuple(w))
    assert words == [
        (-2, 1, 1, 2, -1, -1, 4, 1, 2, -4, 3, 3, 4, -3, -3, 2, 3, 4),
        (-1, -2),
        (-2,),
        (-3, -4),
        (-4,),
    ]
    assert orbs(mul(Y0, Z0)) == [
        (0, 8, 15, 16, 11, 12, 1, 9, 17, 6, 7, 2, 3, 10),
        (4,),
        (5,),
        (13,),
        (14,),
    ]
    # Only the pairing i~i+9 is possible as a nontrivial system of blocks.
    assert [
        q for q in (2, 3, 6, 9) if all(B[i] % q == B[i % q] % q for i in range(18))
    ] == [9]


def signed_order(pair, neg):
    # Store one sign mask above each permutation of the eighteen blocks.
    # Left multiplication adds the incoming mask pulled back by the old permutation.
    signatures = {}
    queue = [bytes(range(18))]
    signatures[queue[0]] = 0
    gens = [
        (bytes(p) + bytes(256 - 18), tuple(i for i in range(18) if r >> i & 1))
        for p, r in ((pair, neg), (Z0, 0))
    ]
    pivots = {}
    for a in queue:
        s = signatures[a]
        for g, I in gens:
            b = a.translate(g)
            u = s
            for i in I:
                u ^= 1 << a.index(i)
            if b not in signatures:
                signatures[b] = u
                queue.append(b)
            else:
                diff = u ^ signatures[b]
                while diff:
                    l = diff.bit_length()
                    if l in pivots:
                        diff ^= pivots[l]
                    else:
                        pivots[l] = diff
                        break
    return len(queue), len(pivots)


def check_signs():
    ns = (1 << 5) + (1 << 8)
    ny = 0
    for i in range(18):
        j = i
        s = 0
        for z in [inv(Z0), Z0, tuple(range(18))]:
            s ^= (ns >> j) & 1
            j = z[B[j]]
        assert j == Y0[i]
        ny += s << i
    assert signed_order(B, ns) == signed_order(Y0, ny) == (258048, 8)


def lift(X, K):
    d = len(X)
    Y, Z = mul(K, X, inv(K)), mul(X, K)
    e = tuple(range(d))
    labels = [e, K, inv(Z), e, e, e, e, e, Z, inv(K)]
    b = tuple(d * B[i] + j for i in range(18) for j in labels[L[i]])
    z = tuple(d * Z0[i] + j for i in range(18) for j in e)
    y = mul(b, z, b, inv(z), b)
    t = mul(b, z)
    assert c(t) == c(mul(X, Y))
    assert c(mul(y, z)) == 2 * d + c(Y) + c(Z) + c(mul(Y, inv(Z)))
    if plane(Y, Z):
        assert plane(y, z)
    A = mul(K, K)
    gauges = [None] * 18
    for C, g in zip(ZPARTS, (A, A, e, mul(A, Z), A, A), strict=True):
        for i in C:
            gauges[i] = g
    perm = tuple(d * i + j for i in range(18) for j in gauges[i])
    loc = {4: Y, 8: inv(Y), 2: Z, 5: inv(Z)}
    assert mul(perm, z, inv(perm)) == z
    assert mul(perm, y, inv(perm)) == tuple(
        d * Y0[i] + j for i in range(18) for j in loc.get(i, e)
    )
    assert tuple(j - 7 * d for j in mul(perm, b, inv(perm))[3 * d : 4 * d]) == inv(K)


def make_marker(X, K):
    # One stretch to make a private two-cycle, then pad.
    n = len(X)
    x, k, _ = stretch(X, K, [(0, X[0])])
    x, k = pad(x, k, [n])
    b = len(x) - 3
    m = len(x)
    u, v = m, m + 1
    xp = x + (u, v)
    kp = list(k) + [v, k[b]]
    kp[b] = u
    kp = tuple(kp)
    a = symbols(x) + [(), ()]
    validate(x, k, xp, kp, a)
    assert back(kp, m) == k
    for i, j in enumerate(x):
        if i != j:
            assert word(x, k, i, a) == word(xp, kp, i, a)
    x, k = xp, kp
    # Operation 4 at all singletons except b.
    a = symbols(x)
    xp, kp = list(x), list(k)
    for h, j in enumerate(x):
        if h != j or h == b:
            continue
        r = [h] + list(range(len(xp), len(xp) + 13))
        xp.extend([None] * 13)
        kp.extend(r[2:] + [k[h]])
        kp[h] = r[1]
        a.extend([a[k[h]], tuple(-v for v in reversed(a[k[h]]))] + [()] * 11)
        for l, q in [(0, 13), (1, 2), (3, 12), (4, 7), (5, 9), (6, 10), (8, 11)]:
            xp[r[l]], xp[r[q]] = r[q], r[l]
    xp, kp = tuple(xp), tuple(kp)
    validate(x, k, xp, kp, a)
    assert back(kp, len(k)) == k and back(xp, len(x)) == x
    for i, j in enumerate(xp):
        if i != j:
            assert word(xp, kp, i, a) == (word(x, k, i, a) if i < len(x) else ())
    assert len(xp) == n + 51 and xp[b] == b
    return xp, kp


def drop_one(x, k):
    a = symbols(x)
    i = next(i for i in range(len(x)) if k[i] == x[i])
    j = k[i]
    xp = list(x) + [None] * 8
    kp = list(k)
    r = [i] + list(range(len(x), len(x) + 8)) + [j]
    kp.extend(r[2:])
    kp[i] = r[1]
    a.extend((a[j], (), (), a[i], a[j], (), (), a[i]))
    for l, q in [(1, 4), (2, 6), (3, 7), (5, 8)]:
        xp[r[l]], xp[r[q]] = r[q], r[l]
    xp, kp = tuple(xp), tuple(kp)
    validate(x, k, xp, kp, a)
    assert back(kp, len(k)) == k and back(xp, len(x)) == x
    for i, j in enumerate(xp):
        if i != j:
            assert word(xp, kp, i, a) == (word(x, k, i, a) if i < len(x) else ())
    return xp, kp


def splices(x, k):
    y = mul(k, x, inv(k))
    co = orbs(x, y)
    p = {i: C[0] for C in co for i in C}

    def root(i):
        while p[i] != i:
            p[i] = p[p[i]]
            i = p[i]
        return i

    links = []
    for i, j in enumerate(x):
        if i < j and root(i) != root(k[i]):
            p[root(i)] = root(k[i])
            links.append((i, j))
    assert len(links) == len(co) - 1
    x, k, _ = stretch(x, k, links)
    assert c(mul(x, k, x, inv(k))) == 1
    return x, k


def safe(x, k, target=None):
    y = mul(k, x, inv(k))
    n = len(x)
    h = next(i for i, j in enumerate(x) if i == j)
    path = [h]
    for j in range(n - 1):
        path.append((x if j % 2 else y)[path[-1]])
    assert len(set(path)) == n and path[-1] == k[h]
    pos = inv(path)
    if target is not None:
        i, j = target
        return (pos[i] - pos[j]) == (pos[k[i]] - pos[k[j]])
    i = next(i for i in path[1::2] if pos[k[i]] % 2 == 0)
    return i, x[i]


def repeat(x, k, r):
    if not r:
        return x, k
    i, j = safe(x, k)
    oldn = len(x)
    x0, k0 = x, k
    for _ in range(r):
        assert safe(x, k, (i, j))
        x, k, _ = stretch(x, k, [(i, j)])
        j = x[i]
    assert c(mul(x, k, x, inv(k))) == 1
    assert back(k, oldn) == k0
    q = i
    for _ in range(3 * r):
        q = k[q]
    assert x[q] == x0[i]
    return x, k


def main():
    check_words()
    check_signs()
    print("base words, block systems, both signed images")
    rng = Random(83)
    for n in range(6, 91, 6):
        for _ in range(3):
            a = rng.sample(range(n), n)
            x = cyc(n, *zip(a[::2], a[1::2]))
            z = cyc(n, *[a[i : i + 3] for i in range(0, n, 3)])
            lift(x, mul(x, z))
    print("45 arbitrary matching fibres")
    d = 283
    assert d % 4 == 3 and all(d % i for i in range(2, isqrt(d) + 1))
    for base in [((3, 4, 5, 0, 1, 2), (1, 2, 3, 4, 5, 0)), (B, T)]:
        x, k = make_marker(*base)
        for _ in range(3):
            xp, kp = splices(x, k)
            r = 10 if (d - len(xp)) % 6 else (d - len(xp)) // 6
            xp, kp = repeat(xp, kp, r)
            assert c(kp) == 1
            z = mul(xp, kp)
            assert sorted(len(C) for C in orbs(z) if len(C) > 3) == [5]
            lift(xp, kp)
            print("size", len(base[0]), "extended", len(xp))
            x, k = drop_one(x, k)


if __name__ == "__main__":
    main()
