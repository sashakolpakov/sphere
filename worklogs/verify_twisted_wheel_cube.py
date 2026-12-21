"""Test the two involutions of the wheel and both forms of the twisted cube."""

from itertools import permutations, product
from random import Random

from verify_positive_tree_branch_extension import cyclic_word, invert_word
from verify_residue_complements import clock, cycles, inv, mul, prefix
from verify_three_active_roles import ids


def wheel(z, x, w):
    k = 8 * len(z)
    s = list(range(k))
    q = list(range(k))

    def pair(p, i, j):
        i, j = i % k, j % k
        assert i != j and p[i] == i and p[j] == j
        p[i], p[j] = j, i

    for i in range(len(z)):
        r = 8 * i
        pair(q, r + 1, 8 * z[i])
        pair(q, r + 2, r + 3)
        pair(q, r + 4, r + 7)
        pair(q, r + 5, r + 6)
        pair(s, r, 8 * x[i] - 2)
        pair(s, r - 1, 8 * w[i] - 5)
    s = tuple(s)
    return s, mul(s, q, s)


def inverse_wheel(s, tau):
    q = mul(s, tau, s)
    z = tuple(q[i + 1] // 8 for i in range(0, len(q), 8))
    x = tuple(((s[i] + 2) % len(s)) // 8 for i in range(0, len(s), 8))
    w = tuple(((s[i - 1] + 5) % len(s)) // 8 for i in range(0, len(s), 8))
    return z, x, w


def rotations(s, tau):
    k = len(s)
    c = clock(k)
    a = c + tuple(range(2 * k, 4 * k)) + tuple(range(k, 2 * k))
    b = (
        tuple(3 * k + i for i in c)
        + tuple(k + i for i in c)
        + tuple(range(k))
        + tuple(2 * k + i for i in inv(c))
    )
    match = (
        tuple(2 * k + i for i in s)
        + tuple(3 * k + i for i in tau)
        + s
        + tuple(k + i for i in tau)
    )
    return a, b, match


def planar(a, b):
    assert len(set(ids(a, b))) == 1
    return sum(len(cycles(p)) for p in (a, b, mul(inv(a), b))) == len(a) + 2


def check(z, x, w):
    n = len(w)
    t = clock(n)
    d = mul(w, w, inv(x))
    f = mul(w, x, inv(z), inv(x))
    s, tau = wheel(z, x, w)
    k = len(s)
    c = clock(k)
    assert all(i != tau[i] for i in range(k))
    assert inverse_wheel(s, tau) == (z, x, w)
    B = mul(inv(c), tau, c)
    q = mul(s, tau, s)
    p = mul(B, s, B)
    assert prefix(q, c) == prefix(z, t)
    assert prefix(p, c) == (prefix(d, f) and prefix(f, t))
    for i in range(n):
        assert p[8 * i - 3] == (8 * f[i] - 7) % k
        assert p[8 * i - 6] == (8 * inv(d)[i] - 4) % k
    a, b, m = rotations(s, tau)
    assert planar(a, b)
    assert planar(a, m) == prefix(q, c)
    assert planar(b, m) == prefix(p, c)
    # Eliminate a at fixed sites and one end of each pair, then the T letters.
    al = [()] * k
    for i in range(n):
        al[8 * i - 1] = (-i - 1,)
        al[8 * i] = (-w[i] - 1, -i - 1)
    for i in range(k):
        if i % 8 in (3, 6):
            al[i] = invert_word(al[s[i]])
    bl = [invert_word(al[c[i]]) + al[tau[c[i]]] for i in range(k)]
    for i in range(k):
        actual = cyclic_word(al[i] + bl[i] + invert_word(bl[s[i]]))
        j = i // 8
        if i % 8 == 0:
            expected = (j + 1, w[j] + 1, x[j] + 1, -w[z[j]] - 1, -z[j] - 1)
            assert actual == cyclic_word(invert_word(expected))
            if d == f:
                assert x[j] == w[z[j]]
                assert cyclic_word(expected) == cyclic_word(
                    (j + 1, w[j] + 1, -z[j] - 1)
                )
        elif i % 8 == 6:
            assert actual == cyclic_word(
                invert_word(al[s[i]] + bl[s[i]] + invert_word(bl[i]))
            )
        else:
            assert not actual


def prove_trivial(z, x, w):
    words = [
        (i + 1, w[i] + 1, x[i] + 1, -w[z[i]] - 1, -z[i] - 1) for i in range(len(z))
    ]
    for _ in w:
        words = [cyclic_word(word) for word in words]
        _, i, j = min(
            (len(r), i, j)
            for i, r in enumerate(words)
            for j, g in enumerate(r)
            if sum(abs(h) == abs(g) for h in r) == 1
        )
        r = words.pop(i)
        g = r[j]
        rhs = invert_word(r[j + 1 :] + r[:j])
        substitutions = {g: rhs, -g: invert_word(rhs)}
        words = [
            tuple(s for h in word for s in substitutions.get(h, (h,))) for word in words
        ]
    assert not words


def connected(bits):
    n = 9 * len(bits) + 1
    f, z, w, g, h = (list(range(n)) for _ in range(5))
    for j, bit in enumerate(bits):
        a, b, c = 9 * j, 9 * j + 2, 9 * j + 3
        v = [9 * j + i for i in (4, 5, 6, 7, 8, 1)]
        for i, r in enumerate(v):
            f[r] = v[(3, 2, 1, 4, 0, 5)[i]]
            z[r] = v[(1, 0, 4, 3, 5, 2)[i]]
            w[r] = v[((2, 0, 5, 4, 3, 1), (2, 3, 1, 0, 5, 4))[bit][i]]
        for p in (f, w):
            p[a], p[b], p[c] = b, c, 9 * j + 9
        g[c], g[v[4]] = v[4], c
        h[a], h[v[4]] = v[4], a
    f[-1] = w[-1] = 0
    f, z, w, g = mul(f, g), mul(z, h), tuple(w), tuple(g)
    x = mul(g, w, w)
    assert mul(w, x) == mul(f, x, z)
    assert prefix(g, f) and prefix(f, clock(n)) and prefix(z, clock(n))
    assert len(set(ids(f, z, g))) == 1
    central = max(cycles(f), key=len)
    assert central[0] == 0 and len(central) == 6 * len(bits) + 1
    H = mul(*([f] * (len(central) + 1)))

    def shifted(p, i):
        r = mul(*([H] * i))
        return mul(r, p, inv(r))

    double = mul(g, shifted(g, 6))
    pair = mul(double, shifted(double, 4))
    assert {frozenset(c) for c in cycles(mul(pair, pair)) if len(c) > 1} == {
        frozenset(central[i] for i in (2, 5, 8))
    }
    prove_trivial(z, x, w)
    check(z, x, w)
    return (g, f, z), w


def check_connected():
    for m in (3, 5):
        family = [connected(bits) for bits in product((0, 1), repeat=m)]
        assert len({data for data, _ in family}) == 1
        assert len({w for _, w in family}) == 2**m


def main():
    check_connected()
    for n in (1, 2, 3):
        for args in product(permutations(range(n)), repeat=3):
            check(*args)
    rng = Random(81762)
    for n in (4, 5, 7, 13, 19):
        for _ in range(16):
            z, x, w = (tuple(rng.sample(range(n), n)) for _ in range(3))
            check(z, x, w)
            check(z, mul(w, w), w)
            check(z, mul(w, z), w)
    z = (1, 0, 4, 3, 5, 2)
    f = (3, 2, 1, 4, 0, 5)
    assert len(set(ids(f, z))) == 1
    for w in [(2, 0, 5, 4, 3, 1), (2, 3, 1, 0, 5, 4)]:
        x = mul(w, w)
        assert mul(w, x) == mul(f, x, z)
        assert prefix(f, clock(6)) and prefix(z, clock(6))
        check(z, x, w)
        prove_trivial(z, x, w)
    print(
        "Verified wheel rotations, two prefix tests, inverse, cube words, square specialization and the symmetric family."
    )


if __name__ == "__main__":
    main()
