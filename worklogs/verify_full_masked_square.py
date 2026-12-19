"""Build the double matching, read it back, and compare its two free choices."""

from itertools import permutations
from math import comb, prod
from random import Random

from verify_masked_successor_inverse import mul
from verify_permuted_square_rows import count, cycles, inverse, orbit_count, switch


def size(p):
    return len(p) - count(p)


def prefix(a, b):
    return size(a) + size(mul(inverse(a), b)) == size(b)


def catalan(p, k=2):
    return prod(comb(k * l, l) // ((k - 1) * l + 1) for l in map(len, cycles(p)))


def shift(p, off):
    return tuple(off + i for i in p)


def identity(n):
    return tuple(range(n))


def build(s, z, d, g, alpha):
    m = len(s)
    n = 2 * m
    ids = identity(n)
    psi = identity(m) + shift(inverse(z), m)
    v = shift(inverse(d), m) + mul(g, d)
    f = s + shift(identity(m), m)
    rho = mul(inverse(f), v)
    lam = shift(s, m) + identity(m)
    p = ids + shift(lam, 2 * n) + shift(ids, n)
    q = shift(ids, 2 * n) + tuple(inverse(psi)) + shift(psi, n)
    t = shift(rho, n) + tuple(alpha) + shift(v, 2 * n)
    t = mul(t, switch(3 * n, [(n + psi[i], 2 * n + i) for i in range(m, n)]))
    F = p + shift(q, 3 * n)
    C = shift(identity(3 * n), 3 * n) + identity(3 * n)
    T = shift(inverse(t), 3 * n) + t
    A = tuple(inverse(F))
    return A, mul(T, A), C


def decode(rows, root):
    a, b, c = rows
    p = inverse(a)
    q = mul(c, p, c)
    t = mul(b, p, c)
    m = len(c) // 12
    n = 2 * m
    D = [None] * n
    pos = q[root]
    for i in range(m):
        D[i] = pos
        pos = p[p[pos]]
        D[m + (i + 1) % m] = pos
        pos = p[p[pos]]
    assert pos == q[root]
    B = [p[i] for i in D]
    A = [inverse(q)[i] for i in D]
    assert len(set(A + B + D)) == 3 * n
    psi = tuple(B.index(q[i]) for i in D)
    V = []
    alpha = []
    for i in range(n):
        x, y = t[D[i]], t[B[psi[i]]]
        if i >= m:
            x, y = y, x
        V.append(D.index(x))
        alpha.append((psi[i], A.index(y)))
    z = tuple(inverse(tuple(j - m for j in psi[m:])))
    d = tuple(inverse(tuple(j - m for j in V[:m])))
    g = mul(tuple(V[m:]), inverse(d))
    return z, d, g, tuple(j for _, j in sorted(alpha))


def check(s, z, d, g, rng):
    m = len(s)
    y = mul(d, d, inverse(z), inverse(d))
    P = identity(m) + shift(mul(inverse(d), g, d), m)
    alpha = tuple(inverse(P))
    rows = build(s, z, d, g, alpha)
    a, b, c = rows
    for i, j in ((a, b), (a, c)):
        assert orbit_count(i, j) == 1
        assert count(i) + count(j) + count(mul(i, inverse(j))) == 12 * m + 2
    good = count(b) + count(c) + count(mul(b, c)) == 12 * m + 2
    assert good == (prefix(y, g) and prefix(g, s))
    rename = tuple(rng.sample(range(12 * m), 12 * m))
    new = [mul(rename, row, inverse(rename)) for row in rows]
    assert decode(new, rename[0]) == (z, d, g, alpha)

    if m <= 3:
        passing = 0
        for trial in permutations(range(2 * m)):
            _, b1, _ = build(s, z, d, g, trial)
            if count(b1) + count(c) + count(mul(b1, c)) == 12 * m + 2:
                passing += 1
        assert passing == good * catalan(y) * catalan(mul(g, inverse(y)))


def main():
    rng = Random(370901)
    for m in (1, 2, 3, 5, 9, 20):
        s = tuple(range(1, m)) + (0,)
        if m <= 5:
            below = [z for z in permutations(range(m)) if prefix(z, s)]
            for y in below:
                total = sum(catalan(mul(g, inverse(y))) for g in below if prefix(y, g))
                assert total == catalan(mul(inverse(y), s), 3)
        else:
            below = [identity(m), s]
        for _ in range(10):
            z = rng.choice(below)
            d = tuple(rng.sample(range(m), m))
            g = rng.choice(below)
            check(s, z, d, g, rng)
            check(s, z, z, s, rng)
    d = (1, 5, 7, 2, 0, 6, 3, 4)
    z = (2, 1, 0, 5, 4, 3, 6, 7)
    s = (1, 2, 3, 4, 5, 6, 7, 0)
    y = mul(d, d, inverse(z), inverse(d))
    assert prefix(y, s) and prefix(z, s)
    check(s, z, d, s, rng)
    print(
        "Verified direct matching rotations, the marked inverse and the Catalan weights."
    )


if __name__ == "__main__":
    main()
