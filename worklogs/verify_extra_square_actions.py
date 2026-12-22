"""Cross-check the second mother action and the order-three quotient."""

from collections import Counter
from itertools import permutations, product

from verify_exact_extra_word_ranks import (
    GROUP,
    c,
    clock,
    group_solutions,
    indicator,
    inv,
    mul,
    orbits,
    prefix,
    rank,
    word_test,
)


def gradients(pairs, W):
    blocks = orbits(*pairs)
    label = {i: j for j, G in enumerate(blocks) for i in G}
    for vals in product(GROUP, repeat=len(blocks) - 1):
        f = [GROUP[0], *vals]
        yield tuple(mul(f[label[i]], inv(f[label[W[i]]])) for i in range(len(W)))


def check(L, Y, Z, S, stats):
    n = len(L)
    D = mul(inv(Z), S)
    X = mul(inv(Y), S)
    U = mul(inv(Z), L)
    E = mul(inv(Z), L, inv(Y), Z)
    W = mul(E, D)
    V = mul(inv(Y), Z)
    r = len(orbits(E, U))
    h = len(orbits(Y, Z))
    j = len(orbits(S, Z))
    k = len(orbits(D, X))
    p = len(orbits(D, E, X, U))
    assert r + h == c(V) + 1
    cubic = mul(S, S, S) == tuple(range(n))
    if cubic:
        R = mul(S, Z)
        assert V == mul(R, R) and k == h
    if h != k:
        return
    M = [
        [int(i == l) + int(S[i] == l) - int(Z[i] == l) for l in range(n)]
        for i in range(n)
    ]
    words = orbits(W)
    primary = orbits(X) + orbits(D) + words
    for prime in (2, 3, 1000003):
        if rank(M + indicator(n, words), prime) < n:
            return
        assert n - rank(M, prime) == h - j
        assert n - rank(indicator(n, primary), prime) == r - p
    stats["second actions"] += 1
    if cubic:
        stats["cubic"] += 1
        stats["singular cubic"] += int(h > j)
        assert c(Z) + c(S) + c(D) == n + 2 * j
    if n <= 4:
        test1 = {g for g in group_solutions(S, Z) if word_test(g, words)}
        test2 = {g for g in product(GROUP, repeat=n) if word_test(g, primary)}
        second = set(gradients((E, U), W))
        first = set(gradients((Y, Z), S))
        assert second.issubset(test2)
        assert (test1.intersection(first) == {(GROUP[0],) * n}) == (test2 == second)
        stats["group checks"] += 1


def main():
    stats = Counter()
    for n in range(1, 6):
        L = clock(n)
        P = list(permutations(range(n)))
        for Y in P:
            if not prefix(Y, L):
                continue
            for S in P:
                Z = mul(inv(S), inv(Y), S, S)
                if prefix(Z, L):
                    check(L, Y, Z, S, stats)
    print(dict(stats))
    assert stats["singular cubic"] and stats["group checks"]


if __name__ == "__main__":
    main()
