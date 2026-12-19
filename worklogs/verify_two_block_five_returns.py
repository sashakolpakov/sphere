"""First-return test for two-block actions and the S4 matching specialization."""

from itertools import permutations, product
from math import comb, prod
from random import Random

from verify_five_directed_returns import parts, plane
from verify_nine_k33_returns import cyclic_word, first_words
from verify_two_block_return_endomorphism import order
from verify_uniform_eight_cycle import inv, inverse, mul, perm, transitive


def relations(moves, relators):
    n = len(moves[0])
    back = [inv(g) for g in moves]

    def read(i, word):
        w = []
        for a in word:
            k = abs(a) - 1
            if a < 0:
                i = back[k][i]
            w.append((n * k + i + 1) * (1 if a > 0 else -1))
            if a > 0:
                i = moves[k][i]
        return i, w

    return [
        w
        for word in relators
        for w in first_words(range(n), lambda i, word=word: read(i, word))
    ]


def nullity(moves, words):
    pivots = {}
    for w in words:
        v = 0
        for i in w:
            v ^= 1 << (abs(i) - 1)
        while v:
            h = v.bit_length()
            if h not in pivots:
                pivots[h] = v
                break
            v ^= pivots[h]
    return (len(moves) - 1) * len(moves[0]) + len(parts(*moves)) - len(pivots)


def check(a, b, d, t):
    m = len(t)
    e, f = inv(b), mul(inv(a), b)
    h = mul(inv(d), b)
    u = mul(t, h)
    x = tuple(i + m for i in e) + f
    y = tuple(i + m for i in range(m)) + perm(m)
    z = t + tuple(i + m for i in u)
    assert (inv(mul(f, e)), inv(e), mul(inv(e), inv(mul(inv(t), u)))) == (a, b, d)
    full = (x, y, z)
    raw = relations(full, [(1,), (2,), (3,), (1, -2), (1, 3, -2, -3)])
    small = (e, f, h, t)
    words = relations(small, [(1, 2), (1,), (2,), (1, 3), (2, -3), (4,), (3, 4)])

    # Read e,f as x on respective blocks, h as u tau^-1, tau as t on block zero.
    def expand(q):
        kind, i = divmod(abs(q) - 1, m)
        w = ([i + 1], [m + i + 1], [5 * m + i + 1, -4 * m - h[i] - 1], [4 * m + i + 1])[
            kind
        ]
        return w if q > 0 else inverse(w)

    # Contracting y deletes its two-step words.
    def collapse(w):
        return cyclic_word([i for i in w if not (2 * m < abs(i) <= 4 * m)])

    assert sorted(collapse(w) for w in raw) == sorted(
        [()] * m + [cyclic_word([r for q in w for r in expand(q)]) for w in words]
    )
    assert transitive(*full) == transitive(*small)
    assert nullity(full, raw) == nullity(small, words)
    if not transitive(*full):
        return False
    tree = len(parts(h)) + 1 == len(parts(a, b, d)) + len(parts(t, u))
    table = (a, b, d)
    six = relations(table, [(1,), (2,), (3,), (2, -1), (3, -1), (2, -3)])
    test = tree and plane(t, u) and nullity(table, six) == 0
    assert test == (nullity(full, raw) == 0)
    return test


def s4():
    flags = [
        v
        for v in permutations(range(4))
        if sum(v[i] > v[j] for i in range(4) for j in range(i + 1, 4)) % 2 == 0
    ]

    def p(k):
        g = mul(perm(4, (k, k + 1)), perm(4, (0, 1)))
        return tuple(flags.index(mul(v, g)) for v in flags)

    a, b = p(2), p(1)
    e, f = inv(b), mul(inv(a), b)
    x = tuple(i + 12 for i in e) + f
    y = tuple(range(12, 24)) + perm(12)
    assert order(24, {x, y}) == 24 and transitive(x, y)
    assert all(
        {len(l) for l in parts(g)} == {r} for g, r in ((x, 4), (y, 2), (mul(y, x), 3))
    )


def main():
    s4()
    rng = Random(1251)
    for m in range(1, 4):
        choices = list(permutations(range(m)))
        for a, b, d in product(choices, repeat=3):
            good = sum(check(a, b, d, t) for t in choices)
            if good and transitive(a, b, d):
                sizes = list(map(len, parts(mul(inv(d), b))))
                assert good == prod(comb(2 * j, j) // (j + 1) for j in sizes)
    for m in range(4, 10):
        one = perm(m)
        assert check(one, one, one, perm(m, tuple(range(m))))
        for _ in range(20):
            check(*(tuple(rng.sample(range(m), m)) for _ in range(4)))
    print("Two-block returns, tree test, lifts and regular S4 orbit passed.")


if __name__ == "__main__":
    main()
