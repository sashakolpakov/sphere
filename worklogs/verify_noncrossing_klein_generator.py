"""Check the eleven squares, noncommutative substitutions and tree computations."""

from random import Random

from verify_five_directed_returns import parts
from verify_half_turn_two_matchings import nc
from verify_imprimitive_klein_registrations import lift
from verify_uniform_eight_cycle import (
    cycles,
    inv,
    inverse,
    mul,
    perm,
    reduce_word,
    transitive,
)

TURN = (
    (2, 42, 39, 38, 36, 26, 24),
    (0, 30, 27),
    (6, 3, 25, 28),
    (1, 4, 34, 31),
    (10, 7, 29, 32),
    (5, 8, 35),
    (9, 12, 33),
    (14, 11, 13, 16),
    (18, 15, 17, 20),
    (22, 19, 41),
    (23, 43),
    (21, 37, 40),
)
A = tuple(i ^ 1 for i in range(44))
Z = tuple(i ^ 2 for i in range(44))
H = perm(44, *TURN)
W = [-1, -2, -1, -2, -1, -2, 1, 1, 1, 3, -1, 3]
LISTS = ((0, 2, 4, 6, 7, 8, 10), (12, 1, 3, 5), (13, 11, 9))


def check_base():
    assert cycles(H) == cycles(mul(H, A)) == cycles(mul(H, Z)) == 12
    assert transitive(H, A) and transitive(H, Z)
    assert transitive(H, perm(44, *((i, i + 2) for i in range(1, 44, 4))))
    left = {i: v for v, turn in enumerate(TURN) for i in turn}
    start = 0
    for t, order in enumerate(LISTS, 1):
        for k, pos in enumerate(order):
            if pos >= 12:
                edge = (0, 0)
            else:
                assert abs(W[pos]) == t
                edge = (pos, (pos + 1) % 12)[:: 1 if W[pos] > 0 else -1]
            for i in ([start + 4 * k - 3] if k else []) + (
                [start + 4 * k] if k + 1 < len(order) else []
            ):
                assert (left[i], left[Z[i]]) == edge
        start += 4 * (len(order) - 1)
    assert start == 44
    j = mul(H, Z)
    assert j[24] == 24 and j[36] == 36 and j[38] == 26
    assert W[::-1] == [3, -1, 3, 1, 1, 1] + [-2, -1] * 3


def read(path, sub):
    n = len(sub[1])
    image = []
    labels = []
    for i in range(n):
        t = i
        w = []
        for a in path:
            p = sub[abs(a)]
            old = t
            t = p[t] if a > 0 else inv(p)[t]
            if abs(a) == 1:
                w.append(1 + old if a > 0 else -1 - t)
        image.append(t)
        labels.append(reduce_word(w))
    return tuple(image), labels


def check_word(n, sub):
    m, f, t = sub[1], sub[2], sub[3]
    left, x = read([1, 1, 1, 3, -1, 3], sub)
    right, y = read([2, 1] * 3, sub)
    assert left == right == perm(len(m))
    out, labels = read(W, sub)
    assert out == left
    assert labels == [reduce_word(inverse(b) + a) for a, b in zip(x, y, strict=True)]
    q = mul(m, f)
    for i in range(n):
        if m[i] != i:
            assert x[i] == [i + 1, m[i] + 1]
            assert y[i] == [m[q[i]] + 1, m[q[q[i]]] + 1, m[i] + 1]
        else:
            a = t[i]
            assert a >= n and x[a] == [a + 1] * 3 + [-1 - i] and y[a] == [a + 1] * 3
            assert x[i] == [i + 1] * 3 + [-1 - a]
    while any(labels):
        single = {abs(row[0]) for row in labels if len(row) == 1}
        assert single
        labels = [
            reduce_word([u for u in row if abs(u) not in single]) for row in labels
        ]


def check_lifts(sub):
    m0, f, t = sub[1], sub[2], sub[3]
    n = len(m0)
    one = perm(n)
    g = [one]
    for x in W:
        g.append(mul(g[-1], inv(sub[x]) if x > 0 else sub[-x]))
    assert g.pop() == one
    v = {s: i for i, part in enumerate(TURN) for s in part}
    zz = [one] * 44
    zz[24], zz[26], zz[36], zz[38] = f, inv(f), t, inv(t)
    hh = [one] * 44
    hh[24] = mul(t, f)
    for j in range(0, 44, 4):
        assert mul(inv(g[v[j + 2]]), zz[j], g[v[j]]) == mul(
            inv(g[v[j + 3]]), zz[j + 1], g[v[j + 1]]
        )
    h = lift(H, hh)
    z = lift(Z, zz)
    a = lift(A, [one] * 44)
    shift = lift(perm(44), [g[v[i]] for i in range(44)])
    assert cycles(h) == cycles(mul(h, a)) == cycles(mul(h, z)) == 11 * n + 1
    assert transitive(h, a) and transitive(h, z)
    r = mul(inv(shift), z, shift)
    assert mul(a, r) == mul(r, a) and mul(h, shift) == mul(shift, h)


def augment(m0):
    q = len(m0)
    f0 = perm(q, list(range(q)))
    old = parts(mul(m0, f0))
    assert len(old) == 1 + q - cycles(m0)
    n = 3 * q
    m = 4 * q + 2
    f = perm(m, [s for i in range(q) for s in (i, q + 2 * i, q + 2 * i + 1)])
    pairs = [(i, j) for i, j in enumerate(m0) if i < j]
    for line in old:
        d = len(line)
        for t in range(1, d):
            j = (t + 1) // 2
            a = q + 2 * line[j - 1] + (t % 2 == 0)
            b = q + 2 * line[d - j - (t % 2 == 0)] + (t % 2 == 0)
            pairs.append((a, b))
    x = perm(m, *pairs)
    assert x[:q] == m0
    assert len(pairs) == q - 1
    assert all(len(c) == (3 if c[0] < n else 1) for c in parts(mul(x, f)))
    leaves = [i for i in range(n) if x[i] == i]
    assert len(leaves) == q + 2
    t = perm(m, *zip(leaves, range(n, m), strict=True))
    assert cycles(mul(t, f)) == 1 and cycles(t) + cycles(f) == m + 1
    return n, {1: x, 2: f, 3: t}


def main():
    check_base()
    rng = Random(174)
    for q in (1, 2, 3, 4, 7, 9, 16, 31):
        for e in (0, q // 2, rng.randrange(q // 2 + 1)):
            m0 = perm(q, *nc(sorted(rng.sample(range(q), 2 * e)), rng))
            n, sub = augment(m0)
            check_word(n, sub)
            check_lifts(sub)
    print(
        "Eleven-square base, moving return, free labels and matching construction verified."
    )


if __name__ == "__main__":
    main()
