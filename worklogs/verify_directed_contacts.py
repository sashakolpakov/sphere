"""Verify directed cuts via literal insertions on the paired-letter cycles."""

from collections import Counter, defaultdict
from itertools import permutations
from random import Random

from verify_gap_assembly import restrict
from verify_registration_blocks import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def J(m):
    return cyc(2 * m, *[(i, i + m) for i in range(m)])


def mixed(U):
    m = len(U) // 2
    return all(min(C) < m <= max(C) for C in orbs(U))


def null(U):
    m = len(U) // 2
    return 2 * m - rank(
        (1 << i) ^ (1 << U[i]) ^ ((1 << (i - m)) if i >= m else 0) for i in range(2 * m)
    )


def subs(U, outg, inc):
    m = len(U) // 2

    def C(Y):
        return outg.get(Y, [])

    def D(Z):
        return inc.get(Z, [])

    n = sum(map(len, outg.values())) + sum(map(len, inc.values()))
    I = list(range(m, m + n))
    L = list(range(m + n, m + 2 * n))

    def first(words):
        return cyc(m + 2 * n, *[[a for i in W for a in i] for W in words])

    A = first(
        [[[L[j] for j in C(Y)] + ([Y] if Y < m else []) for Y in w] for w in orbs(U)]
    )
    B = first(
        [
            [([Y - m] if Y >= m else []) + [L[j] for j in D(Y)] for Y in w]
            for w in orbs(U)
        ]
    )
    a = first(
        [
            [
                [I[j] for j in C(J(m)[Y])]
                + ([Y] if Y < m else [])
                + [I[j] for j in D(Y)]
                for Y in w
            ]
            for w in orbs(mul(J(m), U))
        ]
    )
    R = mul(A, B, inv(a))
    return restrict(R, I + L), R


def defect(R):
    n = len(R) // 2
    M = J(n)
    return (n + 2 * o(R, M) - c(R) - c(mul(R, M))) // 2


def contact(U):
    m = len(U) // 2
    B = restrict(U, range(m, 2 * m))
    a = restrict(mul(J(m), U), range(m))
    return mul(U, mul(B, inv(a)) + tuple(range(m, 2 * m)))


def num(U):
    m = len(U) // 2
    A = restrict(U, range(m))
    B = restrict(U, range(m, 2 * m))
    a = restrict(mul(J(m), U), range(m))
    return c(mul(A, B, inv(a))) + c(mul(J(m), U)) - c(a) + c(U) - m


def glue(U, V, C, D):
    m = len(U) // 2
    n = len(V) // 2
    s = sum(map(len, C.values()))
    h = m + n + s
    left = lambda i: i % m + (i // m) * h
    right = lambda i: i % n + (i // n) * h + m
    H = [
        tuple(a for i in w for a in ([j + m + n for j in C.get(i, [])] + [left(i)]))
        for w in orbs(U)
    ]
    K = [
        tuple(
            a for i in w for a in ([right(i)] + [j + h + m + n for j in D.get(i, [])])
        )
        for w in orbs(V)
    ]
    return cyc(2 * h, *H, *K)


def check(U, V, C, D, stats):
    m = len(U) // 2
    n = len(V) // 2
    l = sum(map(len, C.values()))
    M = J(l)
    A = glue(U, V, C, D)
    R = subs(U, C, {})[0]
    T0 = subs(V, {}, D)[0]
    T = mul(M, T0, M)
    dual = mul(J(n), inv(V), J(n))
    assert subs(dual, {J(n)[i]: w[::-1] for i, w in D.items()}, {})[0] == inv(T0)
    W = mul(R, M, T)
    assert num(A) == num(U) + num(V) + c(W) - c(R) - c(T) - l
    assert null(A) >= max(null(U), null(V))
    assert (null(A) == 0) == (null(U) == null(V) == 0)
    assert defect(R) <= defect(contact(U))
    assert defect(T) <= defect(contact(V))
    stats["insertions"] += 1
    if null(A) or o(A, J(m + n + l)) > 1 or num(A) != 2:
        return
    u, v = o(U, J(m)), o(V, J(n))
    a, b = o(R, M), o(T, M)
    e = o(R, T, M)
    assert not defect(contact(U)) and not defect(contact(V))
    assert c(mul(R, M)) + l + c(mul(M, T)) + c(W) == 4 * l + 2 * e
    assert e == 1 + a + b - u - v
    assert o(mul(R, M), T) == e + c(T) - b
    assert o(R, mul(M, T)) == e + c(R) - a
    stats["passing"] += 1
    if any(len(z) > 1 for z in [*C.values(), *D.values()]):
        stats["parallel"] += 1
    if e > 1:
        stats["multiple tuples"] += 1
    if u == v == 1:
        assert a == b == e == 1
        assert c(W) + c(mul(inv(W), R)) == 2 * l + c(R)
        assert T == mul(M, inv(R), W)
        # Recover the alignment from one image.
        images = {0: M[0]}
        todo = [0]
        for p in todo:
            for f, g in [(M, M), (T, T0)]:
                if f[p] not in images:
                    images[f[p]] = g[images[p]]
                    todo.append(f[p])
        assert tuple(images[i] for i in range(2 * l)) == M
        stats["connected"] += 1


def main():
    rng = Random(987)
    pool = [U for m in range(1, 4) for U in permutations(range(2 * m)) if mixed(U)]
    good = [U for U in pool if not null(U) and not defect(contact(U))]
    stats = Counter()
    for U in pool:
        m = len(U) // 2
        assert subs(U, {i + m: [i] for i in range(m)}, {})[0] == contact(U)
        H = subs(U, {i: [i] for i in range(2 * m)}, {})[0]
        assert defect(H) == defect(contact(U))
        assert o(H, J(2 * m)) == o(contact(U), J(m))
        stats["expanded"] += 1

    def sample(t, l):
        c = defaultdict(list)
        for i in rng.sample(range(l), l):
            c[rng.randrange(t)].append(i)
        return c

    for _ in range(3500):
        U, V = rng.choices(rng.choice([pool, good]), k=2)
        l = rng.randrange(1, 7)
        check(U, V, sample(len(U), l), sample(len(V), l), stats)

    # Several components and repeated contacts.
    for m in range(1, 4):
        U = J(m)
        for n in range(1, 4):
            V = J(n)
            for l in range(m + n - 1, m + n + 3):
                for _ in range(70):
                    check(U, V, sample(len(U), l), sample(len(V), l), stats)
    print(stats)


if __name__ == "__main__":
    main()
