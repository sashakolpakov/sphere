"""Compare lambda returns with the two tree switches and a diagonal change."""

from collections import Counter
from functools import reduce
from operator import xor
from random import Random

from verify_binary_four_return_rank import rank
from verify_half_turn_group import actual, representatives, tree
from verify_residue_complements import cycles
from verify_two_hub_rotations import c, inv, mul, o


def act(a, x):
    return reduce(xor, (r for i, r in enumerate(a) if x >> i & 1), 0)


def rows(edge, turns):
    done = set()
    ans = []
    for i in range(len(edge)):
        if i in done:
            continue
        ends = set()
        while i not in ends:
            ends.update((i, edge[i]))
            i = edge[i] ^ turns[edge[i] // 4]
        done.update(ends)
        ans.append(ends)
    return ans


def graphic(walks, S):
    src = {i: j for j, row in enumerate(walks) for i in row}
    return len(
        tree(src, {i: src[i + 2] for i in range(0, len(src), 4)}, [4 * j for j in S])
    )


def check(v, rng, stats):
    q = len(v) // 2
    b = tuple((i + q) % (2 * q) for i in range(2 * q))
    if o(v, b) != 1:
        return
    vertex = representatives(v, None)
    S = tree(vertex, {i: vertex[b[i]] for i in range(q)}, rng.sample(range(q), q))
    T = sorted(set(range(q)) - S)
    t = len(T)
    edge = {}
    for i, j in enumerate(v):
        x, y = 4 * (i % q) + i // q, 4 * (j % q) + 2 + j // q
        edge[x] = y
        edge[y] = x
    w = rows(edge, [3] * q)
    d = rows(edge, [1] * q)
    assert len(w) == c(mul(b, v))
    assert len(d) == o(b, mul(inv(v), b, v))
    delta = c(v) + len(w) + len(d) - q - 3
    turn = tuple(b[v[i]] if v[i] % q in S else v[i] for i in range(2 * q))
    (tour,) = cycles(turn)

    def cross(i, j):
        lo, hi = sorted([tour.index(i), tour.index(i + q)])
        return (lo < tour.index(j) < hi) ^ (lo < tour.index(j + q) < hi)

    assert not any(cross(i, j) for i in S for j in S)

    def chord(i):
        return sum(int(cross(i, j)) << k for k, j in enumerate(T))

    C = {i: chord(i) for i in S}
    Q = list(map(chord, T))

    def gram(P):
        return [reduce(xor, (C[i] for i in P if C[i] >> k & 1), 0) for k in range(t)]

    H = [(1 << k) ^ r for k, r in enumerate(gram(S))]
    assert len(w) == 1 + t - rank(Q)
    assert len(d) == 1 + t - rank([x ^ y for x, y in zip(Q, H)])
    a = actual(v, b, None)
    passed = (
        rank([reduce(xor, (1 << (abs(j) - 1) for j in row), 0) for row in a]) == 2 * q
    )
    assert passed == (t - rank(H) == delta)
    if passed:
        stats["span", delta] += 1
        assert rank(H + Q) == rank(H)
        if delta == 0:
            stacked = [r ^ (s << t) for r, s in zip(H, Q)]
            for x in Q:
                assert rank(stacked + [x ^ (x << t)]) == t
    stats["orders"] += 1
    for P, Z in [
        (set(), set()),
        (S, set()),
        ({j for j in S if rng.randrange(2)}, set()),
        ({j for j in S if rng.randrange(2)}, {j for j in T if rng.randrange(2)}),
    ]:
        L = [
            x ^ y ^ ((1 << k) if T[k] in Z else 0)
            for k, (x, y) in enumerate(zip(Q, gram(P)))
        ]
        counts = []
        for bit in (0, 1):
            turns = [
                (1 if j in P else 3) if j in S else (1 if (j in Z) ^ bit else 3)
                for j in range(q)
            ]
            num = len(rows(edge, turns))
            counts.append(num)
            assert num == 1 + t - rank([x ^ (bit << k) for k, x in enumerate(L)])
        e = t + 2 - sum(counts)
        assert e == rank([act(L, x) ^ x for x in L])
        if not Z:
            cost = graphic(w, P) + graphic(d, S - P) - delta
            assert e <= cost
            stats["strict"] += e < cost
        stats["switches"] += 1


def main():
    rng = Random(785351)
    stats = Counter()
    for q in range(1, 19):
        for _ in range(23):
            check(tuple(rng.sample(range(2 * q), 2 * q)), rng, stats)
            check(
                tuple(rng.sample(range(q), q) + rng.sample(range(q, 2 * q), q)),
                rng,
                stats,
            )
    assert stats["strict"] and stats["span", 0] and stats["span", 1]
    print(stats)


if __name__ == "__main__":
    main()
