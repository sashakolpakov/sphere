"""Check the positive determinant polynomial for the third permutation."""

from collections import Counter
from itertools import permutations
from math import factorial

from verify_third_permutation_alternating import det, graph, project, slots, times, tr
from verify_two_hub_rotations import c, inv, mul, o, orbs, plane


def setup(A, B):
    n = len(A)
    bases = (slots(mul(inv(A), B)), slots(B), slots(A))
    U = project(
        [graph(p, v) for p, H in zip((A, range(n), range(n)), bases) for v in H]
    )
    assert det(U)
    return bases, det(U)


def trees(P, Q):
    H = slots(P) + slots(Q) + [[1] * len(P)]
    return det(times(H, tr(H)))


def check(A, B, perms, stats):
    n = len(A)
    bases, u = setup(A, B)
    a, b, d = c(A), c(B), c(mul(inv(A), B))
    assert a + b + d == n + 2
    ix = inv(A)
    sum_det = 0
    D = mul(ix, B)
    xx = yy = zz = 0
    for C in perms:
        E, F = mul(ix, C), mul(inv(B), C)
        W = [
            [h[i] - h[p[i]] for i in range(n - 1)]
            for p, H in zip((E, C, C), bases)
            for h in H
        ]
        weight = (1 if u > 0 else -1) * det(W)
        assert weight >= 0
        sum_det += weight
        counts = c(C), c(E), c(F)
        top = sum(counts) == n + 2
        if counts[0] == d:
            assert det(slots(A) + slots(B) + slots(C) + [[1] * n]) ** 2 == weight
            xx += weight
        if counts[1] == b:
            assert det(slots(A) + slots(D) + slots(E) + [[1] * n]) ** 2 == weight
            yy += weight
        if counts[2] == a:
            assert det(slots(B) + slots(D) + slots(F) + [[1] * n]) ** 2 == weight
            zz += weight
        if weight:
            assert o(A, C) == o(B, C) == o(mul(ix, B), E) == 1
            assert all(i <= j for i, j in zip(counts, (d, b, a)))
            assert not top or counts == (d, b, a)
        if counts == (d, b, a) and o(A, C) == o(B, C) == 1:
            assert plane(A, C) and plane(B, C)
            t = abs(det(slots(A) + slots(B) + slots(C) + [[1] * n]))
            dual = abs(det(slots(C) + slots(E) + slots(F) + [[1] * n]))
            assert t * dual == t * t and t**3 == weight * dual and t**2 == weight
            stats["zero" if not t else "one" if t == 1 else "larger"] += 1
        else:
            assert not top or not weight
        stats["terms"] += 1
    assert sum_det == factorial(n - 1) * abs(u)
    assert xx * factorial(d) == factorial(n - 1) * trees(A, B)
    assert yy * factorial(b) == factorial(n - 1) * trees(A, D)
    assert zz * factorial(a) == factorial(n - 1) * trees(B, D)
    stats["pairs"] += 1


def main():
    stats = Counter()
    for n in range(1, 6):
        perms = list(permutations(range(n)))
        types = set()
        for A in perms:
            shape = tuple(sorted(map(len, orbs(A))))
            if shape in types:
                continue
            types.add(shape)
            for B in perms:
                if o(A, B) == 1 and plane(A, B):
                    check(A, B, perms, stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
