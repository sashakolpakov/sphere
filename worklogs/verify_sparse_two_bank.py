"""Verify the two-bank registration, its rational products and both reconstructions."""

from itertools import product
from random import Random

from verify_alternating_paired_products import back, read, table
from verify_paired_activations import det
from verify_positive_three_letter_return import cycles, inv, mul, orbits, perm
from verify_primitive_coset_slopes import plane, squares, word


def chart(A, K):
    # Last time = d in zero-based indexing.
    d, n = len(A) - 1, len(A[0])
    tau = A[-1]
    B = [mul(inv(tau), a) for a in A]
    changes = [mul(b, inv(a)) for a, b in zip(B, B[1:] + B[:1], strict=True)]
    assert cycles(tau) == 1 and A[0][0] == 0
    assert len(list(orbits(*changes))) == 1
    assert sum(n - cycles(x) for x in changes) == 2 * n - 2
    N = 2 * n * (d + 1)

    def slot(s, i):
        return 2 * ((s % (d + 1)) * n + i)

    r, p = [-1] * N, [-1] * N
    slopes = {}
    for s, a in enumerate(A):
        for i in range(n):
            j = slot(s, i)
            r[j], r[j + 1] = slot(s + 1, i), 1 + slot(s - 1, i)
            p[j] = 1 + slot(s, a[i])
            p[1 + slot(s, a[i] if s == d else i)] = j
    p[0], p[1] = 0, 1
    assert plane(r, p)
    for c in orbits(p):
        s, i = divmod(c[0] // 2, n)
        if s == 0 and i == 0:
            assert len(c) == 1
            slopes[c[0]] = (int(c[0] == 0), 1)
        elif s == d:
            slopes[c[0]] = (1, int(slot(d, 0) not in c))
        else:
            u, v = K[s][i]
            assert all(K[s][j // 2 % n] == (u, v) for j in c if j % 2 == 0)
            slopes[c[0]] = (u + len(c) // 2 * v, v)
    return r, p, slopes, slot


def lift(A, z, D, slot):
    d, n = len(D), len(z)
    final = [None] * n
    final[0] = read(row[0] for row in D)
    i = 0
    prev = inv(A[-1])
    for _ in range(n - 1):
        final[prev[i]] = table[final[i]][back[z[i]]]
        i = prev[i]
    x = [None] * (2 * n * (d + 1))
    u = final
    for s in range(d + 1):
        for i in range(n):
            x[slot(s, i)] = u[i]
            x[slot(s - 1, i) + 1] = table[z[i]][back[u[i]]]
        if s == d:
            break
        u = [table[v][w] for v, w in zip(u, D[s], strict=True)]
        if s == 0:
            u[0] = 0
    assert u == final
    return x


def lower(A, x, slot):
    n = len(A[0])
    z = [0] + [table[x[slot(-1, i) + 1]][x[slot(0, i)]] for i in range(1, n)]
    D = [
        [table[back[x[slot(s, i)]]][x[slot(s + 1, i)]] for i in range(n)]
        for s in range(len(A) - 1)
    ]
    D[0][0] = 0
    return z, D


def test_model(A, K, z, D):
    r, p, slopes, slot = chart(A, K)
    x = lift(A, z, D, slot)
    assert squares(r, p, x)
    assert lower(A, x, slot) == (z, D)
    assert all(word(r, x, c, *slopes[c[0]]) == 0 for c in orbits(p))
    return x


def determinant(A, K):
    r, p, slopes, _ = chart(A, K)
    M = []
    for orbit in orbits(p):
        for j in orbit[1:]:
            row = [0] * len(r)
            for k, t in [(j, 1), (r[p[j]], 1), (r[j], -1), (p[j], -1)]:
                row[k] += t
            M.append(row)
        j = orbit[0]
        a, b = slopes[j]
        row = [b * int(i in orbit) for i in range(len(r))]
        row[r[j]] += a
        row[j] -= a
        M.append(row)
    return abs(det(M))


def example(k, h):
    n = 2 * k + 2
    a = perm(n, tuple(range(1, n)))
    b = perm(n, *[(i, i + 1) for i in range(1, n - 1, 2)])
    c = perm(n, *[(i, i + 1) for i in range(2, n - 1, 2)])
    A = [a, a, b, c, perm(n, tuple(range(n)))]
    K = [
        [(1, h if i else 0) for i in range(n)],
        [(1, 1 - h if i else 0) for i in range(n)],
    ]
    for step in (b, c):
        K.append([(1, -int(step[i] != i)) for i in range(n)])
    assert determinant(A, K) == 1
    test_model(A, K, [0] * n, [[0] * n for _ in K])
    if k == 1:
        # Solve the reduced group equations directly in S3.
        for letters in product(range(6), repeat=n - 1):
            z = [0, *letters]
            ok = True
            for i in range(1, n):
                Y = read(z[i + 1 :] + z[1 : i + 1])
                right = read(
                    v for step in (b, c) if step[i] != i for v in (z[step[i]], z[i])
                )
                ok &= Y == right
            assert ok == (not any(z))


def main():
    rng = Random(7836)
    for k in (1, 2, 3, 5):
        example(k, rng.randint(-20, 20))
    noncommuting = 0
    for n in (3, 4, 7, 11):
        # Opposite powers on the same long cycle leave z arbitrary.
        # The singleton at the hub can update by a free group element.
        a = perm(n, tuple(range(1, n)))
        A = [a, a, perm(n), perm(n, tuple(range(n)))]
        K = [[(1, t if i else 0) for i in range(n)] for t in (1, -1)]
        K.append([(0, 1)] + [(1, 0)] * (n - 1))
        for _ in range(15):
            z = [0] + [rng.randrange(6) for _ in range(1, n)]
            Y = [0] + [read(z[i + 1 :] + z[1 : i + 1]) for i in range(1, n)]
            D = [[back[v] for v in Y], Y, [rng.randrange(6)] + [0] * (n - 1)]
            x = test_model(A, K, z, D)
            noncommuting += any(table[v][w] != table[w][v] for v in x for w in x)
    assert noncommuting
    print(
        "Checked the sparse powers, closing map, and",
        noncommuting,
        "noncommuting S3 models.",
    )


if __name__ == "__main__":
    main()
