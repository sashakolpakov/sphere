"""Exact slot counts and discharging inequalities for reattaching flag returns."""

from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb, prod


def visits(length):
    n = 3 * length
    return [frozenset((i + k) % n for k in (-3, -2, 0, 1, 2)) for i in range(0, n, 3)]


@lru_cache(None)
def weights(length, k):
    n = 3 * length
    cliques = visits(length)
    allowed = {frozenset(s) for c in cliques for s in combinations(c, k)}
    assert len(allowed) == (9, 10, 5, 1, 0)[k - 2] * length
    deletions = defaultdict(set)
    for c in cliques:
        for subset in combinations(c, k - 1):
            for i in range(n):
                if i not in subset:
                    s = frozenset((*subset, i))
                    if s not in allowed:
                        deletions[s].add(i)
    credit = [F(0)] * n
    for s, choices in deletions.items():
        assert choices == {i for i in s if any(s - {i} <= c for c in cliques)}
        for i in choices:
            credit[i] += F(1, len(choices))
    assert sum(credit) == len(deletions)
    assert all(credit[i] == credit[2 if i % 3 == 2 else 0] for i in range(n))
    if (length, k) == (6, 3):
        third = [
            s
            for s in combinations(range(n), 3)
            if all(len(c.intersection(s)) <= 1 for c in cliques)
        ]
        assert len(third) == comb(n, 3) - len(allowed) - len(deletions) == 180
    return {5: credit[2], 8: credit[0]}


def retention(length):
    d = 3 * length
    p = F(2)
    if length >= 3:
        p += sum(F(length * c, comb(d, k)) for k, c in enumerate((9, 10, 5, 1), 2))
    return p / (d + 1)


def outside_probability(length, k, x):
    d = 3 * length
    value = prod(F(d + 1 - k + i, d + 1 - k + i + x) for i in range(k + 1))
    assert value == F((d + 1) * comb(d, k), (d + x + 1) * comb(d + x, k))
    return value


@lru_cache(None)
def gain(length, kind, neighbour_length):
    if length < 3:
        return F(0)
    d = 3 * length
    x = max(0, 3 * neighbour_length - kind)
    return sum(
        weights(length, k)[kind]
        * outside_probability(length, k, x)
        / ((d + 1) * comb(d, k))
        for k in range(2, 7)
    )


def main():
    for length in range(1, 12):
        sets = visits(length)
        assert len(sets[0]) == min(5, 3 * length)
        assert len(sets[0] | sets[-1]) == min(8, 3 * length)
    assert [weights(6, k)[5] for k in range(2, 7)] == [F(13, 2), 38, 47, 25, 5]
    assert [weights(6, k)[8] for k in range(2, 7)] == [5, 29, 37, 20, 4]
    w = outside_probability(6, 3, 32) / (19 * comb(18, 3))
    assert w == F(1, 999600)
    rho = F(1, 7)
    slope = F(7, 250)
    assert rho + 6 * slope == F(272, 875)
    assert (1 - rho) / 5 == F(6, 35)
    floors = []
    for h in range(1, 12):
        credit = retention(h) + h * (gain(h, 5, 6) + 2 * gain(h, 8, 6))
        if h == 6:
            credit += 180 * w
        charge = F(0)
        if h >= 7:
            charge = (
                3
                * h
                * (
                    max(
                        gain(length, j, 6) - gain(length, j, h)
                        for length in range(3, 12)
                        for j in (5, 8)
                    )
                    + (h >= 8) * comb(17, 2) * w
                )
            )
        slack = credit - charge - rho + slope * (h - 6)
        assert slack > 0
        floors.append(int(10**6 * slack))
    assert rho - (12 - 6) * slope < 0
    assert floors == [
        217142,
        30857,
        103151,
        24382,
        1968,
        72,
        1162,
        6121,
        17974,
        32546,
        49079,
    ]
    print("Verified the 1/7 retention bound and 6/35 coefficient.")
    print("Slack in millionths", floors)


if __name__ == "__main__":
    main()
