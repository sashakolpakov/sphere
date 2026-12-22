"""Check both twisted-square ranks, component graphs and forest deletions."""

from collections import Counter
from functools import cache
from itertools import permutations, product

from verify_extra_word_ranks import c, clock, indicator, inv, mul, orbits, prefix, rank
from verify_matching_layers_in_the_prism import GROUP, word_test


def edges(left, right, parts):
    a = {i: t for t, row in enumerate(left) for i in row}
    b = {i: t + len(left) for t, row in enumerate(right) for i in row}
    pairs = []
    for part in parts:
        e = {(a[i], b[i]) for i in part}
        assert len(e) == 1
        pairs.append(e.pop())
    return pairs


def cotree(n, links, order):
    classes = list(range(n))
    extra = []
    for i in order:
        a, b = (classes[x] for x in links[i])
        if a == b:
            extra.append(i)
        else:
            classes = [b if x == a else x for x in classes]
    return len(set(classes)), extra


@cache
def group_solutions(S, Z):
    """Enumerate S3 solutions of the square before any W words."""
    n = len(S)
    return tuple(
        f
        for f in product(GROUP, repeat=n)
        if all(mul(f[i], f[S[i]]) == f[Z[i]] for i in range(n))
    )


def check(L, Y, Z, S, stats):
    n = len(L)
    D, X = mul(inv(Z), S), mul(inv(Y), S)
    E, U = mul(inv(Z), L, inv(Y), Z), mul(inv(Z), L)
    W = mul(U, X)
    assert X == mul(S, Z, inv(S)) and W == mul(E, D)
    assert c(X) + c(U) == c(D) + c(E) == n + 1
    first = orbits(Y, Z, S)
    second = orbits(D, E, X, U)
    intersections = orbits(D, X)
    zparts = orbits(Y, Z)
    left, right = orbits(D, E), orbits(X, U)
    words = orbits(W)
    j, p, k, h, a, b = map(len, [first, second, intersections, zparts, left, right])
    B = edges(first, second, intersections)
    G = edges(left, right, words)
    assert cotree(j + p, B, range(k))[0] == 1
    assert cotree(a + b, G, range(len(G)))[0] == p
    assert c(D) + c(X) + c(mul(D, inv(X))) == n + 2 * h
    M = [
        [int(i == t) + int(S[i] == t) - int(Z[i] == t) for t in range(n)]
        for i in range(n)
    ]
    kernel = []
    for w in indicator(n, intersections):
        other = [w[S[i]] for i in range(n)]
        for v in [w, other]:
            assert [sum(v[i] * M[i][t] for i in range(n)) for t in range(n)] == w
        kernel.append([u - v for u, v in zip(w, other, strict=True)])
    augmented = M + indicator(n, words)
    keep = False
    for prime in [2, 1000003]:
        r = rank(M, prime)
        assert rank(kernel, prime) == k - j
        assert r <= n - k + j
        assert rank(M + indicator(n, orbits(X) + orbits(D)), prime) == r
        r2 = rank(augmented, prime)
        assert r2 - r <= len(G) - a - b + p
        if r2 == n:
            stats[f"rank {prime}"] += 1
            keep = True
            assert k == j + p - 1 and n - r == k - j
            assert len(G) == 2 * a - 1 == 2 * b - 1
    if not keep:
        return
    stats["joint deficit"] += int(k > h)
    stats["positive tree cost"] += int(p > 1)
    for order in [range(len(G)), reversed(range(len(G)))]:
        _, extras = cotree(a + b, G, order)
        assert len(extras) == p - 1
        retained = [words[i] for i in extras]
        for f in group_solutions(S, Z):
            assert word_test(f, orbits(D) + orbits(X))
            assert word_test(f, words) == word_test(f, retained)
            stats["S3 checks"] += 1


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
    assert stats["joint deficit"] and stats["positive tree cost"]
    print(dict(stats))


if __name__ == "__main__":
    main()
