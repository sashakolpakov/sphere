"""Check two-shore interlacements and signed complementary minors."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_cubic_flow_square import flow_basis
from verify_third_permutation_alternating import det
from verify_two_hub_rotations import c, cyc, inv, mul, orbs


def crossing(n, a, b):
    return [
        [
            int(0 < (p - i) % n < (j - i) % n) - int(0 < (q - i) % n < (j - i) % n)
            for p, q in b
        ]
        for i, j in a
    ]


def rank(rows, prime):
    basis = {}
    for row in rows:
        r = [x % prime for x in row]
        for i in range(len(r)):
            x = r[i]
            if x and i in basis:
                r = [(a - x * b) % prime for a, b in zip(r, basis[i])]
            elif x:
                basis[i] = [v * pow(x, -1, prime) % prime for v in r]
                break
    return len(basis)


def verify(T, u, P, rng, stats):
    k = len(P)
    w = mul(u, inv(T))
    assert c(T) == 1
    Q = mul(inv(u), P, u)
    assert c(P) + c(mul(inv(T), P)) == k + 1 == c(Q) + c(mul(T, Q))
    pos = inv(orbs(T)[0])
    e = [(2 * pos[i], 2 * pos[inv(u)[i]] + 1) for i in range(k)]
    K = crossing(2 * k, e, e)
    blocks = []
    for v in orbs(P):
        h = rng.randrange(len(v))
        blocks.append(v[h:] + v[:h])
    stars = [(v[0], i) for v in blocks for i in v[1:]]
    p = len(stars)
    X = crossing(2 * k, *[[(e[a][j], e[i][j]) for a, i in stars] for j in (0, 1)])
    skew = [[X[j][i] - X[i][j] for j in range(p)] for i in range(p)]
    assert skew == [
        [K[a][d] - K[a][j] - K[i][d] + K[i][j] for d, j in stars] for a, i in stars
    ]
    basis = flow_basis(u, w)
    b = len(basis)
    D = [[v[i] - v[a] for v in basis] for a, i in stars]
    for prime in (2, 3, 5):
        assert rank(K, prime) == b
        assert (rank(D, prime) == b) == (rank(skew, prime) == b)

    def restricted(I):
        s = {stars[i][1] for i in I}
        return cyc(k, *[tuple(i for i in v if i == v[0] or i in s) for v in blocks])

    def minor(I, J):
        V = restricted(I)
        W = mul(inv(u), restricted(J), u)
        n = c(mul(T, W, inv(V)))
        rows = [[X[i][j] for j in J] for i in I]
        for prime in (2, 3, 5):
            assert n == 1 + len(I) + len(J) - 2 * rank(rows, prime)
        stats["rectangles"] += 1
        if len(I) == len(J):
            d = det(rows)
            assert abs(d) == int(n == 1)
            return d

    for _ in range(6):
        I, J = ([i for i in range(p) if rng.randrange(2)] for _ in (0, 1))
        minor(I, J)
    if p == b:
        assert det(skew) == det(D) ** 2
        h = p // 2
        s = 0
        for I in combinations(range(p), h):
            J = [i for i in range(p) if i not in I]
            s += (-1) ** sum(i > j for i in I for j in J) * minor(I, J)
        assert abs(s) == abs(det(D))
        stats["square"] += 1
        stats["unit"] += int(abs(s) == 1)
        stats["larger"] += int(abs(s) > 1)
    stats["actions"] += 1
    stats["long block"] += int(any(len(v) > 2 for v in blocks))


def main():
    rng = Random(6928)
    stats = Counter()
    verify(
        cyc(7, tuple(range(7))),
        cyc(7, (1, 2, 4), (3, 6, 5)),
        cyc(7, (2, 4), (5, 6)),
        rng,
        stats,
    )
    for k in range(1, 16):
        n = list(range(k))
        T = cyc(k, n)
        for _ in range(95):
            sizes = []
            rem = k
            while rem:
                z = rng.randint(1, min(rem, 4))
                sizes.append(z)
                rem -= z

            def groups(direction, sizes=sizes, n=n):
                slots = list(range(len(sizes)))
                rng.shuffle(slots)
                groups = [None] * len(sizes)
                row = n[::direction]
                for j in slots:
                    x = rng.randrange(len(row))
                    row = row[x:] + row[:x]
                    groups[j], row = row[: sizes[j]], row[sizes[j] :]
                return groups

            a = groups(1)
            q = groups(-1)
            u = [0] * k
            for v, w in zip(a, q):
                j = rng.randrange(len(w))
                for x, y in zip(w[j:] + w[:j], v):
                    u[x] = y
            verify(T, tuple(u), cyc(k, *a), rng, stats)
    assert all(stats[key] for key in ("unit", "larger", "long block"))
    print(stats)


if __name__ == "__main__":
    main()
