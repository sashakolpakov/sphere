"""Check product cycles, degree restrictions, and recovery of generator arrows.

Run from the root with PYTHONPATH=worklogs python3 -B worklogs/verify_modular_diamond.py.
"""

from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd, lcm
from random import Random

from verify_residue_complements import cycles
from verify_two_hub_rotations import c, cyc, inv, mul, o


def parts(n, lo=1):
    if not n:
        yield ()
    for i in range(lo, n + 1):
        for tail in parts(n - i, i):
            yield (i,) + tail


def perm(lengths):
    out = []
    for s in lengths:
        m = len(out)
        out.extend(range(m + 1, m + s))
        out.append(m)
    return tuple(out)


def direct(a, b):
    return tuple(len(b) * u + v for u in a for v in b)


def check_slot(A, B):
    a, d = sum(A), sum(B)
    L = c(direct(perm(A), perm(B)))
    assert L == sum(gcd(x, y) for x in A for y in B)
    R = len(B) + d * (len(A) - 1)
    if A[0] == 1:
        assert L <= R
        if L == R:
            if B[-1] > 1:
                assert A.count(1) == 1
                assert (a - 1) % lcm(*B) == 0
            if B[0] == 1 and B[-1] > 1 and L == len(A) + a * (len(B) - 1):
                assert len(set(A[1:])) == len(set(B[1:])) == 1
                assert A[1] == B[1] > 1
        assert (L == R) == all(x % y == 0 for x in A[1:] for y in B)
    if A == (1,) * a:
        assert R - L == (a - 1) * (d - len(B))
    if A == (1,) + (2,) * ((a - 1) // 2):
        assert 2 * (R - L) == (a - 1) * (d - c(mul(perm(B), perm(B))))
        assert sum(y - 1 for y in B if y > 2) <= 2 * (d - c(mul(perm(B), perm(B))))
    if len(A) == 1 and a in (2, 3, 5, 7):
        assert L - R == (a - 1) * sum(y % a == 0 for y in B)


def signatures():
    hits = set()
    for k in (3, 4):
        for R in combinations_with_replacement(range(2, 25), k):
            deficit = 2 - sum(1 - Fraction(1, x) for x in R)
            if not deficit:
                hits.add(R)
            if deficit > 0 and R[:2] != (2, 2):
                assert 2 / deficit <= 60
    assert hits == {(2, 2, 2, 2), (2, 3, 6), (2, 4, 4), (3, 3, 3)}


def tuple_for(p, r):
    def affine(a, b):
        return tuple((a * i + b) % p for i in range(p))

    if r == 2:
        A = affine(-1, 0), affine(-1, 1)
        return A + A[::-1]
    if r == 0:
        S = affine(-1, 0)
        T = affine(-1, 1)
    else:
        w = next(
            x
            for x in range(2, p)
            if next(i for i in range(1, p) if pow(x, i, p) == 1) == r
        )
        S = affine(w, 0)
        T = affine(w if r != 6 else w * w, 1)
    return S, T, inv(mul(S, T))


def check_tuple(A, B, r):
    W = tuple(direct(x, y) for x, y in zip(A, B))
    for S in A, B, W:
        n = len(S[0])
        assert mul(*S) == tuple(range(n))
        assert o(*S) == 1
        assert sum(n - c(q) for q in S) == 2 * n - 2
    for x, y in zip(A, B):
        check_slot(
            tuple(sorted(map(len, cycles(x)))), tuple(sorted(map(len, cycles(y))))
        )
    if r:
        assert all(1 in map(len, cycles(x)) for x in A)
        assert all(1 in map(len, cycles(x)) for x in B)


def recover(b, rng):
    """Random transports on the free arrows of the two-generator graph."""
    n = len(b)
    t = cyc(n, tuple(range(n)))
    y, z = mul(t, b, inv(t)), mul(b, t)
    u = inv(mul(y, z))
    assert c(y) + c(z) + c(u) == n + 2 and o(y, z) == 1
    arrows = [(i, p[i]) for p in [y, z] for i in range(n)]
    tree = set()
    seen = {0}
    while len(seen) < n:
        e = next(e for e, (i, j) in enumerate(arrows) if (i in seen) != (j in seen))
        tree.add(e)
        seen.update(arrows[e])
    # A negative index denotes a reverse traversal. Indices start at 1.
    rows = [
        [i + off + 1 for i in L if i + off not in tree]
        for off, p in [(0, y), (n, z)]
        for L in cycles(p)
    ]
    iy = inv(y)
    for L in cycles(u):
        rows.append([-e - 1 for i in L for e in (iy[i], n + u[i]) if e not in tree])
    dual = {}
    for i, row in enumerate(rows):
        for e in row:
            dual[e] = i
    assert len(dual) == 2 * (n + 1)
    seed = list(range(7))
    val = {}
    for e in dual:
        if e > 0:
            val[e] = tuple(rng.sample(seed, 7))
            val[-e] = inv(val[e])
    known = {}

    def visit(j, parent):
        row = rows[j]
        if parent:
            l = row.index(parent)
            row = row[l + 1 :] + row[: l + 1]
        child = row[:-1] if parent else row
        # Ordinary products in list order choose right actions for transports.
        for e in child:
            visit(dual[-e], -e)
        R = mul(*(val[e] for e in row))
        W = mul(*(known[e] for e in child)) if child else tuple(seed)
        if parent:
            known[parent] = mul(inv(W), R)
            known[-parent] = inv(known[parent])
        else:
            assert R == W

    visit(0, None)
    assert val == known


def main():
    count = 0
    for a in range(2, 9):
        for d in range(2, 9):
            for A in parts(a):
                for B in parts(d):
                    check_slot(A, B)
                    count += 1
    signatures()
    for r, a, d in [(2, 5, 7), (3, 7, 13), (4, 5, 13), (6, 7, 13), (0, 5, 3)]:
        check_tuple(tuple_for(a, r), tuple_for(d, r), r)
    # One exceptional arrow on the identity slot balances the 3-cycle.
    A = tuple_for(3, 0) + (tuple(range(3)),)
    B = (cyc(4, (1, 3)), cyc(4, (0, 1), (2, 3)), cyc(4, (0, 1, 2)), cyc(4, (2, 3)))
    check_tuple(A, B, 0)
    rng = Random(735)
    for b in [(0, 4, 6, 7, 1, 8, 2, 3, 5), (1, 0, 5, 7, 8, 2, 9, 3, 4, 6)]:
        for _ in range(12):
            recover(b, rng)
    print(
        f"{count} product cycle checks, six return patterns and 24 transport recoveries passed"
    )


if __name__ == "__main__":
    main()
