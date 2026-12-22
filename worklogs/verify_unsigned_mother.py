"""Check the cyclic product reduction on ordinary permutations."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_register_first_return import hom
from verify_registration_blocks import rank
from verify_signed_mother_path import transport
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def check(p, rng, stats):
    n = len(p)
    t = cyc(n, tuple(range(n)))
    h = mul(p, inv(t))
    q = c(mul(h, h, t, t, t))
    z = mul(t, p)
    y = mul(t, t, inv(p), inv(t), inv(t))
    assert mul(t, t) == mul(y, t, z)
    u = z
    v = mul(t, inv(z))
    w = mul(z, inv(y))
    assert c(w) == q
    assert mul(u, v, u) == mul(w, v, u, v)
    assert mul(v, w) == mul(t, t, u, inv(t), inv(t))
    s = (-n - 1,) + tuple(-t[j] - 1 for j in p)
    X, Y, _K, Z = transport(s)
    assert c(Z) == 1 + c(p) + c(z)
    assert c(mul(Y, Z)) == q
    # Every site meets the indicated subset in at most four steps.
    pt = inv(mul(Y, Z))
    found = set()
    first = []
    for i in range(n):
        j = i
        while True:
            assert j not in found
            found.add(j)
            j = pt[j]
            if j < n:
                break
        first.append(j)
    assert len(found) == len(X)
    assert tuple(first) == mul(t, t, p, inv(t), p)
    if n <= 5:
        rows = [(i + 1, inv(t)[i] + 1, -p[i] - 1) for i in range(n)]
        signed = [tuple(x for x in (i, j, i + 1) if x) for i, j in enumerate(s)]
        square = [(i + 1, t[i] + 1, -z[i] - 1) for i in range(n)]
        assert hom(n, rows, {}) == hom(n + 1, signed, {}) == hom(n, square, {})
    if c(u) + c(v) + q != n + 2:
        return
    if rank((1 << i) ^ (1 << t[i]) ^ (1 << z[i]) for i in range(n)) != n:
        return
    assert o(u, w) == o(v, w) == 1
    e = [None] * n
    for j, L in enumerate(orbs(w)):
        for i in L:
            e[i] = 1 << j
    cols = []
    for i in range(n):
        a = i
        A = B = 0
        for f in (u, v, u):
            if f is u:
                A ^= e[a] ^ e[f[a]]
            else:
                B ^= e[a] ^ e[f[a]]
            a = f[a]
        b = i
        for f in (v, u, v):
            if f is u:
                A ^= e[b] ^ e[f[b]]
            else:
                B ^= e[b] ^ e[f[b]]
            b = f[b]
        assert a == w[b] and A == B
        cols.append(A)
    assert rank(cols) == q - 1

    alpha = tuple(rng.sample(range(n), n))
    d = mul(inv(t), inv(t), alpha)
    g = mul(t, alpha)
    vb = mul(inv(alpha), v, alpha)
    wb = mul(inv(alpha), w, alpha)
    assert mul(d, vb, wb) == mul(u, d)
    assert mul(g, vb) == mul(inv(w), u, g)
    cube = mul(g, inv(d))
    assert cube == mul(t, t, t)
    recovered = [None] * n
    for L in orbs(cube):
        i = L[0]
        j = t[i]
        for site in L:
            recovered[site] = j
            j = cube[j]
    assert mul(inv(recovered), u) == p
    stats[c(cube)] += 1


def main():
    stats = Counter()
    rng = Random(153)
    for n in range(3, 7):
        for p in permutations(range(n)):
            check(p, rng, stats)
    for n in (7, 8, 9, 10, 15, 24, 49):
        check(tuple(range(n)), rng, stats)
        for _ in range(25):
            check(tuple(rng.sample(range(n), n)), rng, stats)
    assert stats[1] and stats[3]
    print("Ordinary lists, cyclic closures, binary rank and cube roots", stats)


if __name__ == "__main__":
    main()
