"""Check mixed vector identities and the modular descent on explicit roots."""

from collections import Counter
from itertools import product


def compose(p, q):
    return tuple(p[x] for x in q)


def inverse(p):
    out = list(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def square(q, y, z):
    return compose(q, q) == compose(y, compose(q, z))


def rank(d, z, p):
    n = len(d)
    rows = [[0] * n for _ in d]
    for i, j in enumerate(d):
        rows[i][i] += 1
        rows[i][j] += 1
        rows[i][z[i]] -= 1
    h = 0
    for j in range(n):
        pivot = next((i for i in range(h, n) if rows[i][j] % p), None)
        if pivot is None:
            continue
        rows[h], rows[pivot] = rows[pivot], rows[h]
        u = pow(rows[h][j], -1, p)
        for i in range(h + 1, n):
            v = u * rows[i][j] % p
            rows[i] = [(a - v * b) % p for a, b in zip(rows[i], rows[h])]
        h += 1
    return h


def canonical(y, z):
    guess = tuple(range(len(y)))
    for _ in range(len(y) + 1):
        new = compose(y, compose(guess, compose(z, inverse(guess))))
        if new == guess:
            assert square(guess, y, z)
            return guess
        guess = new
    raise AssertionError("test image did not stabilize")


def projection(d, z, labels, q, y):
    # w_i=e_{pi(Di)}-e_{q pi(i)}; check (1) using signed counts.
    for i in range(len(d)):
        a = Counter([q[labels[d[i]]], labels[d[d[i]]], y[q[labels[z[i]]]]])
        b = Counter([q[q[labels[i]]], q[labels[d[i]]], y[labels[d[z[i]]]]])
        assert a == b


def primary():
    # The order-two coefficients also have two 3-cycle roots outside their group.
    y = z = (1, 0, 2)
    q = canonical(y, z)
    assert q == (0, 1, 2) and rank(q, z, 2) == 3
    for d in [(1, 2, 0), (2, 0, 1)]:
        assert square(d, y, z) and rank(d, z, 2) < 3
        projection(d, z, (0, 1, 2), q, y)

    # Two noncommuting coefficients of a dihedral 2-group.
    y, z = (1, 2, 3, 0), (0, 3, 2, 1)
    assert compose(y, z) != compose(z, y)
    q = canonical(y, z)
    assert rank(q, z, 2) == 4


def block_lifts():
    # The block group S3 has mixed order; its setwise stabilizers act on a
    # two-point fibre by translations. Preserve the common quotient action.
    qb, yb = (1, 2, 0), (1, 0, 2)

    def lift(g, shifts):
        return tuple(2 * g[i] + (x ^ shifts[i]) for i in range(3) for x in range(2))

    q, y = lift(qb, (1, 1, 0)), lift(yb, (1, 0, 0))
    z = compose(inverse(q), compose(inverse(y), compose(q, q)))
    assert square(q, y, z)
    for twists in product(range(2), repeat=3):
        d = lift(qb, twists)
        if not square(d, y, z):
            continue
        if rank(d, z, 2) == len(d):
            assert d == q
        w = [(d[i] % 2) ^ (q[i] % 2) for i in range(6)]
        assert all(w[i] ^ w[d[i]] == w[z[i]] for i in range(6))


def mixing():
    # Two distinct rigid roots of one square; their natural-vector mixed
    # equation is exact over Z. Project the two along a duplicate index to
    # a nilpotent factor, with a separate two-sheet coordinate.
    y = (1, 5, 4, 3, 2, 0)
    z = (0, 2, 3, 4, 5, 1)
    d, q = (2, 0, 4, 1, 5, 3), (4, 3, 5, 0, 2, 1)
    assert square(q, y, z) and square(d, y, z)
    projection(d, z, tuple(range(6)), q, y)

    def times(p, b):
        return tuple(2 * i + (x ^ b) for i in p for x in range(2))

    yy, zz, dd = times(y, 1), times(z, 0), times(d, 1)
    assert square(dd, yy, zz)
    labels = tuple(i % 2 for i in range(12))
    on_two = canonical((1, 0), (0, 1))
    projection(dd, zz, labels, on_two, (1, 0))
    assert all(labels[dd[i]] == on_two[labels[i]] for i in range(12))


if __name__ == "__main__":
    primary()
    block_lifts()
    mixing()
    print("Verified mixed vectors, nilpotent fixed points and the relative block test.")
