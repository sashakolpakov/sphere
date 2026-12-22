"""Structural checks for the determinant-weighted two-coordinate bounds."""

from collections import Counter
from itertools import combinations, permutations
from math import factorial
from random import Random

from verify_basis_pinned import returns
from verify_positive_third_permutation import det, setup, slots
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs, plane


def weight(A, B, C):
    bases, _ = setup(A, B)
    E = mul(inv(A), C)
    return abs(
        det(
            [
                [h[i] - h[p[i]] for i in range(len(C) - 1)]
                for p, H in zip((E, C, C), bases)
                for h in H
            ]
        )
    )


def tree_edges(rot, available):
    n = len(rot) // 2
    labels = {x: i for i, row in enumerate(orbs(rot)) for x in row}
    out = set()
    for x in sorted(available):
        a, b = labels[x], labels[x + n]
        if a != b:
            out.add(x)
            labels = {t: a if v == b else v for t, v in labels.items()}
    assert len(set(labels.values())) == 1
    return out


def cuts(A, C, stats):
    n = len(A)
    E = mul(inv(A), C)
    assert o(C, E) == 1 and mul(C, inv(E)) == A
    R = C + tuple(n + i for i in inv(E))
    full = set(range(n))

    def match(S):
        return cyc(2 * n, *[(i, i + n) for i in S])

    primal = tree_edges(R, full)
    assert c(mul(R, match(primal))) == 1
    dual = tree_edges(mul(R, match(full)), full - primal)
    extra = full - primal - dual
    assert len(extra) == n + 2 - c(A) - c(C) - c(E)
    assert len(extra) % 2 == 0 and len(dual) == c(A) - 1
    order = mul(R, match(full - dual))
    assert c(order) == 1
    for i, j in combinations(dual, 2):
        assert c(mul(order, match({i, j}))) == 3
    stats["tree decompositions"] += 1
    stats["extra edges"] += len(extra)


def lower(A, B, rng, stats):
    n = len(A)
    R = A + tuple(n + i for i in B)
    T = sorted(tree_edges(R, range(n)))
    AA, BB = returns(A, T), returns(B, T)
    assert o(AA, BB) == 1
    rows = orbs(AA)
    orders = (
        permutations(rows[1:])
        if len(rows) <= 6
        else [rng.sample(rows[1:], len(rows) - 1)]
    )
    seen = set()
    for rest in orders:
        seq = [i for row in [rows[0], *rest] for i in row]
        C = cyc(n, tuple(T[i] for i in seq))
        assert C not in seen
        seen.add(C)
        assert c(C) == c(mul(inv(A), B)) and c(mul(inv(A), C)) == c(B)
        assert weight(A, B, C) == 1
        remains = c(mul(inv(B), C)) == c(A)
        assert remains == plane(BB, returns(C, T))
        stats["trees"] += 1
        stats["third maximum"] += int(remains)
    if len(rows) <= 6:
        assert len(seen) == factorial(len(rows) - 1)


def check_example(stats):
    A = (1, 2, 0, 4, 5, 3, 6)
    B = (5, 2, 3, 1, 4, 6, 0)
    assert o(A, B) == 1 and plane(A, B)
    assert c(A) == c(B) == c(mul(inv(A), B)) == 3
    events = Counter()
    for C in permutations(range(7)):
        w = weight(A, B, C)
        rows = (C, mul(inv(A), C), mul(inv(B), C))
        hits = [j for j, X in enumerate(rows) if c(X) == 3]
        for k in range(4):
            for sel in combinations(hits, k):
                events[sel] += w
        if all(sorted(map(len, orbs(X))) == [1, 3, 3] for X in rows):
            dual = abs(
                det(slots(rows[0]) + slots(rows[1]) + slots(rows[2]) + [[1] * 7])
            )
            if dual == 1:
                assert w == 1
                stats["dual units"] += 1
    assert (
        all(v == [1440, 840, 504, 302][len(t)] for t, v in events.items())
        and len(events) == 8
    )


def main():
    stats = Counter()
    rng = Random(3274)
    check_example(stats)
    for n in range(1, 12):
        for _ in range(70):
            A, B, C = (tuple(rng.sample(range(n), n)) for _ in range(3))
            if o(A, C) == 1:
                cuts(A, C, stats)
            if o(A, B) == 1 and plane(A, B):
                lower(A, B, rng, stats)
    assert 0 < stats["third maximum"] < stats["trees"]
    assert stats["extra edges"] and stats["dual units"]
    print(stats)


if __name__ == "__main__":
    main()
