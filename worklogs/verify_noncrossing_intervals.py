"""Check nonuniform intervals and the inverse from anonymous Klein permutations."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_arbitrary_signed_windows import lift, signed, walk
from verify_three_bank_involution import rotate
from verify_three_bank_positive_conjugator import INV, MUL, prefix, pure
from verify_three_letter_square_root import c, inv, mul, orbits, rank2, reduce_word


def anonymous(P, Q, J, rng):
    f, g = inv(P), inv(Q)
    pi = mul(P, J, g)
    n = len(P)
    s = rng.randrange(n)
    F = rotate(
        4 * n,
        [
            [i, n + i, 3 * n + i, 2 * n + i]
            if i != s
            else [n + i, 3 * n + i, 2 * n + i]
            for i in range(n)
        ],
    )
    T = rotate(
        4 * n,
        [[i, 2 * n + g[i]] for i in range(n)]
        + [[i + n, 3 * n + f[i]] for i in range(n)],
    )
    L = rotate(4 * n, [[i, n + pi[i]] for i in range(n)])
    D = mul(L, T, L, T)
    assert all(c(h) == n + 1 for h in (F, mul(F, D), mul(F, T)))
    R = tuple(rng.sample(range(4 * n), 4 * n))
    return tuple(mul(R, h, inv(R)) for h in [F, T, D])


def decode(F, T, D):
    n = len(T) // 4
    i = next(i for i, j in enumerate(F) if i == j)
    a = [i]
    b = []
    while True:
        j = D[i]
        b.append(j)
        i = F[F[F[j]]]
        if i == j:
            break
        a.append(i)
        assert len(a) <= n
    assert len(a) == len(b) == n
    b = b[-1:] + b[:-1]
    v = [F[x] for x in b]
    u = [F[x] for x in v]
    f = tuple(v.index(T[i]) for i in b)
    g = tuple(u.index(T[i]) for i in a)
    pi = tuple(b.index(D[i]) for i in a)
    J = mul(f, pi, inv(g))
    H = mul(f, inv(g))
    K = mul(H, J)
    order = [next(i for i, j in enumerate(J) if i == j)]
    while len(order) < n:
        order.append(K[order[-1]])
    R = tuple(order)
    return mul(inv(R), inv(f), R), mul(inv(R), J, R), mul(inv(R), H, R)


def word_tests(B, H, J, G, stats):
    n = len(B)
    k = n // 2
    words = [[(i + h) % n for h in range((H[G[i]] - i) % n)] for i in range(n)]
    xs = [reduce_word([j if j <= k else j - n for j in w]) for w in words]
    assert rank2(k, xs) == len(orbits(G, H)) - 1
    for zs in product(range(6), repeat=k):
        z = lift(zs, INV)
        u = [0]
        for x in z:
            u.append(MUL[INV[x]][u[-1]])
        assert not u.pop() and all(u[i] == u[H[i]] for i in range(n))
        w = tuple(MUL[INV[u[j]]][u[i]] for i, j in enumerate(inv(B)))
        assert pure(w, orbits(B) + orbits(mul(B, H)))
        for i, j in enumerate(G):
            right = walk(z[y] for y in words[i])
            assert right == MUL[u[i]][INV[u[j]]]
            assert (z[B[i]] == right) == (w[B[i]] == w[B[j]])
            stats["intervals"] += 1
            if right != walk(z[y] for y in reversed(words[i])):
                stats["order sensitive"] += 1


def main():
    rng = Random(7165)
    stats = Counter()
    for k in range(1, 4):
        n = 2 * k + 1
        K = tuple(range(1, n)) + (0,)
        J = tuple(-i % n for i in range(n))
        H = mul(K, J)
        for G in permutations(range(n)):
            if not (
                sum(i == j for i, j in enumerate(G)) == 1
                and G == inv(G)
                and prefix(G, K)
            ):
                continue
            if not any(
                all(j == (a - i) % n for i, j in enumerate(G)) for a in range(n)
            ):
                stats["other matchings"] += 1
            pairs = [w for w in orbits(G) if len(w) == 2]
            B0 = [0] * n
            for r, (i, j) in enumerate(pairs, 1):
                B0[i] = r
                B0[j] = n - r
            for h in signed(k, J):
                B = mul(h, B0)
                assert mul(inv(B), J, B) == G
                Q = mul(B, H)
                pi = mul(B, J, inv(Q))
                assert c(pi) == 1 and prefix(J, pi)
                if c(B) + c(Q) != k + 2 or len(orbits(B, H)) != 1:
                    continue
                assert decode(*anonymous(B, Q, J, rng)) == (B, J, H)
                stats["recoveries"] += 1
                if k < 3 or rng.randrange(11) == 0:
                    word_tests(B, H, J, G, stats)
    assert stats["other matchings"] and stats["order sensitive"]
    print(dict(stats))


if __name__ == "__main__":
    main()
