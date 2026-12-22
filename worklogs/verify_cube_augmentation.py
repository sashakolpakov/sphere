"""Test two four-point fibres, including a sharp lift at the cycle equality."""

from itertools import permutations, product

from verify_cross_cycle_label_exchanges import smith
from verify_positive_cube_fibres import cert, trans
from verify_regular_cubic_extensions import determinant
from verify_residue_complements import cycles, inv, mul

E = tuple(range(4))
V = {E, (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)}


def lift(A, B, swap):
    return tuple(y + 4 * swap for y in A) + tuple(y + 4 * (1 - swap) for y in B)


def sign(p):
    return (-1) ** len(cycles(p))


def mod_v(q):
    a = (0, 2, 3, 1)
    return next(i for i in range(3) if mul(q, (E, inv(a), a)[i]) in V)


def check(A, B, D, expected):
    c = lift(A, B, 0)
    assert trans(c, D)
    solutions = []
    for u, v in product(permutations(range(4)), repeat=2):
        w = lift(u, v, 1)
        if mul(w, w, c, w) != D:
            continue
        rows = [(i, c[w[i]], w[c[w[i]]]) for i in range(8)]
        if abs(determinant(rows)) != 3:
            continue
        assert cert(c, w)
        # Restrict to e_i-e_(last site in its block) on each of the two blocks.
        ids = (0, 1, 2, 4, 5, 6)
        restrict = [
            [r.count(k) - r.count(4 * (k // 4) + 3) for k in ids]
            for r in (rows[j] for j in ids)
        ]
        assert smith(restrict) == [1] * 6
        solutions.append((u, v))
    assert len(solutions) == expected
    U = solutions[0]
    vectors = set()
    for R in solutions:
        q = [mul(inv(u), r) for u, r in zip(U, R, strict=True)]
        assert all(sign(r) == 1 for r in q)
        vector = tuple(map(mod_v, q))
        assert vector not in vectors
        vectors.add(vector)
        for i in range(2):
            j = 1 - i
            k = i
            p = mul((A, B)[j], U[i])
            t = mul(U[j], p)
            assert mul(inv(t), q[k], t, inv(p), q[j], p, q[i]) == E
            assert (vector[i] + sign(p) * vector[j] + sign(t) * vector[k]) % 3 == 0
    total = sum(len(cycles(g)) for g in (c, D, mul(c, D)))
    if expected == 3:
        assert total == 10
    print("cycle sum", total, "distinct cosets", sorted(vectors))


if __name__ == "__main__":
    a = (0, 2, 3, 1)
    check(a, E, (5, 4, 7, 6, 3, 1, 0, 2), 3)
    check(a, (1, 0, 2, 3), (5, 4, 7, 6, 0, 3, 1, 2), 1)
