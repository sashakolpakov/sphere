"""Run with PYTHONPATH=worklogs python3 -B worklogs/verify_dihedral_conjugator.py."""

from collections import Counter
from random import Random

from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs
from verify_universal_six_pair_line import (
    bare,
    compose,
    inverse,
    inverse_word,
    reduce_word,
)


def idp(m):
    return tuple(range(m))


def nullity(rows, m):
    pivots = {}
    for row in rows:
        v = 0
        for i in row:
            v ^= 1 << i
        while v:
            a = v.bit_length()
            if a not in pivots:
                pivots[a] = v
                break
            v ^= pivots[a]
    return m - len(pivots)


def positive(P, T, V, W):
    m = len(P)
    U = mul(inv(T), W, W)
    assert mul(P, U, V) == mul(W, U)
    letters, words = [], []
    for i in range(m):
        z, x, y, v, w, h, k, l = range(8 * i, 8 * i + 8)
        words.extend(((z, x, y), (v, w, h), (k, l)))
        letters.extend(
            (
                (z, k),
                (l, w, 8 * inv(V)[i] + 1),
                (v, 8 * inv(W)[i] + 5, 8 * inv(U)[i] + 2),
            )
        )
    A, D = (cyc(8 * m, *rows) for rows in (letters, words))
    assert c(A) == c(D) == 3 * m
    assert o(A, D) == o(U, V, W) <= o(P, T, V)
    q = mul(D, A, inv(D))
    assert o(A, q) == o(P, T, V)
    assert c(mul(A, inv(q))) == c(V) + c(mul(inv(P), V)) + c(mul(P, inv(T))) + c(T)
    lifted = nullity(((i, W[i], U[i], V[i], W[V[i]]) for i in range(m)), m)
    letter = {i: u for u, row in enumerate(orbs(A)) for i in row}
    assert lifted == nullity(([letter[i] for i in row] for row in orbs(D)), 3 * m)
    zs = tuple((i + 1,) for i in range(m))
    lift = (W, zs)
    left = compose(bare(P), bare(inv(T)), lift, lift, bare(V))
    right = compose(lift, bare(inv(T)), lift, lift)
    assert left[0] == right[0]
    b = compose(bare(inv(P)), lift)
    r = compose(bare(inv(T)), lift)
    mm = compose(r, bare(V), inverse(r))
    nn = compose(inverse(r), b, r)
    left2 = compose(bare(T), mm, bare(inv(T)))
    assert compose(left2, inverse(nn)) == compose(
        inverse(r), bare(inv(P)), left, inverse(right), bare(P), r
    )
    # The discrepancy is a cyclic conjugate of the row after substitution.
    vals = {}
    for i in range(m):
        x = zs[i] + zs[W[i]]
        y = inverse_word(zs[i])
        for atom, word in [(8 * i + 7, x), (8 * i + 3, y), (8 * i, inverse_word(x))]:
            vals.update({j: word for j in (atom, A[atom], A[A[atom]])})
    for j, row in enumerate(words):
        word = reduce_word(v for i in row for v in vals[i])
        if j % 3:
            assert not word
        else:
            i = j // 3
            assert word == reduce_word(
                inverse_word(right[1][i][:-1]) + left[1][i] + inverse_word(zs[U[i]])
            )
    # Read back on an arbitrary permutation of the 8m sites.
    sh = tuple(Random(572 * m + V[0]).sample(range(8 * m), 8 * m))
    a, d = (mul(sh, x, inv(sh)) for x in (A, D))
    third = [i for i in range(8 * m) if d[d[i]] == i and a[a[i]] != i]
    y0 = [d[d[a[i]]] for i in third]
    x1 = [d[a[d[i]]] for i in third]
    x2 = list(map(a.__getitem__, third))
    read_v = tuple(third.index(a[i]) for i in x1)
    read_u = tuple(y0.index(a[d[i]]) for i in x1)
    read_w = tuple(y0.index(a[a[d[i]]]) for i in x2)
    naming = tuple(sh.index(i) // 8 for i in third)
    assert all(
        mul(naming, p) == mul(r, naming)
        for p, r in ((read_v, V), (read_u, U), (read_w, W))
    )
    return lifted


def softened(M, N, S):
    pairs = []
    for row in orbs(M):
        pairs.extend(zip(row[::2], row[1::2]))
    a = cyc(len(M), *pairs)
    b = mul(S, a, inv(S))
    assert all(
        set(row) <= set(next(r for r in orbs(N) if row[0] in r)) for row in orbs(b)
    )
    return a, b


def cover(S, M, N):
    m = len(M)
    R = S + tuple(m + i for i in inv(S))
    E = tuple(m + i for i in M) + M
    assert mul(E, E) == idp(2 * m)
    swap = tuple((i + m) % (2 * m) for i in range(2 * m))
    assert mul(swap, E, swap) == E and mul(swap, R, swap) == inv(R)
    b = o(S, M)
    t = o(M, N)
    assert c(mul(R, E)) == 2 * t - sum(i == j for i, j in enumerate(M))
    g = o(R, E) - (c(R) + c(E) + c(mul(R, E)) - 2 * m) // 2
    free = sum(all(M[i] != i for i in part) for part in orbs(S, M))
    assert o(R, E) <= b + free
    index = {i: j for j, row in enumerate(orbs(M)) for i in row}
    k = nullity(([index[i] for i in part] for part in orbs(S)), c(M))
    assert k == c(M) - c(S) + free
    assert 0 <= g <= k - t + b
    return k, g


def check(C, V, B, S, stats, full=False):
    m = len(C)
    P = mul(S, C)
    W = mul(P, B)
    M = mul(C, B, V, inv(B), inv(C))
    N = mul(inv(B), inv(C), B, C, B)
    assert mul(S, M, inv(S)) == N
    U = mul(inv(S), W, W)
    assert mul(B, U) == mul(U, V)
    v = nullity(((i, W[i], U[i], V[i], W[V[i]]) for i in range(m)), m)
    if full:
        assert v == positive(P, S, V, W)
    if o(S, C, V) > 1:
        return
    stats["connected"] += 1
    if c(C) + c(S) + c(V) + c(mul(inv(P), V)) == 2 * m + 2:
        stats["plane"] += 1
        if not v:
            stats["plane and rigid mod 2"] += 1
    m0, n0 = softened(M, N, S)
    t = o(m0, n0)
    a = o(B, C, V)
    b = o(S, m0)
    h = t - a - b + 1
    e = m + 1 - o(C, V) - c(S)
    ell = m - c(mul(inv(C), V))
    r = sum((len(row) - 1) // 2 for row in orbs(V))
    if c(C) + c(S) + c(V) + c(mul(inv(P), V)) == 2 * m + 2:
        assert e <= ell
    k, g = cover(S, m0, n0)
    assert k <= a - 1 + e + v + r
    assert 0 <= h and h + g <= e + v + r
    if V == C and not r:
        stats["dihedral"] += 1
        if not e and not v:
            stats["tree and rigid mod 2"] += 1
            assert not g and not h
            D = mul(B, C)
            assert M == mul(inv(D), inv(D), C)
            assert N == mul(D, D, D, C)
    stats["nonzero h"] += h > 0
    stats["nonzero g"] += g > 0
    # Direct gradients. Compare fixed coefficients and the raw five-term row.
    parts = orbs(C, V)
    for mask in range(1 << len(parts)) if len(parts) < 5 else [7, 21, 43]:
        f = [0] * m
        for j, part in enumerate(parts):
            for i in part:
                f[i] = (mask >> j) & 1
        grad = [f[i] ^ f[S[i]] for i in range(m)]
        if all(grad[i] == grad[j] for i, j in enumerate(M)):
            x = [f[i] ^ f[B[i]] for i in range(m)]
            assert all(
                x[i] ^ x[W[i]] ^ x[U[i]] ^ x[V[i]] ^ x[W[V[i]]] == 0 for i in range(m)
            )


def conj(M, N, rng):
    result = [None] * len(M)
    for k in set(map(len, orbs(M))):
        src = [p for p in orbs(M) if len(p) == k]
        dst = [p for p in orbs(N) if len(p) == k]
        rng.shuffle(dst)
        for p, q in zip(src, dst, strict=True):
            r = rng.randrange(k)
            for i, j in zip(p, q[r:] + q[:r], strict=True):
                result[i] = j
    return tuple(result)


def main():
    rng = Random(719)
    stats = Counter()
    for m in range(1, 27):

        def shuffle(m=m):
            return tuple(rng.sample(range(m), m))

        for j in range(50):
            if j % 4 == 0:
                V = shuffle()
            else:
                sites = shuffle()[: 2 * rng.randint(0, m // 2)]
                V = cyc(m, *zip(sites[::2], sites[1::2]))
            C = V if j % 3 else shuffle()
            q = shuffle()
            B = mul(q, V, inv(q))
            M = mul(C, B, V, inv(B), inv(C))
            N = mul(inv(B), inv(C), B, C, B)
            S = conj(M, N, rng)
            check(C, V, B, S, stats, j % 7 == 0)
    for m in range(1, 50, 2):
        C = tuple(-i % m for i in range(m))
        B = tuple((1 - i) % m for i in range(m))
        S = tuple(((m + 1) // 2 - i) % m for i in range(m))
        P = mul(S, C)
        W = mul(P, B)
        check(C, C, B, S, stats, True)
        assert positive(P, S, C, W) == (2 if m % 5 == 0 else 0)
    # Two actual square solutions with fixed coefficients.
    for m in (8,):
        P = (1, 3, 4, 0, 2, 6, 7, 5)
        V = (2, 1, 0, 3, 5, 4, 6, 7)
        for W in ((1, 5, 7, 0, 2, 6, 4, 3), (1, 2, 4, 7, 3, 6, 0, 5)):
            assert positive(P, P, V, W) == 0
            check(idp(m), V, mul(inv(P), W), P, stats, True)
    # Submatchings of a common J. S,J form a path tree.
    for m in range(3, 21):
        J = cyc(m, *zip(range(0, m - 1, 2), range(1, m, 2)))
        S = cyc(m, *zip(range(1, m - 1, 2), range(2, m, 2)))
        for _ in range(12):
            edges = [(row, rng.randrange(3)) for row in orbs(J) if len(row) == 2]
            V, C = (cyc(m, *(row for row, flag in edges if flag != i)) for i in (1, 2))
            assert o(V, C) == c(J) and c(S) + c(J) == m + 1
            assert c(C) + c(V) + c(S) + c(mul(inv(mul(S, C)), V)) == 2 * m + 2
            # Build B from each coefficient pair with arbitrary conjugacy
            # and determine a test S. The fixed path S need not be valid.
            q = tuple(rng.sample(range(m), m))
            B = mul(q, V, inv(q))
            M = mul(C, B, V, inv(B), inv(C))
            N = mul(inv(B), inv(C), B, C, B)
            check(C, V, B, conj(M, N, rng), stats, True)
    print(stats)


if __name__ == "__main__":
    main()
