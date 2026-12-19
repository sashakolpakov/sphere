"""Signed three-factor product on the sheets and its W=1 reduction."""

from itertools import pairwise, permutations, product

from verify_five_directed_returns import parts
from verify_four_mark_sheet_actions import full, verify
from verify_interval_crossing_components import crossings, rank
from verify_modular_interval_words import free
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, perm


def orbits(*ps):
    return {tuple(sorted(row)) for row in parts(*ps)}


def check(c, h, D, L, f):
    d = len(c)
    s = mul(c, h)
    u = mul(L, f)
    M = mul(h, inv(u), c, inv(D), u)
    t = mul(D, M)
    W, J, E, B = (
        mul(f, h, inv(f), c),
        mul(f, M, inv(f)),
        mul(inv(L), D),
        mul(inv(c), L, c),
    )
    assert mul(J, E, B) == W
    assert mul(c, B, inv(c), E) == D
    assert mul(inv(f), J, f) == M
    assert verify(c, h, D, L, f) >= 2

    def x(i):
        return 2 * i

    def r(i):
        return 2 * d + 2 * i

    def y(i):
        return x(h[i]) + 1

    def v(i):
        return r(inv(f)[s[i]]) + 1

    p = perm(4 * d, [a for i in full(s) for a in (x(i), r(i), y(i), v(i))])
    q = perm(
        4 * d,
        [
            a
            for i in full(t)
            for a in (x(i), y(inv(h)[M[i]]), r(inv(u)[t[i]]), v(inv(s)[t[i]]))
        ],
    )
    mates = tuple(i ^ 1 for i in range(4 * d))
    U, V = mul(p, mates), mul(q, mates)
    assert cycles(U) == cycles(W)
    assert cycles(V) == cycles(J) + cycles(E) + cycles(B)
    assert orbits(J, E, B) == {
        tuple(sorted(a // 2 for a in row if a < 2 * d and a % 2 == 0))
        for row in parts(U, V)
    }
    for i in range(d):
        row = [x(i), v(inv(h)[i]), y(inv(f)[c[i]]), r(h[inv(f)[c[i]]]), x(W[i])]
        assert all(U[a] == b for a, b in pairwise(row))
        assert V[x(i)] == r(inv(u)[D[i]]) and V[V[x(i)]] == x(E[i])
        assert V[y(i)] == y(inv(h)[M[h[i]]])
        assert V[v(i)] == v(inv(s)[L[s[i]]])
    twice = rank(crossings(p)) + rank(crossings(q)) - 2 * d
    assert twice == 2 * d + 2 - sum(map(cycles, (J, E, B, W)))
    words = []
    for i in range(d):
        a = inv(f)[E[B[i]]]
        j = inv(h)[M[a]]
        row = [-1 - a, 1 + M[a], -1 - f[j], 1 + u[j], -1 - inv(D)[u[a]], 1 + f[a]]
        written = [
            -1 - c[i],
            1 + c[B[i]],
            -1 - B[i],
            1 + E[B[i]],
            -1 - inv(f)[E[B[i]]],
            1 + inv(f)[J[E[B[i]]]],
        ]
        assert row[2:] + row[:2] == written
        words.append(written)
    return words, twice


def projected(a, b):
    variable = {i: k for k, row in enumerate(parts(b), 1) for i in row}
    words = [[variable[i] for i in row] for row in parts(a)]
    return words, len(parts(b))


def special(c, f, F, G, passed):
    d = len(c)
    assert all(2 * cycles(z) == d + 1 for z in (c, f, F, G))
    K, H = mul(c, F, inv(c)), mul(inv(f), G, f)
    E = mul(G, F)
    h = mul(inv(f), inv(c), f)
    L = inv(K)
    D = mul(L, E)
    assert mul(f, h, inv(f), c) == perm(d)
    assert cycles(E) == cycles(mul(c, h)) == cycles(mul(D, inv(H))) == 1
    assert cycles(D) == cycles(mul(E, inv(H))) == (d + 1) // 2
    words, twice = check(c, h, D, L, f)
    assert twice == 0

    def y(i):
        return [1 + inv(f)[i], -1 - i]

    def w(i):
        return [1 + c[i], -1 - i]

    def inverse(v):
        return [-j for j in reversed(v)]

    for i, row in enumerate(words):
        expanded = inverse(y(G[i])) + y(i) + inverse(w(i)) + w(inv(F)[i])
        assert free(expanded) == free(row[3:] + row[:3])
    for a, val in ((f, y), (inv(c), w)):
        for cycle in parts(a):
            assert not free([letter for i in cycle for letter in val(i)])
    total = 0
    for a, b in ((inv(c), F), (f, G)):
        rel, m = projected(a, b)
        total += nullity((perm(m),), rel)
        if passed:
            eliminate(rel, m)
            assert orbits(a, b) == orbits(b, mul(inv(a), b, a))
    assert total == nullity((perm(d),), words + [[1]])
    if passed:
        assert total == 0
        eliminate(words + [[1]], d)
    return len(parts(c, F)), len(parts(f, G))


def commutators():
    for d in (1, 3, 5):
        choices = [w for w in permutations(range(d)) if 2 * cycles(w) == d + 1]
        for c, f in product(choices, repeat=2):
            matrix = [
                sum(
                    (len(set(row) & set(col)) % 2) << j
                    for j, col in enumerate(parts(f))
                )
                for row in parts(c)
            ]
            matched = len(parts(c, f)) == 1 and rank(matrix) == len(matrix)
            assert matched == (cycles(mul(c, inv(f), inv(c), f)) == 1)


def concentrated(m):
    d = 2 * m + 1
    c = perm(d, list(range(m + 1)))
    F = perm(d, list(range(m)) + [m + 1])
    G = perm(d, list(range(m, d)))
    f = perm(d, *[(i, m + 1 + i) for i in range(m)])
    assert special(c, f, F, G, True) == (m, 1)
    assert sorted(map(len, parts(c, F))) == [1] * (m - 1) + [m + 2]
    E = perm(d, list(range(m)) + list(range(m + 2, d)) + [m, m + 1])
    K = perm(d, list(range(1, m + 2)))
    D = perm(d, [0, m + 1], [m - 1] + list(range(m + 2, d)))
    assert mul(G, F) == E and mul(c, F, inv(c)) == K
    assert mul(f, G, f) == c and mul(inv(K), E) == D


def main():
    commutators()
    for m in (2, 3, 5, 9, 19):
        concentrated(m)
    nontrivial = ((0, 2, 1, 3), (1, 0, 3, 2), (1, 3, 2, 0), (2, 1, 0, 3), (3, 0, 2, 1))
    check(*nontrivial)
    f = (5, 4, 3, 2, 1, 0)
    s = perm(6, tuple(range(6)))
    for u in ((0, 2, 3, 5, 1, 4), (2, 4, 1, 3, 5, 0)):
        check(s, perm(6), perm(6), mul(u, inv(f)), f)
    assert special((0, 2, 1), (1, 0, 2), (1, 0, 2), (2, 1, 0), True) == (1, 1)
    assert special(
        (0, 1, 3, 4, 2), (2, 3, 0, 1, 4), (0, 2, 3, 1, 4), (1, 4, 2, 3, 0), True
    ) == (2, 1)
    assert special(
        (0, 2, 1, 4, 3), (2, 1, 3, 0, 4), (1, 4, 2, 3, 0), (0, 1, 3, 4, 2), True
    ) == (1, 2)
    assert special(
        (0, 1, 3, 4, 2), (3, 4, 2, 0, 1), (0, 1, 3, 4, 2), (1, 2, 0, 3, 4), False
    ) == (3, 1)
    print(
        "Three-factor rows, rotations and connected and disconnected residual words passed."
    )


if __name__ == "__main__":
    main()
