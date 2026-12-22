"""Exact integral checks of the twisted-cube determinant inequality."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_bank_exchange import cycles
from verify_third_permutation_alternating import det
from verify_two_hub_rotations import cyc, inv, mul


def check(h, s, stats):
    n = len(h)
    z = mul(s, inv(h))
    y = mul(h, h, h, inv(z), inv(h))
    assert mul(y, h, z) == mul(h, h, h)
    D = mul(z, inv(y))
    assert D == mul(s, s)
    hs, ss = cycles(h), cycles(s)
    where = {i: j for j, v in enumerate(hs) for i in v}
    weights = [4 // len(v) for v in hs]
    B = []
    for row in ss:
        if len(row) % 2:
            continue
        b = [0] * len(hs)
        for j, i in enumerate(row):
            b[where[i]] += (-1) ** j
        B.append(b)
    gram = [[sum(w * a * b for w, a, b in zip(weights, r, t)) for t in B] for r in B]
    g = det(gram)
    m = [
        [
            int(i == j) + int(s[i] == j) - weights[where[i]] * int(where[i] == where[j])
            for j in h
        ]
        for i in h
    ]
    original = [
        [int(i == j) + int(h[i] == j) + int(h[h[i]] == j) - int(z[i] == j) for j in h]
        for i in h
    ]
    assert all(m[i] == [-a for a in original[h[i]]] for i in h)
    d = abs(det(m))
    b, o = len(B), len(ss) - len(B)
    assert d >= 2**o * g
    assert (d == 0) == (g == 0)
    if g:
        assert g >= b + 1
    stats["tables"] += 1
    stats["singular"] += not g
    stats["even cycle"] += b > 0
    if all(sorted(map(len, x)) == [1] + [4] * (n // 4) for x in (hs, ss)):
        t = det([row[:-1] for row in B])
        assert d == 2 * n * t * t
        stats["four-cycles and a pin"] += 1
    if b == 0 and o == 1:
        R = [[0] * len(hs) for _ in hs]
        for i in h:
            j = i
            for k in range(n):
                R[where[i]][where[j]] += (-1) ** k
                j = s[j]
        assert (d == 2) == all(
            R[i][j] == len(hs[i]) * int(i == j)
            for i in range(len(hs))
            for j in range(len(hs))
        )
        stats["one odd cycle"] += 1
    if d == 2:
        assert b == 0 and o == 1
        assert h == mul(inv(z), *([D] * ((n + 1) // 2)))
        stats["order two"] += 1


def main():
    rng = Random(712)
    stats = Counter()
    # Conjugate h to a representative of its cycle type.
    for n in range(1, 18):
        for a in range(n // 4 + 1):
            for b in range((n - 4 * a) // 2 + 1):
                h = cyc(
                    n,
                    *(list(range(i, i + 4)) for i in range(0, 4 * a, 4)),
                    *((i, i + 1) for i in range(4 * a, 4 * a + 2 * b, 2)),
                )
                if n <= 6:
                    for s in permutations(range(n)):
                        check(h, s, stats)
                else:
                    for _ in range(25):
                        p = tuple(rng.sample(range(n), n))
                        check(h, p, stats)
                        check(h, cyc(n, p), stats)
                        if 4 * a + 1 == n:
                            check(h, mul(p, h, inv(p)), stats)
    assert all(stats.values())
    print(stats)


if __name__ == "__main__":
    main()
