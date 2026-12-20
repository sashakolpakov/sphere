"""Exact checks for an-orthogonal-matrix-on-two-cubic-permutations.md."""

from math import prod
from random import Random

from verify_alternating_register_layers import cycles
from verify_signed_klein_response import inverse
from verify_two_cubic_banks import det, dot
from verify_uniform_eight_cycle import inv, mul, perm


def transpose(a):
    return [list(row) for row in zip(*a, strict=True)]


def mm(*args):
    product = args[0]
    for a in args[1:]:
        cols = transpose(a)
        product = [[dot(row, col) for col in cols] for row in product]
    return product


def diag(values):
    return [[v * (i == j) for j in range(len(values))] for i, v in enumerate(values)]


def add(a, b, t=1):
    return [
        [x + t * y for x, y in zip(row, col, strict=True)]
        for row, col in zip(a, b, strict=True)
    ]


def check(a, b, k):
    n = len(k)
    assert mul(a, a, a) == mul(b, b, b) == perm(n)
    # Exponent matrix read directly from the two label equations.
    direct = [[0] * (2 * n) for _ in range(2 * n)]
    for i in range(n):
        direct[i][n + k[i]] += 1
        direct[i][inv(a)[i]] -= 1
        direct[i][a[i]] -= 1
        direct[n + i][i] += 1
        direct[n + i][n + b[i]] -= 1
        direct[n + i][n + inv(b)[i]] -= 1

    above, below = cycles(a), cycles(b)
    orbits = above + [[j + n for j in cyc] for cyc in below]
    eps = [1] * len(above) + [-1] * len(below)
    q = len(orbits)
    weights = [3 // len(cyc) for cyc in orbits]
    level = diag(weights)
    e = [[int(i in cyc) for cyc in orbits] for i in range(2 * n)]
    d = diag([1] * (2 * n))
    for i in range(n):
        d[i][n + k[i]] += 1
        d[n + i][i] += 1
    update = mm(e, level, transpose(e))
    m = add(d, update, -1)
    assert m == direct
    h = det(m)
    assert h % 3 == 0
    incidence = [
        [eps[j] * sum(i % n in row for i in cyc) for j, cyc in enumerate(orbits)]
        for row in cycles(k)
    ]
    p = len(incidence)
    gram = mm(incidence, level, transpose(incidence))
    assert bool(h) == bool(det(gram))
    if not h:
        return h

    eye = diag([1] * q)
    o = add(diag([2] * q), mm(transpose(e), inverse(m), e, level))
    assert mm(transpose(o), level, o) == level
    assert mm([[1] * q, eps], o) == [[-1] * q, eps]
    assert mm(o, transpose(incidence)) == transpose(incidence)
    # Replace zero eigenvalues by ones on the weighted fixed subspace.
    projection = mm(transpose(incidence), inverse(gram), incidence, level)
    diff = add(eye, o, -1)
    leading = det(add(diff, projection))
    assert leading and h * leading == det(gram)
    assert leading <= 2 ** (q - p)
    for t in (-1, 2):
        assert det(add(d, update, -t)) == h * det(add(diag([t] * q), diff, t - 1))

    if h == 3:
        assert all(x in (-1, 0) for row in o for x in row)
        image = [row.index(-1) for row in transpose(o)]
        assert sorted(image) == list(range(q))
        for i, j in enumerate(image):
            assert eps[i] == -eps[j] and weights[i] == weights[j]
            assert all(row[i] == -row[j] for row in incidence)
        reps = [cyc[0] for cyc in cycles(image)]
        assert len(reps) == p
        assert det([[row[i] for i in reps] for row in incidence]) == 1
        assert prod(weights[i] for i in reps) == 3
        fixed = {i for i in range(n) if i in (a[i], b[i])}
        assert fixed and any(fixed <= set(cyc) for cyc in cycles(k))
    return h


def main():
    one = perm(1)
    assert check(one, one, one) == 3
    a = perm(4, [0, 1, 2])
    b = perm(4, [0, 2, 3])
    assert check(a, b, perm(4, [1, 2, 3])) == 3
    t = perm(3, [0, 1, 2])
    assert check(t, t, perm(3)) == 0
    assert check(t, inv(t), t) > 3
    rng = Random(1889)
    orders = set()
    for n in range(2, 10):

        def cubic(n):
            sites = rng.sample(range(n), n)
            return perm(n, *(sites[i : i + 3] for i in range(0, n - 2, 3)))

        for _ in range(5):
            a, b = cubic(n), cubic(n)
            for k in (mul(inv(b), a), tuple(rng.sample(range(n), n))):
                orders.add(check(a, b, k))
    assert 0 in orders and len(orders) > 5
    print("Labels, rank, orthogonality, fixed spaces and determinant identity checked.")
    print("Two explicit order-three abelianizations checked, including mixed weights.")


if __name__ == "__main__":
    main()
