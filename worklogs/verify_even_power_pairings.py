"""Verify the power obstruction by exact minors and alternating vectors."""

from collections import Counter
from itertools import combinations
from math import prod
from random import Random

from verify_fifth_order_orbits import det
from verify_two_hub_rotations import cyc, inv, mul, orbs


def test(d, u, D, stats):
    t = d + 2
    n = len(u)
    b = mul(D, inv(u))
    H = mul(inv(u), inv(b), inv(u))
    assert mul(D, D) == mul(b, inv(H)) and mul(H, u, b) == inv(u)
    blocks = orbs(u)
    k = len(blocks)
    weight = [t // len(row) for row in blocks]
    assert all(t % len(row) == 0 for row in blocks)
    even = [row for row in orbs(D) if len(row) % 2 == 0]
    e = len(even)
    o = len(orbs(D)) - e
    T = [
        [sum((-1) ** j for j, i in enumerate(row) if i in part) for part in blocks]
        for row in even
    ]
    assert all(sum(row) == 0 for row in T)

    def minor(K):
        return [
            [
                (i == j)
                + (D[i] == j)
                - sum(weight[h] for h in K if i in blocks[h] and j in blocks[h])
                for j in range(n)
            ]
            for i in range(n)
        ]

    M = minor(range(k))
    for i in range(n):
        row = [0] * n
        row[b[u[i]]] += 1
        x = i
        for j in range(t - 1):
            x = u[x]
            row[x] -= 1
        assert row == M[i]
    Q = abs(det(M))
    if not Q:
        return
    stats["nonsingular"] += 1
    assert k > e and Q % d == 0

    gram = [[sum(weight[i] * x[i] * y[i] for i in range(k)) for y in T] for x in T]
    exact = det(gram)
    total = 0
    for K in combinations(range(k), e):
        minor_t = det([[row[j] for j in K] for row in T])
        value = minor_t**2 * prod(weight[j] for j in K)
        total += value
        assert det(minor(K)) == (-1) ** e * 2**o * value
        stats["minors"] += 1
    assert total == exact >= e + 1
    assert Q * 2 ** (k - e) >= d ** (k - e) * 2**o * exact
    stats["even root cycles"] += e
    if Q == d:
        stats["minimum"] += 1
        assert e + o == 1
        if e:
            assert d % 2 == 1
        if d > 2:
            assert k == e + 1
            if e:
                assert n == 2 * t


def main():
    rng = Random(103802)
    stats = Counter()
    for d in range(2, 9):
        t = d + 2
        for n in range(1, 11):
            for _ in range(8):
                names = rng.sample(range(n), n)
                parts = []
                while names:
                    j = rng.choice([a for a in range(1, len(names) + 1) if t % a == 0])
                    parts.append(names[:j])
                    names = names[j:]
                test(d, cyc(n, *parts), tuple(rng.sample(range(n), n)), stats)
        if t % 2:
            D = cyc(2 * t, tuple(range(2 * t)))
            u = cyc(2 * t, tuple(range(t)), tuple(range(t, 2 * t)))
            test(d, u, D, stats)
    print(stats)


if __name__ == "__main__":
    main()
