"""Independent raw six-return check for the twisted three-letter cube."""

from collections import Counter
from itertools import permutations, product
from random import Random


def mul(*perms):
    p = perms[-1]
    for q in reversed(perms[:-1]):
        p = tuple(q[i] for i in p)
    return p


def inv(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def orbits(*perms):
    out = []
    left = set(range(len(perms[0])))
    while left:
        v = min(left)
        left.remove(v)
        nodes = [v]
        for u in nodes:
            for p in perms:
                if p[u] in left:
                    nodes.append(p[u])
                    left.remove(p[u])
        out.append(nodes)
    return out


def c(p):
    return len(orbits(p))


def build(h, Z):
    m = len(h)
    n = 2 * m
    A = mul(Z, inv(h), inv(h))
    S = tuple([j + m for j in inv(h)] + list(h))
    Q = tuple(list(Z) + [j + m for j in A])
    th = tuple((i + m) % n for i in range(n))
    D = mul(Q, th, S)
    assert mul(D, th) == mul(th, D)
    assert len(orbits(S, Q)) == 1 and c(S) + c(Q) + c(mul(inv(Q), S)) == n + 2

    J = tuple((w + n) % (2 * n) for w in range(2 * n))
    eta = tuple(th[w % n] + (w // n) * n for w in range(2 * n))
    p = tuple(list(S) + [j + n for j in inv(Q)])
    assert c(p) + c(mul(J, p)) == n + 2 and len(orbits(J, p)) == 1
    H = mul(J, eta)
    K = mul(p, eta, inv(p))
    assert mul(H, K) == mul(K, H)
    assert all(len(a) == 4 for a in orbits(H, K))

    l = tuple((w % n) // m for w in range(2 * n))
    F = tuple(J[w] if l[w] else w for w in range(2 * n))
    q = mul(F, p)
    I = range(4 * n)
    W = tuple(i ^ 1 for i in I)
    M = tuple(2 * eta[i // 2] + (i % 2) for i in I)
    P = tuple(
        j for w in range(2 * n) for j in (2 * J[w] + l[w], 2 * q[w] + 1 - l[q[w]])
    )
    V = mul(W, P)
    E = mul(P, M, inv(P))
    assert len(orbits(P, V)) == 1 and c(P) + c(V) + c(W) == 4 * n + 2
    assert c(mul(M, E, W)) == 3 * n and len(orbits(W, M, E)) == m

    L = tuple((i + 4 * n) % (8 * n) for i in range(8 * n))
    N = tuple([4 * n + j for j in M] + list(M))
    C = tuple(list(P) + [4 * n + j for j in inv(V)])
    d1 = mul(inv(L), N)
    d2 = mul(inv(L), C)
    d3 = mul(inv(N), C)
    assert (c(d1), c(d2), c(d3)) == (4 * n, 2 * n, 3 * n)
    assert len(orbits(d1, d2)) == m and len(orbits(L, N, C)) == 1
    # Recover h via the actual named high/low, j and a/b tags.
    Pr = C[: 4 * n]
    Vr = inv(tuple(L[C[L[i]]] for i in I))
    assert mul(Vr, inv(Pr)) == W
    er = tuple(L[N[2 * w]] // 2 for w in range(2 * n))
    jr = tuple(Pr[2 * w] // 2 for w in range(2 * n))
    lr = tuple(Pr[2 * w] % 2 for w in range(2 * n))
    qr = tuple(Pr[2 * w + 1] // 2 for w in range(2 * n))
    pp = tuple(jr[j] if lr[j] else j for j in qr)
    assert tuple(pp[er[j]] for j in range(n) if not lr[j]) == h
    return (tuple(range(8 * n)), L, N, C)


def reverse(word):
    return tuple(-x for x in reversed(word))


def reduce_word(word):
    s = []
    for x in word:
        if not x:
            continue
        if s and s[-1] == -x:
            s.pop()
        else:
            s.append(x)
    while len(s) > 1 and s[0] == -s[-1]:
        s = s[1:-1]
    return tuple(s)


def simplify(words):
    words = [w for w in map(reduce_word, words) if w]
    while True:
        chosen = None
        for i, w in enumerate(words):
            for j, t in enumerate(w):
                if w.count(t) + w.count(-t) == 1:
                    chosen = i, j, t
                    break
            if chosen:
                break
        if not chosen:
            return words
        i, j, t = chosen
        w = words.pop(i)
        pos = reverse(w[j + 1 :] + w[:j])
        neg = reverse(pos)
        words = [
            reduce_word(
                y for x in word for y in (pos if x == t else neg if x == -t else (x,))
            )
            for word in words
        ]
        words = [w for w in words if w]


def raw(perms):
    """Words on 4-colour darts after an actual tree on both shores."""
    d = len(perms[0])
    parent = list(range(2 * d))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    labels = [[0] * d for _ in perms]
    g = 0
    for k in (1, 2, 3, 0):
        for i, j in enumerate(perms[k]):
            a, b = root(i), root(d + j)
            if a == b:
                g += 1
                labels[k][i] = g
            else:
                parent[b] = a
    assert g == 2 * d + 1
    words = []
    for i, p in enumerate(perms):
        for j in range(i):
            s = mul(inv(perms[j]), p)
            for row in orbits(s):
                words.append(
                    tuple(v for t in row for v in (labels[i][t], -labels[j][s[t]]))
                )
    return g, words


def small(h, Z):
    return len(h), [(i + 1, h[i] + 1, h[h[i]] + 1, -Z[i] - 1) for i in range(len(h))]


def rank2(g, words):
    pivots = {}
    for word in words:
        r = 0
        for x in word:
            if not x:
                continue
            r ^= 1 << (abs(x) - 1)
        while r:
            i = r.bit_length()
            if i in pivots:
                r ^= pivots[i]
            else:
                pivots[i] = r
                break
    return g - len(pivots)


def homs(g, words):
    """Count maps to S3, keeping any entirely unused free generators."""
    x = simplify(words)
    ids = sorted({abs(i) for w in x for i in w})
    used = {a: j + 1 for j, a in enumerate(ids)}
    x = [tuple(used[abs(a)] * (1 if a > 0 else -1) for a in w) for w in x]
    free = rank2(g, words) - rank2(len(ids), x)
    group = list(permutations(range(3)))
    one = group[0]
    assert len(ids) <= 6
    count = 0
    for images in product(group, repeat=len(ids)):
        lookup = [one] + list(images) + [inv(u) for u in reversed(images)]
        if all(mul(*(lookup[i] for i in w)) == one for w in x):
            count += 1
    return 6**free * count, x, free


def checks():
    seen = Counter()
    rng = Random(454)
    for m in range(1, 9):
        names = tuple(range(m))

        def cases(m=m, names=names):
            if m <= 4:
                yield from product(permutations(names), repeat=2)
            else:
                for _ in range(500):
                    yield tuple(rng.sample(names, m)), tuple(rng.sample(names, m))

        for h, Z in cases():
            Y = mul(h, h, h, inv(Z), inv(h))
            assert mul(Y, h, Z) == mul(h, h, h)
            if c(Y) + c(Z) + c(mul(inv(Y), Z)) != m + 2 or len(orbits(Y, Z)) != 1:
                continue
            seen[m, "pairs"] += 1
            perms = build(h, Z)
            if m > 5:
                continue
            g, r = raw(perms)
            t, w = small(h, Z)
            assert rank2(g, r) == rank2(t, w)
            seen[m, "raw"] += 1
            if m <= 4 or seen[m, "raw"] <= 12:
                a, red, f = homs(g, r)
                b, _, _ = homs(t, w)
                assert a == b, (h, Z, a, b)
                seen[m, "S3"] += 1
                if (
                    not f
                    and red
                    and len({abs(i) for x in red for i in x}) == 1
                    and min(map(len, red)) == 2
                ):
                    seen[m, "C2"] += 1
    print(sorted(seen.items()))


if __name__ == "__main__":
    checks()
