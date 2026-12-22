"""Test the two exact covers, alternating cycle counts and transport trees."""

from collections import Counter
from itertools import combinations, product
from random import Random

from verify_basis_pinned import SYM, accepts, components, independent, joined, returns
from verify_cubic_generator_expansion import choose
from verify_intersecting_transpositions import build
from verify_two_hub_rotations import c, inv, mul, o, orbs, plane


def pairs(n, edges):
    d = [None] * n
    for i, j in edges:
        assert i != j and d[i] is None and d[j] is None
        d[i] = j
        d[j] = i
    assert None not in d
    return tuple(d)


def check(a, W, I, n, stats):
    k = c(a) - 1
    pin = len(a) - 1
    assert pin == 3 * k and W[pin] == pin
    nums = sorted(i for i in I if i < n)
    assert I == [i + j * n for j in range(3) for i in nums] + [3 * n]
    first = list(range(k))
    second = list(range(k, 2 * k))
    third = list(range(2 * k, 3 * k))
    X = first + second + [pin]
    size = len(X) + 1
    star = size - 1
    alpha, beta, gamma = (returns(a, J) for J in (first, second, third))
    assert (
        plane(alpha, beta)
        and o(alpha, beta) == 1
        and c(mul(alpha, inv(beta))) == c(gamma)
    )
    assert mul(gamma, gamma) == tuple(first)
    R = choose(a, W, stats)
    P = mul(a, inv(R))
    U, V, _ = build(a, W, R)
    N = len(a)
    z, w = 3 * N, 3 * N + 1
    names = {i + N * j for i in third for j in range(3)} | {z, w}
    words = set(range(N, 2 * N)) | {w}
    assert all(len(names.intersection(row)) == 1 for row in orbs(V))
    assert all(len(words.intersection(row)) == 1 for row in orbs(U))
    assert len(names & words) == k + 1
    sub = sorted(set(U) - names - words)
    assert len(sub) == 4 * k + 2
    even = sorted(len(row) // 2 for row in orbs(returns(U, sub), returns(V, sub)))
    assert len(even) == c(gamma) and sum(t % 2 for t in even) == 1
    assert sorted(t // 2 for t in even) == sorted(map(len, orbs(mul(alpha, inv(beta)))))
    stats["even components"] += len(even) - 1

    P0, R0 = (returns(f, X) + (star,) for f in (P, R))
    aX = returns(a, X) + (star,)
    sig, tau = (returns(f, third) for f in (P, R))
    assert all(sig[i] == i or tau[i] == i for i in first)
    assert mul(sig, tau) == gamma
    assert mul(P0, R0) == aX
    T = [inv(P0), tuple(range(size)), R0]
    arcs = [[(f[i], f[i + k]) for i in first] for f in T]
    pins = [f[2 * k] for f in T]
    M = [pairs(size, edges + [(p, star)]) for edges, p in zip(arcs, pins, strict=True)]
    assert o(*M) == 1
    p, r = k - c(sig), k - c(tau)
    assert o(M[0], M[1]) == p + 1
    assert o(M[1], M[2]) == r + 1
    assert o(M[0], M[2]) == c(gamma)
    assert p + r == k - c(gamma)
    for j, partial in ((0, sig), (2, tau)):
        assert len(T[j]) - c(T[j]) == k - (k - c(partial))
        assert size - c(mul(M[j], M[1])) == 2 * (size - c(T[j]))
        assert o(M[1], M[j], partial + tuple(range(k, size))) == 1

    lc = components(orbs(U))
    letter = [lc[N + i] for i in X]
    tag = [lc[N + i] for i in third]
    for j, p0 in enumerate(pins):
        assert letter[p0] == lc[j * N + pin]
    for i in first:
        for j, r0 in enumerate((sig[i], i, tau[i])):
            sites = [j * N + r0, j * N + r0 + k, j * N + r0 + 2 * k]
            x, y = arcs[j][r0]
            assert [lc[t] for t in sites] == [letter[x], letter[y], tag[i]]
            assert [V[t] for t in sites] == sites[1:] + sites[:1]
    if k <= 2:
        for assignment in product(SYM, repeat=2 * k + 1):
            g = [None] * c(U)
            for i, x in enumerate(letter):
                g[x] = assignment[i]
            products = [
                [mul(assignment[x], assignment[y]) for x, y in row] for row in arcs
            ]
            for i, x in enumerate(tag):
                g[x] = inv(products[1][i])
            g[lc[z]] = inv(assignment[pins[1]])
            ok = all(
                products[0][sig[i]] == products[1][i] == products[2][tau[i]]
                for i in first
            )
            ok &= mul(assignment[pins[0]], assignment[pins[2]]) == assignment[pins[1]]
            assert accepts(orbs(V), [g[lc[i]] for i in range(len(V))]) == ok
            stats["S3 checks"] += 1
    stats["charts"] += 1


def main():
    stats = Counter()
    rng = Random(171)
    for n in range(1, 8):
        t = tuple(range(1, n)) + (0,)
        done = set()
        for _ in range(450):
            A, B = (tuple(rng.sample(range(n), n)) for _ in range(2))
            C = list(range(n))
            idx = rng.sample(range(n), n)
            for i in range(0, n - 1, 2):
                x, y = idx[i : i + 2]
                if rng.randrange(3):
                    C[x], C[y] = y, x
            if any(
                o(f, g) != 1 or not plane(f, g) for f, g in ((A, B), (A, C), (B, C))
            ):
                A = B = t
                if not plane(A, C):
                    continue
            a, w = joined(A, B, C)
            labels = components(orbs(a))
            for sel in combinations(orbs(w), c(a)):
                if not independent([tuple(labels[i] for i in row) for row in sel]):
                    continue
                I = sorted(i for row in sel for i in row)
                key = returns(a, I), returns(w, I)
                if key not in done and max(map(len, orbs(key[0]))) <= 9:
                    check(*key, I, n, stats)
                    done.add(key)
                if len(done) >= 15:
                    break
            if len(done) >= 15:
                break
    assert stats["even components"]
    print(stats)


if __name__ == "__main__":
    main()
