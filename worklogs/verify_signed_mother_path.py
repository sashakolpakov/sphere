"""Check signed lists against square arrows, allowing arbitrary cycle types of K."""

from itertools import permutations, product
from random import Random

from verify_register_first_return import hom
from verify_signed_dual_pair import rank
from verify_ternary_clock import word
from verify_two_hub_rotations import c, cyc, inv, mul, o
from verify_universal_six_pair_line import reduce_word


def transport(s):
    k = len(s)
    d = 2 * k + 1
    X = tuple(-j % d for j in range(d))
    Y = tuple((-1 - j) % d for j in range(d))
    T = cyc(d, tuple(range(d)))
    P = tuple(j % d for j in (*s, 0, *(-i for i in reversed(s))))
    K = inv(P)
    Z = mul(X, K)
    assert mul(K, X, P) == Y and mul(K, K) == mul(Y, K, Z)
    assert mul(X, Y) == T and inv(Z) == mul(P, X) and inv(mul(Y, Z)) == mul(P, T)
    assert c(Y) + c(Z) + c(mul(Y, Z)) - d == c(mul(P, X)) + c(mul(P, T)) - k
    return X, Y, K, Z


def recover(y, k, z):
    d = len(y)
    x = mul(k, inv(z))
    t = mul(x, y)
    base = next(i for i, j in enumerate(x) if i == j)
    numbering = [base]
    for _ in range(1, d):
        numbering.append(t[numbering[-1]])
    assert len(set(numbering)) == d
    p = mul(inv(numbering), inv(k), numbering)
    return tuple((i if i <= d // 2 else i - d) for i in p[: d // 2])


def check(s, rng):
    k = len(s)
    d = 2 * k + 1
    X, Y, K, Z = transport(s)
    indices = list(range(d))
    rng.shuffle(indices)
    assert recover(*(mul(indices, v, inv(indices)) for v in (Y, K, Z))) == s
    a = [()] + [(i,) for i in range(1, k + 1)] + [(-i,) for i in range(k, 0, -1)]
    rows = []
    A = []
    for i, l in enumerate(s, 1):
        row = ((i - 1,) if i > 1 else ()) + (l, i)
        rows.append(row)
        assert word(X, K, l % d, a) == reduce_word(row)
        A.append([row.count(j) - row.count(-j) for j in range(1, k + 1)])
    nonsingular = rank(A, 2) == k
    if nonsingular:
        assert o(Y, Z) == 1
    if k <= 6:
        assert nonsingular == all(
            any(
                ((u >> (i - 1)) ^ (u >> i) ^ (u >> abs(l))) & 1
                for i, l in enumerate(s, 1)
            )
            for u in range(2, 1 << (k + 1), 2)
        )
    if k <= 4:
        square = [(j + 1, K[j] + 1, -Z[j] - 1) for j in range(d)]
        assert hom(k, rows, {}) == hom(d, square, {})


def main():
    rng = Random(1433)
    for k in range(1, 5):
        for p in permutations(range(1, k + 1)):
            for signs in product([1, -1], repeat=k):
                check(tuple(x * y for x, y in zip(p, signs)), rng)
    for k in (5, 6, 7, 10, 20, 51):
        for _ in range(30):
            check(
                tuple(rng.choice([-i, i]) for i in rng.sample(range(1, k + 1), k)), rng
            )
    print("Signed path, renaming, square words, binary kernels and S3 labels agree")


if __name__ == "__main__":
    main()
