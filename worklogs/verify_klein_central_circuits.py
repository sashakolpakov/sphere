"""Check the central circuit determinant with exact arithmetic and a mixed pass."""

from fractions import Fraction as Fr
from math import prod

from verify_five_directed_returns import parts
from verify_signed_klein_response import inverse
from verify_two_cubic_banks import det, lattice
from verify_two_square_powers import power
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def reduce_word(w):
    out = []
    for i in w:
        if out and out[-1] == -i:
            out.pop()
        else:
            out.append(i)
    while len(out) > 1 and out[0] == -out[-1]:
        out = out[1:-1]
    return out


def relations(l, q, m, a):
    return [
        [power(m, h)[i] + 1 for h in range(1, a)]
        + [-l[i] - 1]
        + [-power(q, h)[i] - 1 for h in range(3, 0, -1)]
        for i in range(len(m))
    ]


def simplify(rows, seed):
    from random import Random

    rng = Random(seed)
    left = len(rows)
    while True:
        rows = [v for w in rows if (v := reduce_word(w))]
        candidates = [
            (len(w), rng.random(), i, j)
            for i, w in enumerate(rows)
            for j, a in enumerate(w)
            if w.count(a) + w.count(-a) == 1
        ]
        if not candidates:
            return left, rows
        _, _, i, j = min(candidates)
        row = rows.pop(i)
        x = row[j]
        b = row[j + 1 :] + row[:j]
        reps = {x: [-t for t in b[::-1]], -x: b}
        rows = [[t for z in w for t in reps.get(z, [z])] for w in rows]
        left -= 1
        assert all(len(w) < 500 for w in rows)


def compare(l, q, m, a):
    n = len(l)
    z = power(l, 2)
    assert z == power(q, 3) and cycles(mul(l, q)) == 1 and power(m, a) == perm(n)
    orbs = parts(z)
    b = len(orbs)
    d = n // b
    k = b + 1 - cycles(l) - cycles(q)
    lc, qc, mc = parts(l), parts(q), parts(m)
    assert all(len(c) == d for c in orbs)
    constraints = [[int(row[0] in c) for row in orbs] for c in lc + qc]
    index, basis = lattice(constraints[:-1])
    assert index == 1 and len(basis) == k
    xx = [
        [next(v[j] for j, row in enumerate(orbs) if i in row) for i in range(n)]
        for v in basis
    ]
    w = [a // len(c) for c in mc]
    A = [
        [sum(t == j for t in [i, l[i], q[i], q[q[i]], z[i]]) for j in range(n)]
        for i in range(n)
    ]
    E = [
        [
            A[i][j] - sum(t for c, t in zip(mc, w, strict=True) if i in c and j in c)
            for j in range(n)
        ]
        for i in range(n)
    ]
    actual = det(E)
    assert (
        det(
            [
                [row.count(j + 1) - row.count(-j - 1) for j in range(n)]
                for row in relations(l, q, m, a)
            ]
        )
        == actual
    )
    padded = [row + [v[i] for v in xx] for i, row in enumerate(A)] + [
        v + [0] * k for v in xx
    ]
    ap = inverse(padded)
    B = [[sum(v[i] for i in c) for c in mc] for v in xx]
    residual = [
        [
            Fr(int(i == j), w[i]) - sum(ap[h][u] for h in c for u in r)
            for j, r in enumerate(mc)
        ]
        for i, c in enumerate(mc)
    ]
    reduced = [[0] * k + row for row in B] + [
        [row[i] for row in B] + r for i, r in enumerate(residual)
    ]
    factor = (
        Fr(5 * b, 6)
        * prod(2 * d // len(c) for c in lc)
        * prod(3 * d // len(c) for c in qc)
        * prod(w)
    )
    assert factor * det(reduced) == actual

    f = mul(inv(m), q)
    t = mul(l, m)
    if cycles(f) + cycles(t) == n + 1:
        index, vs = (
            lattice(B)
            if k
            else (1, [[int(i == j) for i in range(len(mc))] for j in range(len(mc))])
        )
        if index:
            for v in vs:
                for j in range(len(mc)):
                    assert (
                        sum(
                            v[i] * (r[j] - residual[j][i])
                            for i, r in enumerate(residual)
                        )
                        == 0
                    )
        if d == 2:
            H = [[len(set(row) & set(c)) for c in mc] for row in orbs]
            folded = [
                [
                    sum(A[row[0]][v] for v in col)
                    - Fr(sum(H[i][h] * H[j][h] * x for h, x in enumerate(w)), 2)
                    for j, col in enumerate(orbs)
                ]
                for i, row in enumerate(orbs)
            ]
            assert 2**k * det(folded) == actual
    return k, actual


def main():
    n = 36
    s = perm(n, list(range(n)))
    q = perm(
        n,
        (0, 16, 8, 18, 34, 26),
        (1, 5, 15, 19, 23, 33),
        (2, 12, 4, 20, 30, 22),
        (3, 31, 11, 21, 13, 29),
        (6, 10, 14, 24, 28, 32),
        (7, 35, 9, 25, 17, 27),
    )
    f = perm(
        n,
        (4, 5),
        (6, 7),
        (12, 15),
        (16, 17, 18),
        (20, 22, 23),
        (24, 25, 27),
        (29, 30, 31),
        (32, 35),
    )
    l = mul(s, inv(q))
    m = mul(q, inv(f))
    assert cycles(mul(l, m)) == 13 and cycles(f) == 24
    assert compare(l, q, m, 4) == (4, 1)
    assert simplify(relations(l, q, m, 4), 0) == (0, [])
    z = power(q, 3)
    assert any(m[z[i]] != z[m[i]] for i in range(n))
    assert compare(l, q, q, 6) == (4, 0)
    for n in (1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14, 16):
        s = perm(n, list(range(n)))
        l, q = power(s, 3), power(s, 2)
        for a in [4, 6]:
            m = perm(n, *[tuple(range(i, i + a)) for i in range(0, n - a + 1, a)])
            compare(l, q, m, a)
    print("Projected determinants and mixed 36-generator elimination checked.")


if __name__ == "__main__":
    main()
