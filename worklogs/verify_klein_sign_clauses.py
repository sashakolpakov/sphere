"""Verify the two binary spaces and the cycle test for a signed permutation."""

from itertools import product
from random import Random

from verify_two_cubic_banks import det
from verify_two_square_powers import power
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def data(s, q):
    n = len(q)
    a = tuple(q) + tuple(n + (q[(i - s) % n] + s - 1) % n for i in range(n))
    d = tuple((i + n) % (n * 2) for i in range(2 * n))
    lr = list(zip(range(n), (n + (i + s) % n for i in range(n))))
    return a, d, lr


def mat(s, q, mask):
    n = len(q)
    return [
        [
            sum((i + t) % n == j for t in range(s))
            + (1 if mask >> i & 1 else -1)
            * sum((q[i] + t) % n == j for t in range(s - 1))
            for j in range(n)
        ]
        for i in range(n)
    ]


def reduce(basis, x, tag):
    while x and (r := x.bit_length() - 1) in basis:
        y, t = basis[r]
        x ^= y
        tag ^= t
    return x, tag


def states(p, lr):
    # Represent f by a bit per name. Track row dependences in the transpose.
    basis = {}
    out = []
    for i in range(len(p)):
        col = sum(
            ((int(i == a) + int(i == b) + int(i == p[a]) + int(i == p[b])) % 2) << j
            for j, (a, b) in enumerate(lr)
        )
        rem, f = reduce(basis, col, 1 << i)
        if rem:
            basis[rem.bit_length() - 1] = rem, f
            continue
        v = 0
        for j, (a, b) in enumerate(lr):
            x, y, r, t = [f >> u & 1 for u in (a, b, p[a], p[b])]
            assert x ^ y == r ^ t
            v |= (x ^ y) << (2 * j)
            v |= (x ^ r) << (2 * j + 1)
        out.append(v)
    assert len(out) == len(lr) + 1
    return out


def clauses(u, d, lr):
    n = len(lr)
    basis = {}
    for a, p in enumerate((u, mul(d, u))):
        for v in states(p, lr):
            rem, b = reduce(basis, v, v if a == 0 else 0)
            if rem:
                basis[rem.bit_length() - 1] = rem, b
            else:
                assert not b
    assert len(basis) == 2 * n
    bad = []
    for j, beta in product(range(n), range(2)):
        rem, v = reduce(basis, (1 + 2 * beta) << (2 * j), 0)
        assert not rem
        for i, alpha in product(range(n), range(2)):
            if ((v >> (2 * i)) & 3) not in (0, 1 + 2 * alpha):
                bad.append((i, alpha, j, beta))
    return bad


def verify(s, q, masks):
    n = len(q)
    u, d, lr = data(s, q)
    bad = clauses(u, d, lr)
    good = set()
    for mask in masks:
        ok = all((mask >> i & 1) != a or (mask >> j & 1) != b for i, a, j, b in bad)
        b = mul(u, perm(n * 2, *[row for i, row in enumerate(lr) if mask >> i & 1]))
        assert transitive(b, d)
        assert ok == (cycles(b) + cycles(mul(d, b)) == n + 2)
        if ok:
            good.add(mask)
        # Check labels as freely signed words, including the reversed copy.
        x = tuple((i + 1) % n for i in range(n)) + tuple(
            n + (i - 1) % n for i in range(n)
        )
        p = inv(b)
        assert mul(power(x, s), p) == mul(d, p, d, power(x, s - 1))
        for i in range(n):
            j = mul(d, b)[i]
            letters = []
            for _ in range(s - 1):
                j = inv(x)[j]
                letters.append(-1 - j if j < n else 1 + (j - n - 1) % n)
            expected = [(q[i] + t) % n + 1 for t in range(s - 1)]
            if mask >> i & 1:
                expected = [-w for w in reversed(expected)]
            assert letters == expected
            assert d[j] == mul(d, b)[n + (i + s) % n]
    return good


def main():
    assert verify(2, (2, 3, 0, 1), range(16)) == {5, 7, 10, 11, 13, 14, 15}
    rng = Random(4401)
    batches = 0
    for n, s in product((3, 4, 5, 6, 7, 8, 11, 17), range(2, 9)):
        for q in [tuple(range(n)), *(tuple(rng.sample(range(n), n)) for _ in range(5))]:
            if det(mat(s, q, 0)) % 2 == 0:
                continue
            verify(
                s,
                q,
                range(1 << n)
                if n <= 6
                else [0, (1 << n) - 1] + [rng.randrange(1 << n) for _ in range(7)],
            )
            batches += 1
    print("Signed word and binary clause comparisons", batches)


if __name__ == "__main__":
    main()
