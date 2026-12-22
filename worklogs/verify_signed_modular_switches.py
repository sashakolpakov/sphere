"""One-sided switches in signed modular actions, including disconnected pairs."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_even_signed_actions import counts, rank, signed
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def test(q, r, a, stats):
    d = len(q)
    ids = tuple(range(d))
    assert mul(q, q, q) == mul(r, r) == ids
    w, v = mul(r, q), mul(r, q, q)
    t = mul(w, v)
    assert c(w) == c(v) == c(t) == 1
    g = mul(q, r)
    sites = orbs(t)[0]
    start = next((r[i] for i in ids if q[i] == i), 0)
    j0 = sites.index(start)
    sites = sites[j0:] + sites[:j0]

    def rel(x):
        return tuple(sites.index(x[i]) for i in sites)

    def flip(x, y):
        return tuple(i for j, k in zip(rel(x), rel(y)) for i in (2 * j + 1, 2 * k))

    p, s = flip(mul(q, a), inv(q)), flip(g, inv(g))
    seq = signed(p, s)
    A, B = counts(seq)
    qp = mul(a, q, a)
    assert A == 2 + d + c(mul(r, qp))
    assert B == d + 2 * c(a)
    k = len(seq)
    bits = [0] + [1 << i for i in range(k)]
    defect = k - rank(
        bits[j - 1] ^ bits[abs(x)] ^ bits[j] for j, x in enumerate(seq, 1)
    )
    rows = [
        (1 << i) ^ (1 << q[i]) ^ (1 << q[q[i]]) ^ (1 << a[i]) ^ (1 << r[i]) for i in ids
    ]
    assert defect == d - rank(rows)
    stats["checked"] += 1
    if defect:
        return

    assert A + B <= k + 2
    if sum(counts(signed(p, s, 1))) == k + 2:
        assert A + B == k + 2
        stats["positive sign"] += 1
    parts = orbs(r, a)
    owner = {i: j for j, part in enumerate(parts) for i in part}
    matrix = []
    for orb in orbs(q):
        row = 0
        for i in orb:
            row ^= 1 << owner[i]
        matrix.append(row)
    assert rank(matrix) == len(parts)
    (fix,) = (i for i in ids if r[i] == i)
    aa = mul(a, a)
    for part in orbs(r, qp, aa):
        if fix in part:
            continue
        dep = 0
        for orb, row in zip(orbs(q), matrix):
            assert len({a[i] in part for i in orb}) == 1
            if a[orb[0]] in part:
                dep ^= row
        assert dep == 0

    u, k0, k2 = o(r, qp), o(qp, a), o(qp, aa)
    e = sum(len(orb) % 2 == 0 for orb in orbs(a))
    assert k2 - k0 <= e
    assert u + k2 - c(qp) - 1 <= c(q) - len(parts) <= d - c(a) - c(r) + c(q)
    if A + B != k + 2:
        return
    stats["success"] += 1
    stats["disconnected"] += int(u > 1)
    stats["even cycles"] += int(e > 0)
    assert d - c(aa) == c(r) - c(q)
    assert c(mul(r, qp)) + c(r) + c(qp) == d + 2 * u
    assert c(aa) + c(qp) + c(q) == d + 2 * k2
    assert k2 - k0 == e and c(qp) + e == u + k2 - 1


def main():
    rng = Random(165)
    stats = Counter()
    for r in (
        (0, 3, 8, 1, 6, 11, 4, 10, 2, 12, 7, 5, 9),
        (13, 9, 8, 15, 20, 7, 12, 5, 2, 1, 19, 17, 6, 0, 14, 3, 18, 11, 16, 10, 4),
    ):
        d = len(r)
        q = cyc(d, *(tuple(range(j, j + 3)) for j in range(0, d - 2, 3)))
        for _ in range(150):
            test(q, r, tuple(rng.sample(range(d), d)), stats)
        for triple in combinations(range(d), 3):
            for turn in (triple, triple[::-1]):
                a = cyc(d, turn)
                test(q, r, a, stats)
                extra = rng.sample(sorted(set(range(d)) - set(turn)), 2)
                test(q, r, cyc(d, turn, tuple(extra)), stats)
    test(
        cyc(13, (0, 1, 2), (3, 4, 5), (6, 7, 8), (9, 10, 11)),
        (0, 3, 8, 1, 6, 11, 4, 10, 2, 12, 7, 5, 9),
        cyc(13, (0, 5, 6, 3)),
        stats,
    )
    assert all(
        stats[key]
        for key in ("success", "disconnected", "even cycles", "positive sign")
    )
    print(stats)


if __name__ == "__main__":
    main()
