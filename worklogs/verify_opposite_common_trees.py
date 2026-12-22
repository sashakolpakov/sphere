"""Test the opposite-cycle determinants and recover both full orders."""

from collections import Counter
from itertools import combinations, permutations, product

from verify_padded_positive_cycle_words import ONE, S3, index, prefix
from verify_signed_dual_pair import plane
from verify_stabilized_positive_cycle_words import (
    augment,
    cycle_types,
    uncross,
    verify_ranks,
)
from verify_third_permutation_alternating import det
from verify_three_letter_square_root import c, inv, mul, orbits


def pinned(p, q, r):
    lists = orbits(p)[1:] + orbits(q)[1:] + orbits(r)
    return abs(det([[int(i in a) for i in range(len(p))] for a in lists]))


def build(a, d, f, stats):
    left, right = index(a), index(d)
    faces = orbits(f)
    edges = {tuple(sorted(e)) for h in faces for e in combinations(h, 2)}
    tree = set()
    for _ in range(max(left)):
        augment(tree, edges, left, right, stats)
    tree = uncross(tree, left, right, faces, stats)
    roots = list(range(len(a)))
    for j, k in tree:
        u, v = roots[j], roots[k]
        roots = [u if t == v else t for t in roots]
    step = list(range(len(a)))
    for face in faces:
        for t in {roots[j] for j in face}:
            piece = [j for j in face if roots[j] == t]
            for j, k in zip(piece, piece[1:] + piece[:1], strict=True):
                step[j] = k
    return tuple(step)


def group_test(A, B, C, F, P):
    n = len(A)
    names = index(F)
    words = orbits(C)

    def solutions():
        for values in product(S3, repeat=c(F) - 1):
            g = [(ONE, *values)[names[i]] for i in range(n)]
            z = tuple(mul(g[i], inv(g[P[i]])) for i in range(n))
            if all(mul(*(z[j] for j in w)) == ONE for w in words):
                yield z

    first = orbits(A) + orbits(B) + words
    direct = {
        z
        for z in product(S3, repeat=n)
        if all(mul(*(z[j] for j in w)) == ONE for w in first)
    }
    assert set(solutions()) == direct


def verify(A, B, C, stats):
    F = mul(B, inv(A))
    D = mul(C, inv(B))
    assert c(F) == c(C) and c(D) == c(A)
    d = index(D)
    L = [
        [sum((d[j] == k) - (d[F[j]] == k) for j in I) for k in range(c(D))]
        for I in orbits(A)
    ]
    assert all(sum(r) == 0 for r in L)
    assert all(sum(s) == 0 for s in zip(*L, strict=True))
    value = abs(det([r[1:] for r in L[1:]]))
    assert value == pinned(inv(B), inv(F), D) == pinned(A, B, C)
    stats["cofactors"] += 1
    stats["nonunits"] += int(value != 1)
    if not value:
        return
    verify_ranks(A, D, F)
    U = build(A, D, F, stats)
    R = mul(U, inv(F))
    P = mul(U, A)
    Q = mul(U, D)
    assert c(P) == c(Q) == 1
    assert c(U) + c(R) == len(F) + c(F)
    assert all(prefix(x, y) for x in (U, R) for y in (P, Q))
    assert (A, B, C) == (mul(inv(U), P), mul(inv(R), P), mul(inv(U), Q, inv(R), P))
    assert orbits(F) and len(orbits(U, R)) == c(F)
    stats["inverses"] += 1
    if len(A) <= 4 and (stats["inverses"] <= 8 or stats["inverses"] % 7 == 0):
        group_test(A, B, C, F, P)
        stats["group checks"] += 1


def main():
    stats = Counter()
    for n in range(1, 6):
        perms = list(permutations(range(n)))
        for A in cycle_types(n):
            subset = [p for p in perms if plane(A, p)]
            for B, C in product(subset, repeat=2):
                if c(A) + c(B) + c(C) == n + 2 and plane(B, C):
                    verify(A, B, C, stats)
    assert stats["cofactors"] and stats["nonunits"]
    print(dict(stats))


if __name__ == "__main__":
    main()
