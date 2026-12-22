"""Check simultaneous trees, the three banks and both nonabelian substitutions."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_extra_word_ranks import c, clock, indicator, inv, mul, orbits, rank
from verify_matching_layers_in_the_prism import ids
from verify_noncrossing_conjugator import coordinates
from verify_positive_three_letter_return import perm

GROUP = tuple(permutations(range(3)))
INV = [GROUP.index(inv(a)) for a in GROUP]
MUL = [[GROUP.index(mul(a, b)) for b in GROUP] for a in GROUP]


def prefix(u, w):
    return c(u) + c(mul(inv(u), w)) == len(w) + c(w)


def pure(x, words):
    for word in words:
        a = 0
        for i in word:
            a = MUL[a][x[i]]
        if a:
            return False
    return True


def solve(A, P, Q, E, d, S, Z, W, V, stats):
    n = len(P)
    idx = ids(E)
    lists = orbits(P) + orbits(Q)
    expected = set()
    for values in product(range(6), repeat=c(E)):
        z = tuple(values[i] for i in idx)
        if not pure(z, lists):
            continue
        expected.add(z)
        if any(MUL[i][j] != MUL[j][i] for i in z for j in z):
            stats["noncommuting"] += 1
    if V is not None:
        idx = ids(V)
        old = set()
        for values in product(range(6), repeat=c(V)):
            z = tuple(values[i] for i in idx)
            if pure(z, orbits(Q)):
                old.add(z)
        assert expected == old
    # The s and l square rows determine the other two banks for arbitrary h.
    # Check the original square and W products before using any invariances.
    ai, di, j = inv(A), inv(d), inv(mul(E, A))
    orders = orbits(W)
    found = set()
    for tail in product(range(6), repeat=n - 1):
        h = (0, *tail)
        r = tuple(INV[h[i]] for i in j)
        t = tuple(MUL[h[di[i]]][INV[h[i]]] for i in range(n))
        x = r + t + h
        if any(MUL[x[i]][x[S[i]]] != x[Z[i]] for i in range(3 * n)) or not pure(
            x, orders
        ):
            continue
        z = tuple(MUL[INV[h[ai[i]]]][h[i]] for i in range(n))
        assert z not in found
        found.add(z)
    assert found == expected


def banks(A, P, Q, E, stats, V=None):
    n = len(A)
    K = mul(P, E, inv(Q))
    assert c(E) == c(P) + c(Q) - 1 and c(K) == 1 and prefix(E, K)
    assert c(A) == 1 and prefix(P, A) and prefix(Q, A)
    R, T = mul(inv(A), P), mul(inv(Q), A)
    d = mul(E, T)
    pi = mul(E, A, d)
    H = mul(inv(A), inv(E), K, A)
    assert c(d) == c(P) and prefix(E, d) and c(mul(R, d)) == 1
    assert len(orbits(mul(inv(Q), P), E)) == 1
    n3 = 3 * n
    sites = range(n3)
    S = tuple(range(n, n3)) + pi
    Z = E + tuple(2 * n + i for i in inv(d)) + tuple(n + i for i in d)
    Y = mul(S, S, inv(Z), inv(S))
    X = mul(inv(Y), S)
    U0 = (
        mul(E, A, H, inv(A), inv(E))
        + tuple(n + i for i in mul(d, inv(E)))
        + tuple(2 * n + i for i in mul(inv(T), A))
    )
    W0 = mul(U0, X)
    tau = perm(n3, [2 * n, W0[2 * n]])
    L = mul(Z, tau, U0)
    W = mul(inv(Z), L, inv(Y), S)
    D = mul(inv(Z), S)
    assert c(L) == 1 and prefix(Y, L) and prefix(Z, L)
    assert mul(S, S) == mul(Y, S, Z)
    assert mul(tau, W0) == W and W[2 * n] == 2 * n
    assert len(orbits(S, Z)) == 1
    assert len(orbits(D, X)) == 1 + c(P)
    assert len(orbits(Y, Z)) == 1 + len(orbits(d, mul(inv(A), E, A)))
    # Read the E cycle data in A numbering from l_0, S and Z.
    left = 2 * n
    raw = []
    for _ in A:
        raw.append(left)
        # On l, d^-1 is Z S^-1, pi is S^3, and E^-1 is S^2 Z^-1 S^-2.
        left = mul(S, S, inv(Z), inv(S), inv(S), S, S, S, Z, inv(S))[left]
    assert raw == [2 * n + i for i in next(iter(orbits(A)))]
    rnames = [inv(S)[inv(S)[i]] for i in raw]
    assert tuple(rnames.index(Z[i]) for i in rnames) == tuple(
        raw.index(2 * n + E[i - 2 * n]) for i in raw
    )
    M = [[int(k == i) + int(k == S[i]) - int(k == Z[i]) for k in sites] for i in sites]
    rows = [[len(set(w) & set(a)) for a in orbits(E)] for w in orbits(P) + orbits(Q)]
    for prime in (2, 3):
        deficit = c(E) - rank(rows, prime)
        assert rank(M + indicator(n3, orbits(W)), prime) == n3 - deficit
        if not deficit:
            assert rank(M, prime) == n3 - c(P)
            stats["positive excess"] += int(len(orbits(D, X)) > len(orbits(Y, Z)))
    solve(A, P, Q, E, d, S, Z, W, V, stats)
    stats["bank checks"] += 1


def selection(A, P, Q, V, perms, stats):
    g = c(V)
    other = mul(inv(Q), V, Q)
    for bits in product(range(2), repeat=g):
        I, J = [
            perm(
                len(A), *[row for row, b in zip(orbits(V), bits, strict=True) if b == i]
            )
            for i in range(2)
        ]
        assert len(orbits(I, Q)) + len(orbits(J, other)) <= g + 1
    candidates = []
    for C in perms:
        if c(C) != len(A) + 1 - g or not prefix(C, V):
            continue
        if c(mul(C, Q)) != 1 or c(mul(C, other)) != 1:
            continue
        E = mul(V, inv(C))
        K = mul(P, E, inv(Q))
        assert prefix(C, mul(inv(E), K))
        candidates.append(C)
        banks(A, P, Q, E, stats, V)
    assert candidates
    stats["tree selections"] += len(candidates)


def main():
    stats = Counter()
    for n in range(1, 5):
        A = clock(n)
        perms = list(permutations(range(n)))
        nc = [p for p in perms if prefix(p, A)]
        for P, Q in product(nc, repeat=2):
            for E in perms:
                if c(E) == c(P) + c(Q) - 1:
                    K = mul(P, E, inv(Q))
                    if c(K) == 1 and prefix(E, K):
                        banks(A, P, Q, E, stats)
            if c(P) != c(Q) or len(orbits(P, Q)) != 1:
                continue
            for V in perms:
                if c(V) != c(Q) or mul(V, Q) != mul(P, V):
                    continue
                rows = [[len(set(w) & set(a)) for a in orbits(V)] for w in orbits(Q)]
                if rank(rows, 1000003) == c(V):
                    selection(A, P, Q, V, perms, stats)
    # A singular input still admitting the indicated split, with words abac,aa,aa.
    P = (5, 6, 7, 4, 1, 0, 3, 2)
    V = (4, 1, 6, 3, 2, 7, 5, 0)
    C = (4, 1, 6, 3, 0, 5, 2, 7)
    Q, A, _ = coordinates(P, V, Random(701))
    E = mul(V, inv(C))
    banks(A, P, Q, E, stats, V)
    assert (
        stats["tree selections"] and stats["noncommuting"] and stats["positive excess"]
    )
    print(dict(stats))


if __name__ == "__main__":
    main()
