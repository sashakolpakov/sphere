"""Check the free-mother transpose and noncommuting contact labels."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_gap_assembly import restrict
from verify_register_first_return import hom
from verify_registration_blocks import rank
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def group_rows(U):
    m = len(U) // 2
    return [
        (i + 1,) + ((i - m + 1,) if i >= m else ()) + (-U[i] - 1,) for i in range(2 * m)
    ]


def arrow_rows(U):
    m = len(U) // 2
    rows = []
    for i in range(m):
        p = U[m + i]
        words = []
        while p < m:
            words.append(p + 1)
            p = U[p]
        rows.append((*words, p - m + 1, -i - 1))
    return rows


def check(U, stats):
    m = len(U) // 2
    A = range(m)
    J = cyc(2 * m, *[(i, m + i) for i in A])
    if o(U, J) > 1 or any(max(C) < m or min(C) >= m for C in orbs(U)):
        return
    dual = mul(J, inv(U), J)
    L = []
    for i in A:
        p = U[m + i]
        while p >= m:
            p = U[p]
        L.append(p)
    a = restrict(mul(J, U), A)
    x = restrict(U, A)
    y = restrict(U, range(m, 2 * m))
    q = mul(inv(a), x, y)
    words = [(L[i] + 1, x[i] + 1, -i - 1) for i in A]
    h = hom(m, words, {})
    assert h == hom(2 * m, group_rows(dual), {}) == hom(m, arrow_rows(U), {})
    stats["labels"] += 1
    if h > 1:
        stats["multiple"] += 1
    if c(q) + c(mul(J, U)) - c(a) + c(U) != m + 2:
        return
    if rank((1 << L[i]) ^ (1 << x[i]) ^ (1 << i) for i in A) < m:
        return
    assert h == hom(2 * m, group_rows(U), {})
    stats["plane"] += 1
    if h > 1:
        stats["nontrivial"] += 1
    if o(a, q) > 1:
        stats["needs fusions"] += 1


def square(K, Z, stats):
    n = len(K)
    Y = mul(K, K, inv(Z), inv(K))
    W = mul(inv(Y), Z)
    assert mul(inv(K), inv(K), Z, K) == mul(inv(K), inv(K), inv(K), inv(Y), K, K, K)
    if o(K, Z) > 1 or c(Y) + c(Z) + c(W) != n + 2:
        return
    if rank((1 << i) ^ (1 << K[i]) ^ (1 << Z[i]) for i in range(n)) < n:
        return

    def count(p, q):
        return hom(n, [(i + 1, p[i] + 1, -q[i] - 1) for i in range(n)], {})

    assert count(K, Z) == count(inv(K), inv(Z))
    assert o(Y, Z) == o(mul(inv(K), Z), W) == 1
    stats["square"] += 1


def main():
    stats = Counter()
    rng = Random(521)
    for m in range(1, 5):
        for U in permutations(range(2 * m)):
            check(U, stats)
    for n in range(2, 10):
        for _ in range(320):
            p = tuple(rng.sample(range(n), n))
            q = tuple(rng.sample(range(n), n))
            square(p, q, stats)
            if n <= 6:
                check(tuple(rng.sample(range(2 * n), 2 * n)), stats)
    assert all(stats[a] for a in ["nontrivial", "needs fusions", "square"])
    print(stats)


if __name__ == "__main__":
    main()
