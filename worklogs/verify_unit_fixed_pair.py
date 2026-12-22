"""Check the unit fixed-pair reduction and both directions of the prefix test."""

from collections import Counter
from itertools import permutations

from verify_positive_third_permutation import setup
from verify_third_permutation_alternating import det, graph, recover, slots
from verify_two_hub_rotations import c, inv, mul, o, orbs, plane


def check(A, B, perms, stats):
    n = len(A)
    H, u = setup(A, B)
    if abs(u) != 1:
        return
    stats["pairs"] += 1
    I = tuple(range(n))
    R = recover([graph(p, v) for p, S in zip((A, I, I), H) for v in S], n)
    D = mul(inv(A), B)
    a, b, d = c(A), c(B), c(D)
    Q = [mul(inv(R), p) for p in (I, A, B)]
    assert o(*Q) == 1
    assert [n - c(p) for p in Q] == [d - 1, b - 1, a - 1]
    for C in perms:
        T = mul(inv(R), C)
        E, F = mul(inv(A), C), mul(inv(B), C)
        W = [
            [h[i] - h[p[i]] for i in range(n - 1)]
            for p, S in zip((E, C, C), H)
            for h in S
        ]
        weight = abs(det(W))
        assert weight == int(c(T) == 1)
        top = (c(C), c(E), c(F)) == (d, b, a)
        prefixes = c(T) == 1 and all(c(p) + c(mul(inv(p), T)) == n + 1 for p in Q)
        assert bool(weight and top) == prefixes
        if prefixes:
            assert abs(det(slots(A) + slots(B) + slots(C) + [[1] * n])) == 1
            stats["top"] += 1
        stats["terms"] += 1


def main():
    stats = Counter()
    for n in range(1, 6):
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
