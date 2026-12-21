"""Signed interlacement split and compressed matrix in the two-order test."""

from itertools import permutations, product

from verify_common_order_ranks import lorders
from verify_residue_complements import cycles, inv, length, mul, prefixes
from verify_signed_dual_pair import plane
from verify_three_forests import det
from verify_twin_tour import orb


def inverse(a):
    d = det(a)
    assert abs(d) == 1
    n = len(a)
    return [
        [
            d
            * (-1) ** (i + j)
            * det([row[:i] + row[i + 1 :] for row in a[:j] + a[j + 1 :]])
            for j in range(n)
        ]
        for i in range(n)
    ]


def compute(u, w, r):
    p = cycles(r)
    cu, cw = cycles(u)[1:], cycles(w)[1:]
    a, b = len(cu), len(cw)
    g, h, d = mul(r, inv(u)), mul(r, inv(w)), mul(u, inv(w))
    cg = cycles(g)[1:]
    stack = [[(i in S) - (j in S) for i, j in p] for S in cu + cw]
    mat = [[sum((i in T) - (d[i] in T) for i in S) for T in cg] for S in cw]
    assert abs(det(stack)) == abs(det(mat))
    assert len(cg) == b and len(cycles(h)) == a + 1
    if abs(det(stack)) != 1:
        return 0
    orders = set(lorders(u, w))
    assert orders == {
        mul(inv(y), u)
        for y in prefixes(d)
        if length(y) == a and len(cycles(mul(inv(y), u))) == 1
    }
    t = inverse(stack)
    for order in orders:
        y, z = mul(u, inv(order)), mul(w, inv(order))
        (row,) = cycles(order)
        n = len(row)

        def pos(i, j, k, row=row, n=n):
            return (
                0
                < (row.index(k) - row.index(i)) % n
                < (row.index(j) - row.index(i)) % n
            )

        jmat = [[pos(i, j, k) - pos(i, j, l) for k, l in p] for i, j in p]
        tjt = [
            [
                sum(
                    t[k][i] * jmat[k][l] * t[l][j]
                    for k in range(a + b)
                    for l in range(a + b)
                )
                for j in range(a + b)
            ]
            for i in range(a + b)
        ]
        assert all(
            not tjt[i][j]
            for i, j in product(range(a + b), repeat=2)
            if (i < a) == (j < a)
        )
        xm = [
            [sum(tjt[i][a + k] * mat[k][j] for k in range(b)) for j in range(b)]
            for i in range(a)
        ]
        for block in cycles(y):
            j = block[0]
            for i in block[1:]:
                for l, T in enumerate(cg):
                    assert sum(
                        ((i in S) - (j in S)) * xm[k][l] for k, S in enumerate(cu)
                    ) == (j in T) - (i in T)
        ri = 1 + len(p) - len(cycles(mul(r, order)))
        assert ri == 2 * (b + 1 - len(orb(y, g))) == 2 * (a + 1 - len(orb(z, h)))
    return len(orders)


def main():
    total = 0
    for n in (2, 4, 6):
        r = tuple(i ^ 1 for i in range(n))
        pool = [u for u in permutations(range(n)) if plane(r, u)]
        for u, w in product(pool[:12], pool):
            if len(cycles(u)) + len(cycles(w)) == n // 2 + 2 and plane(u, w):
                total += compute(u, w, r)
    u = (11, 7, 9, 10, 4, 2, 5, 8, 3, 6, 1, 0)
    w = (9, 8, 6, 2, 7, 10, 5, 4, 3, 0, 1, 11)
    assert compute(u, w, tuple(i ^ 1 for i in range(12))) == 8
    print(total + 8, "common orders checked")


if __name__ == "__main__":
    main()
