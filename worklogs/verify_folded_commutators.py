"""Check the folded two-track criterion and the need for the quotient."""

from collections import Counter
from random import Random

from verify_registration_blocks import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs
from verify_universal_six_pair_line import inverse_word, reduce_word


def xor(row):
    out = 0
    for a in row:
        if a:
            out ^= 1 << abs(a)
    return out


def cyclic(w):
    w = reduce_word(w)
    while len(w) > 1 and w[0] == -w[-1]:
        w = w[1:-1]
    return w


def eliminate(rows, steps):
    for i, v in steps:
        assert any(
            w[j] == i
            and inverse_word(w[j + 1 :] + w[:j]) == v
            or w[j] == -i
            and w[j + 1 :] + w[:j] == v
            for w in rows
            for j in range(len(w))
        )
        rows = [
            cyclic(
                [
                    t
                    for u in w
                    for t in (v if u == i else inverse_word(v) if u == -i else (u,))
                ]
            )
            for w in rows
        ]
        rows = [w for w in rows if w]
    return not rows


def check(B, stats, example=False):
    m = len(B) - 1
    n = m + 1
    P = cyc(n, tuple(range(1, n)))
    Q = inv(P)
    T = mul(P, P)
    A = mul(B, cyc(n, (0, 1)))
    S = mul(Q, B)
    R = mul(S, T)
    V = mul(T, S, inv(T))
    W = mul(T, R, inv(T))
    C = mul(S, inv(V))
    SS = mul(Q, A)
    RR = mul(SS, T)
    VV = mul(T, SS, inv(T))
    WW = mul(T, RR, inv(T))
    CC = mul(SS, inv(VV))
    assert C == mul(R, inv(W))
    reversal = mul(S, P)
    assert reversal == inv(reversal) and mul(reversal, C, reversal) == inv(C)
    assert RR == mul(Q, inv(SS), P)
    assert mul(P, CC, Q) == mul(A, T, A, inv(T))
    assert o(SS, VV) == o(S, V) - 1 == o(R, W) - 1 == o(RR, WW)
    assert not any(0 in w and m in w for w in orbs(CC))
    assert c(S) - 1 == c(R) - 1 == c(mul(A, P))
    assert c(C) == c(CC) == 2 * o(A, mul(T, A, inv(T)))
    assert CC == mul(cyc(n, (0, m)), C, cyc(n, (0, T[m])))
    rows = []
    double = []
    for i in range(1, n):
        lhs = () if i == 1 else (-B[i],)
        row = (Q[i], i, P[i]) + lhs
        rows.append(row)
        t = Q[i]
        first = (P[inv(T)[i]], i, P[i]) + (() if i == 1 else (-P[S[i]],))
        second = (t, P[t], T[t]) + (() if t == m else (-inv(S)[t],))
        assert first == second == row
        double.extend(
            [
                (Q[i] + m, i, P[i] + m) + tuple(a - m for a in lhs),
                (Q[i], i + m, P[i]) + lhs,
            ]
        )
    if rank(map(xor, rows)) == m:
        assert o(S, V) == o(R, W) == 2
        assert rank(map(xor, double)) == 2 * m
        stats["binary"] += 1
        if 2 * (c(S) - 1) + c(C) - 1 == m + 2:
            stats["both"] += 1
    else:
        assert rank(map(xor, double)) < 2 * m
    if example:
        assert c(S) == 4 and c(C) == 6
        assert eliminate(
            rows,
            [
                (1, (-9, -2)),
                (9, (3, 4, 5)),
                (5, (-4, -6)),
                (8, ()),
                (2, (-4,)),
                (7, ()),
                (3, ()),
                (6, ()),
                (4, ()),
            ],
        )
        val = [0, 0, 1, 3, 2, 3, 2, 0, 1, 4]
        val.extend([-t for t in val[1:]])
        for w in double:
            assert sum(val[abs(a)] * (1 if a > 0 else -1) for a in w) % 5 == 0
    stats["total"] += 1


def main():
    rng = Random(6273)
    stats = Counter()
    check(cyc(10, (2, 6), (3, 7), (4, 9), (5, 8)), stats, True)
    for m in range(1, 50, 2):
        for _ in range(100):
            r = rng.sample(range(2, m + 1), m - 1)
            check(cyc(m + 1, *[r[i : i + 2] for i in range(0, m - 1, 2)]), stats)
    print(stats)


if __name__ == "__main__":
    main()
