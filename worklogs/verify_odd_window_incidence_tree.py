"""Exact checks of the odd-window incidence matrix and its displacement space."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from random import Random

from verify_three_letter_square_root import c, inv, mul, orbits


def transpose(a):
    return [list(col) for col in zip(*a)]


def times(*terms):
    a = terms[0]
    for b in terms[1:]:
        a = [
            [sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b)]
            for row in a
        ]
    return a


def sub(a, b):
    return [
        [x - y for x, y in zip(u, v, strict=True)] for u, v in zip(a, b, strict=True)
    ]


def perm_matrix(p):
    return [[int(j == i) for j in range(len(p))] for i in p]


def gauss(a, need_inverse=False):
    n = len(a)
    rows = [list(map(Fraction, row)) for row in a]
    if need_inverse:
        for i, row in enumerate(rows):
            row.extend(int(j == i) for j in range(n))
    det = 1
    r = 0
    for j in range(len(a[0])):
        i = next((i for i in range(r, n) if rows[i][j]), None)
        if i is None:
            continue
        if i != r:
            rows[i], rows[r] = rows[r], rows[i]
            det = -det
        z = rows[r][j]
        det *= z
        rows[r] = [v / z for v in rows[r]]
        for i in range(n):
            if i == r or not rows[i][j]:
                continue
            rows[i] = [
                v - rows[i][j] * w for v, w in zip(rows[i], rows[r], strict=True)
            ]
        r += 1
    return r, det if r == n else 0, [row[n:] for row in rows] if need_inverse else None


def indicator(cycles, n):
    return [[int(i in f) for f in cycles] for i in range(n)]


def check_perm(P, Q, K, T, cuts, stats):
    n = len(P)
    X = []
    keep = [f for f in orbits(T) if set(f).isdisjoint(cuts)]
    for i in range(n):
        X.append([int(K[i] in f) - int(i in f) for f in keep])
    s = len(keep)
    if s == 0:
        return
    eye = perm_matrix(range(n))
    A = sub(eye, perm_matrix(P))
    AX = times(A, X)
    lam = times(transpose(X), AX)
    rank, det, li = gauss(lam, True)
    assert abs(det) == 1 and rank == s
    stats["positive dimension"] += 1
    star = sub(eye, times(AX, transpose(li), transpose(AX)))
    assert times(star, transpose(star)) == eye
    assert all(set(row) <= {0, 1} and sum(row) == 1 for row in star)
    assert times(star, X) == times(perm_matrix(P), X)
    labels = {tuple(x) for x in X}
    z0 = [list(x) for x in sorted(labels)]
    Z = [[int(row == u) for u in z0] for row in X]
    zax = times(transpose(Z), AX)
    neg = [zax[z0.index([-x for x in u])] for u in z0]
    assert gauss([a + b for a, b in zip(zax, neg, strict=True)])[0] == 2 * s
    assert n - c(mul(P, Q)) == 2 * s
    if star != perm_matrix(P):
        stats["changed permutation"] += 1


def check(T, W, I, stats):
    n = len(T)
    K = tuple(i ^ 1 for i in range(n))
    P = mul(W, K)
    Q = mul(K, P, K)
    a = len(orbits(T, K))
    b = len(orbits(T, P, Q))
    b0 = len(orbits(T, Q))
    t = c(T)
    if len(orbits(T, K, W)) != 1:
        return
    cut = sorted(I)
    raw = tuple(range(3 * n + len(cut)))
    d = list(raw)
    j = list(raw)
    for i in range(n):
        j[i] = n + K[i]
        j[n + i] = 2 * n + K[i]
        j[2 * n + i] = i
        d[i] = n + i
        d[n + i] = T[i]
        d[2 * n + i] = 2 * n + W[i]
    for i, k in enumerate(cut):
        d[n + k] = 3 * n + i
        d[3 * n + i] = T[k]
    assert len(orbits(d, j)) == 1
    L = mul(inv(d), j)
    M = mul(d, j)
    H = mul(d, d)
    assert c(H) == 2 * t + c(mul(P, Q)) - len(cut)
    assert c(L) == c(K) + c(mul(T, Q))
    assert c(M) == c(mul(T, K)) + c(P)
    if c(L) + c(M) + c(H) != len(raw) + 2:
        return
    stats["cycle equality"] += 1
    rows = [[0] * len(raw) for _ in raw]
    for i in raw:
        if j[i] == i:
            rows[i][i] = 1
        else:
            rows[i][d[i]] += 1
            rows[i][j[i]] -= 1
            rows[i][j[j[i]]] -= 1
    if abs(gauss(rows)[1]) != 1:
        return
    stats["passes"] += 1
    if a > 1:
        stats["several A"] += 1
    if b > 1:
        stats["several B"] += 1
    assert len(orbits(L, M)) == 1
    assert len(cut) == a + b - 1
    assert t + c(K) + c(mul(T, K)) == n + 2 * a
    assert t + c(mul(P, Q)) + c(mul(T, Q)) + c(P) == 2 * n + 2 * b
    check_perm(P, Q, K, T, I, stats)
    assert a + b0 == t + 1
    assert t + c(Q) + c(mul(T, Q)) == n + 2 * b0


def main():
    stats = Counter()
    for n in [2, 4]:
        seq = list(permutations(range(n)))
        for T in seq:
            for W in seq:
                for cuts in product(*([None] + q for q in orbits(T))):
                    check(T, W, set(cuts) - {None}, stats)
    rng = Random(63)
    for n in [6, 8, 10]:
        K = tuple(i ^ 1 for i in range(n))
        for _ in range(300):
            T = tuple(rng.sample(range(n), n))
            W = tuple(rng.sample(range(n), n))
            cuts = set()
            for f in orbits(T):
                if rng.randrange(2):
                    cuts.add(rng.choice(f))
            check(T, W, cuts, stats)
            if len(orbits(T, K)) == 1:
                check(T, K, {f[0] for f in orbits(T)}, stats)
    print(dict(stats))
    assert stats["positive dimension"] and stats["several A"] and stats["several B"]


if __name__ == "__main__":
    main()
