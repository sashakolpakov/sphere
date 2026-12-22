"""Recover the third permutation from independent colours and pair counts."""

from collections import Counter
from itertools import permutations, product

from verify_third_permutation_alternating import det, integral, invert, slots, times, tr
from verify_two_hub_rotations import c, inv, mul, o, orbs, plane


def colourings(n, k, t=()):
    used = max(t, default=-1) + 1
    if used + (n - len(t)) < k:
        return
    if len(t) == n:
        yield t
        return
    for i in range(min(used + 1, k)):
        yield from colourings(n, k, t + (i,))


def indicators(x):
    return [[int(v == i) for v in x] for i in range(max(x))]


def connected(P, x):
    H = [[1] * len(x)] + slots(P) + indicators(x)
    return det(times(H, tr(H))) != 0


def weight(P, Q, x):
    return abs(det([[1] * len(x)] + slots(P) + slots(Q) + indicators(x)))


def balance(x, y, P):
    return Counter(zip(x, y)) == Counter(zip(x, (y[i] for i in inv(P))))


def rank_matrix(x, y, z):
    return tr([[1] * len(x)] + indicators(x) + indicators(y) + indicators(z))


def check_example():
    A, B = (0, 2, 3, 1), (1, 2, 0, 3)
    D = mul(inv(A), B)
    x, y, z = (0, 0, 1, 1), (0, 0, 1, 0), (0, 1, 1, 0)
    assert plane(A, B) and o(A, B) == 1
    assert weight(A, B, x) == weight(A, D, y) == weight(B, D, z) == 1
    assert balance(x, y, A) and balance(x, z, B) and not balance(y, z, D)
    assert (
        abs(det(rank_matrix(x, y, z)))
        == abs(det(rank_matrix(x, mul(y, inv(A)), mul(z, inv(B)))))
        == 1
    )


def check(A, B, perms, stats):
    n = len(A)
    D = mul(inv(A), B)
    a, b, d = c(A), c(B), c(D)
    first = [(x, weight(A, B, x)) for x in colourings(n, d)]
    second = [(y, weight(A, D, y), connected(A, y)) for y in colourings(n, b)]
    third = [(z, weight(B, D, z)) for z in colourings(n, a)]
    integral_matches = set()
    weighted_matches = {}
    for (x, f), (y, g, conn), (z, h) in product(first, second, third):
        stats["colourings"] += 1
        y2, z2 = mul(y, inv(A)), mul(z, inv(B))
        p, q = list(zip(x, y, z)), list(zip(x, y2, z2))
        pairs = balance(x, y, A) and balance(x, z, B) and balance(y, z, D)
        whole = sorted(p) == sorted(q)
        if not pairs:
            assert not whole
            continue
        stats["pair_balances"] += 1
        P, Q = rank_matrix(x, y, z), rank_matrix(x, y2, z2)
        assert times(tr(P), P) == times(tr(Q), Q)
        if abs(det(P)) == 1:
            assert whole and len(set(p)) == n
            C = tuple(q.index(t) for t in p)
            assert times(Q, invert(P)) == [
                [int(C[i] == j) for i in range(n)] for j in range(n)
            ]
            if f and conn:
                assert C not in integral_matches
                assert f == g == h == 1
                integral_matches.add(C)
        if f * g * h and whole:
            assert f == g == h and len(set(p)) == n
            C = tuple(q.index(t) for t in p)
            assert C not in weighted_matches
            weighted_matches[C] = f
    target = set()
    weighted = {}
    for C in perms:
        if integral(A, B, C):
            target.add(C)
        if c(C) == d and plane(A, C) and plane(B, C) and o(A, C) == o(B, C) == 1:
            t = abs(det([[1] * n] + slots(A) + slots(B) + slots(C)))
            if t:
                weighted[C] = t
    assert integral_matches == target and weighted_matches == weighted
    stats["integral"] += len(target)
    stats["larger"] += len(weighted) - len(target)
    stats["pairs"] += 1


def main():
    check_example()
    stats = Counter()
    for n in range(1, 5):
        perms = list(permutations(range(n)))
        types = set()
        for A in perms:
            typ = tuple(sorted(map(len, orbs(A))))
            if typ in types:
                continue
            types.add(typ)
            for B in perms:
                if o(A, B) == 1 and plane(A, B):
                    check(A, B, perms, stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
