"""Check the signed-window transfer, including ordered products in S3."""

from collections import Counter
from itertools import permutations, product
from math import gcd
from random import Random

from verify_extra_word_ranks import c, clock, inv, mul, orbits, rank
from verify_three_bank_positive_conjugator import INV, MUL, pure


def lift(vals, inverse):
    return (0, *vals, *(inverse[v] for v in reversed(vals)))


def signed(k, J):
    for perm in permutations(range(1, k + 1)):
        for flips in product(range(2), repeat=k):
            yield lift([J[v] if f else v for v, f in zip(perm, flips, strict=True)], J)


def walk(term):
    a = 0
    for t in term:
        a = MUL[a][t]
    return a


def restore(P, Q, E, x0):
    n = len(P)
    bank = [None] * n
    bank[x0] = 0
    queue = [x0]
    for v in queue:
        for w, b in ((P[v], 1 - bank[v]), (Q[v], bank[v])):
            if bank[w] is None:
                bank[w] = b
                queue.append(w)
            assert bank[w] == b
    assert None not in bank
    mate = mul(inv(Q), P)
    x = [next(i for i in range(n) if not bank[i] and E[i] == i)]
    for _ in range(n // 2 - 1):
        x.append(mate[Q[mate[E[x[-1]]]]])
    assert len(set(x)) == n // 2 and not any(bank[i] for i in x)
    r = (1 - x.index(mate[E[mate[x[0]]]])) % len(x)
    return r, tuple(x.index(Q[x[i - r]]) for i in range(len(x)))


def words(T, B, r, H, P, Q, E, old, stats):
    m, k = len(T), len(T) // 2
    lists = orbits(P) + orbits(Q)
    bi = inv(B)
    solutions = set()
    for letters in product(range(6), repeat=k):
        z = lift(letters, INV)
        u = [0]
        for v in z:
            u.append(MUL[INV[v]][u[-1]])
        assert not u.pop() and all(u[i] == u[H[i]] for i in range(m))
        w = tuple(
            MUL[INV[u[i]]][u[j]]
            for i, j in zip((*bi, *H), (*range(m), *range(m)), strict=True)
        )
        assert pure(w, lists)
        eq = [
            z[T[i]] == walk(z[j % m] for j in range(i - r, i + r + 1)) for i in range(m)
        ]
        assert eq[0] and eq[1 : k + 1] == eq[:k:-1]
        if old is not None:
            a = [INV[v] for v in z]
            assert all(eq) == all(
                not walk((a[i], a[old[i]], a[i + 1])) for i in range(k)
            )
        assert all(eq) == all(w[E[j]] == w[j] for j in range(2 * m))
        if all(eq):
            solutions.add(tuple(u))
            stats["noncommuting"] += int(
                any(MUL[i][j] != MUL[j][i] for i in z for j in z)
            )

    if m <= 5:
        direct = set()
        for tail in product(range(6), repeat=m - 1):
            u = (0, *tail)
            w = tuple(
                MUL[INV[u[i]]][u[j]]
                for i, j in zip((*bi, *H), (*range(m), *range(m)), strict=True)
            )
            if all(w[E[j]] == w[j] for j in range(2 * m)):
                direct.add(u)
        assert direct == solutions
        if c(P) + c(Q) == c(E) + 1 and len(orbits(P, Q)) == 1:
            raw = 0
            components = orbits(E)
            for values in product(range(6), repeat=c(E)):
                w = [0] * (2 * m)
                for g, block in zip(values, components, strict=True):
                    for i in block:
                        w[i] = g
                raw += pure(w, lists)
            assert raw == len(solutions)
            stats["raw S3"] += 1


def check(T, r, J, K, stats, rng):
    m, k = len(T), len(T) // 2
    shift = lambda t: tuple((i + t) % m for i in range(m))
    H, F, B = mul(K, J), mul(shift(1 - r), J), mul(T, shift(r))
    old = None
    if 2 * r == m + 1:
        old = mul(J, B)
        assert old == (*old[:k], 0, *(J[v] for v in reversed(old[:k])))
        assert c(B) == c(mul(old, J)) and c(mul(B, H)) == c(mul(old, K))
    P = tuple(i + m for i in H) + B
    Q = B + tuple(i + m for i in H)
    E = J + tuple(i + m for i in F)
    assert mul(inv(Q), P) == tuple(range(m, 2 * m)) + tuple(range(m))
    Q2 = mul(E, Q, E)
    assert mul(inv(Q2), P) == tuple(i + m for i in shift(-2 * r)) + shift(2 * r)
    assert c(mul(P, E, inv(Q))) == gcd(1 - r, m)
    assert c(E) == m + 1 and c(P) + c(Q) == c(B) + c(mul(B, H)) + k + 1
    assert len(orbits(P, Q)) == len(orbits(B, H))
    stats["tables"] += 1
    words(T, B, r, H, P, Q, E, old, stats)
    if c(B) + c(mul(B, H)) != k + 2:
        return
    for V in (Q, Q2):
        assert c(P) + c(V) + c(mul(inv(V), P)) == 2 * m + 2

    def sign(i, j):
        return int(i == j) - int(i == J[j])

    mat = [
        [
            sign(T[i], j) - sum(sign(v % m, j) for v in range(i - r, i + r + 1))
            for j in range(1, k + 1)
        ]
        for i in range(1, k + 1)
    ]
    for p in (2, 3, 5):
        defect = k - rank(mat, p)
        assert defect >= len(orbits(P, Q)) - 1
        if len(orbits(P, Q)) == 1:
            for V in (Q, Q2):
                rows = [
                    [len(set(a) & set(b)) for b in orbits(E)]
                    for a in orbits(P) + orbits(V)
                ]
                assert c(E) - rank(rows, p) == defect
            assert defect >= len(orbits(P, Q2)) - 1
    if len(orbits(P, Q)) == 1:
        names = tuple(rng.sample(range(2 * m), 2 * m))
        assert restore(*(mul(names, V, inv(names)) for V in (P, Q, E)), names[0]) == (
            r,
            T,
        )
        stats["recoveries"] += 1


def main():
    rng, stats = Random(101), Counter()
    for m in (3, 5, 7):
        J = tuple(-i % m for i in range(m))
        for r in range(1, m):
            if gcd(r, m) == 1:
                for T in signed(m // 2, J):
                    check(T, r, J, clock(m), stats, rng)
    assert stats["noncommuting"] and stats["raw S3"] and stats["recoveries"]
    print(dict(stats))


if __name__ == "__main__":
    main()
