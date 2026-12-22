"""Check the free letters, shortening and reconstruction from two orders."""

from collections import Counter
from random import Random

from verify_three_letter_square_root import c, inv, mul, orbits, rank2, reduce_word


def prism12(p, k=0):
    d = len(p)
    I = tuple(range(d))
    Y = (4, 5, 6, 7, 0, 1, 2, 3, 10, 11, 8, 9)
    if k == 0:
        Z = (8, 9, 11, 10, 3, 5, 1, 7, 6, 0, 4, 2)
        a, b, e, f = 1, 0, 0, 0
    elif k == 7:
        Z = (8, 11, 9, 10, 4, 2, 1, 7, 3, 5, 6, 0)
        a, b, e, f = 1, 1, 1, 0
    X = [a, b, -b, -a]
    J = [e, f, f - b, e - a] + [(-X[i] if i < 4 else 0) for i in Z[4:]]
    M = (3, 2, 1, 0, 5, 4, 7, 6, 9, 8, 11, 10)
    y = tuple(d * j + i for j in Y for i in I)
    z = tuple(d * j + (i + v) % d for j, v in zip(Z, J) for i in I)
    m = tuple(
        d * M[t] + ((i + X[t]) % d if t < 4 else (p if not t % 2 else inv(p))[i])
        for t in range(12)
        for i in I
    )
    s = mul(m, z)
    assert (
        mul(s, s) == mul(y, s, z)
        and c(z) + c(mul(z, y)) == 6 * d + 2
        and len(orbits(y, z)) == 1
    )
    labels = [
        0 if t < 4 else i + 1 if not t % 2 else -inv(p)[i] - 1
        for t in range(12)
        for i in I
    ]
    assert all(
        not reduce_word((labels[z[i]], labels[z[s[i]]], -labels[z[z[i]]]))
        for i in range(12 * d)
    )
    return y, z, m, s, labels


def test(p, b, k=0):
    y, z, m, _, labels = prism12(p, k)
    n = len(y)
    assert (
        c(b) == n // 2 + 1
        and c(mul(b, y)) == 1
        and c(mul(inv(b), z, y)) + c(b) == n + c(mul(z, y))
    )
    return [[labels[i] for i in w] for w in orbits(mul(b, m))]


def select_prefix(Y, F, rng):
    n = len(Y)
    w = orbits(F)
    edges = []
    for block in w:
        t = rng.choice(block)
        edges.extend((t, u) for u in block if u != t)
        edges.extend(zip(block, block[1:] + block[:1], strict=True))
    rng.shuffle(edges)
    h = [min(j, x) for j, x in enumerate(Y)]
    G = list(range(n))
    for i, j in edges:
        a, b = h[i], h[j]
        if a == b:
            continue
        y, z = G[i], G[j]
        G = [y if p == z else p for p in G]
        h = [a if p == b else p for p in h]
    out = list(range(n))
    for l in w:
        for s in {G[i] for i in l}:
            u = [i for i in l if G[i] == s]
            for i, j in zip(u, u[1:] + u[:1]):
                out[i] = j
    return tuple(out)


def ret(P, sub):
    ids = {v: i for i, v in enumerate(sub)}
    a = []
    for i in sub:
        j = P[i]
        while j not in ids:
            j = P[j]
        a.append(ids[j])
    return tuple(a)


def cyclic(w):
    t = list(reduce_word(w))
    while t and t[0] == -t[-1]:
        t = t[1:-1]
    return min(tuple(t[i:] + t[:i]) for i in range(len(t))) if t else ()


def check_reduction(p, B, k, stats):
    d = len(p)
    Y, Z, m, _, labels = prism12(p, k)
    words = test(p, B, k)
    original = sorted(filter(bool, (cyclic(w) for w in words)))
    keep = [0, 3, 4, 6, 7, 8, 9, 10] if k == 7 else [0, 3, 6, 7, 10, 11]
    sites = [i * d + j for i in keep for j in range(d)]
    l = list(labels)
    moves = list(m)
    if k == 7:
        for i in range(d):
            for u in [4, 10]:
                j = u * d + i
                l[j] = 0
                moves[j] = (14 - u) * d + i if B[5 * d + p[i]] == 11 * d + p[i] else j

    def shortened(w):
        return cyclic([l[sites[i]] for i in w])

    reduced = sorted(
        filter(bool, (shortened(w) for w in orbits(ret(mul(B, tuple(moves)), sites))))
    )
    assert original == reduced
    stats["word reductions"] += 1
    if k or rank2(d, [[abs(x) for x in w if x] for w in words]):
        return
    F = mul(Z, Y)
    G = mul(F, m)
    V = mul(B, inv(F))
    J = inv(p)
    order = [
        x
        for j in range(d - 1, -1, -1)
        for x in [
            11 * d + j,
            6 * d + J[j],
            10 * d + (j - 1) % d,
            (p[j - 1] - 1) % d,
            7 * d + p[j - 1],
        ]
    ]
    assert all(G[x] == y for x, y in zip(order, order[1:] + order[:1], strict=True))
    a = ret(V, [i for i in sites if i // d != 3])
    b = ret(V, order)
    assert c(b) + c(mul(b, tuple(range(1, len(b))) + (0,))) == len(b) + 1
    ids = [i for i in sites if i // d != 3]
    where = {x: j for j, x in enumerate(ids)}
    loc = {x: j for j, x in enumerate(order)}
    moves = {where[x]: loc[x] for x in ids if x // d in [10, 11]}
    task = list(moves)
    pi = {}
    for x in task:
        y = moves[x]
        u, i = divmod(ids[x], d)
        j = d - 1 - y // 5
        force = [(a[x], b[y])]
        if u in [0, 6, 7]:
            h = i if u == 6 else (j - 1) % d
            v = j if u == 6 else (i + int(u == 0)) % d
            pi[h] = v
            force.extend(
                [
                    (where[6 * d + h], 5 * (d - 1 - v) + 1),
                    (where[(v - 1) % d], 5 * (d - 1 - (h + 1) % d) + 3),
                    (where[7 * d + v], 5 * (d - 1 - (h + 1) % d) + 4),
                ]
            )
        for i0, j0 in force:
            if i0 not in moves:
                task.append(i0)
                moves[i0] = j0
            assert moves[i0] == j0
    assert tuple(pi[i] for i in range(d)) == p
    stats["order inverses"] += 1


def main():
    rng = Random(79831)
    stats = Counter()
    for d in range(1, 11):
        for k in (0, 7):
            for _ in range(65):
                p = tuple(rng.sample(range(d), d))
                y, z, *_ = prism12(p, k)
                b = select_prefix(y, mul(z, y), rng)
                check_reduction(p, b, k, stats)
    assert stats["order inverses"]
    print(dict(stats))


if __name__ == "__main__":
    main()
