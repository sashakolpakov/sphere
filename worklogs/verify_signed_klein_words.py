"""Expand signed words by inverse joins and check the marked inverse."""

from itertools import product
from random import Random

from verify_five_directed_returns import parts
from verify_positive_klein_cube import group_check
from verify_two_cubic_banks import det
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def rotated(w, j):
    return w[j:] + w[:j]


def data(p, words):
    m = len(p)
    assert sorted(abs(x) for w in words for x in w) == list(range(2, m + 1))
    rev = inv(p)
    rows = {1: [rev[0] + 1, 1, 1]}
    pairs = [(0, m)]
    for w in words:
        for j, i in enumerate(w):
            sign = 1 if i > 0 else -1
            rows[abs(i)] = [sign * (rev[abs(i) - 1] + 1)] + rotated(w, j)[1:]
            y = w[(j + 1) % len(w)]
            pairs.append((abs(i) - 1 + m * (i < 0), abs(y) - 1 + m * (y > 0)))
    rp = p + tuple(i + m for i in p)
    z = perm(2 * m, *pairs)
    return rows, (len(parts(z, rp)), cycles(mul(rp, z))), z


def absolute_det(p, words):
    m = len(p)
    rows = data(p, words)[0]
    a = [[0] * m for _ in range(m)]
    for i, row in rows.items():
        for x in row:
            a[i - 1][abs(x) - 1] += 1 if x > 0 else -1
    if cycles(p) == len(words) + 1:
        index = {j: t for t, o in enumerate(parts(p)) for j in o}
        b = [[0] * cycles(p) for _ in range(cycles(p))]
        for i, row in enumerate([[1]] + words):
            for x in row:
                b[i][index[abs(x) - 1]] += 1 if x > 0 else -1
        assert det(a) == 3 * det(b) ** 2
    return det(a)


def split(p, words):
    new = []
    start = len(p)
    for word in words:
        w = word
        while len(w) > 3:
            m = len(p)
            p += m + 1, m
            j = next(
                j
                for j, x in enumerate(w)
                if (x * w[j - 1] > 0 and x * w[(j + 1) % len(w)] < 0)
                or all(x * y > 0 for y in w)
            )
            w = rotated(w, j - 1)
            s = 1 if w[0] > 0 else -1
            new.append(w[:2] + [s * (m + 1)])
            w = [-s * (m + 2)] + w[2:]
        assert all(i * w[0] > 0 for i in w)
        new.append(w)
    assert len(p) == 1 + 3 * (start - 1 - 2 * len(words))
    return p, new


def canon(words):
    return sorted(
        rotated(w, min(range(len(w)), key=lambda j: abs(w[j]))) for w in words
    )


def check(p, words):
    c, tri = split(p, words)
    n = len(c)
    w = perm(
        n, *[[abs(j) - 1 for j in (row if row[0] > 0 else row[::-1])] for row in tri]
    )
    d = mul(inv(w), c, w)
    _, old, z = data(c, tri)
    assert all(z[i] == n + w[i] for i in range(n))
    assert old == (len(parts(c, d)), cycles(mul(c, d)))
    # Recover signs, triple orders, and the pairs that carry the joins.
    signs = {abs(i) - 1: 1 if i > 0 else -1 for row in tri for i in row}
    tri = [
        [(i + 1) * signs[i] for i in (q if signs[q[0]] > 0 else q[::-1])]
        for q in parts(w)
        if len(q) > 1
    ]
    current = c
    while len(current) > len(p):
        m = len(current) - 2
        assert current[m:] == (m + 1, m)
        a, b = m + 1, m + 2
        left = next(row for row in tri if a in map(abs, row))
        tri.remove(left)
        right = next(row for row in tri if b in map(abs, row))
        tri.remove(right)
        u = rotated(left, next(j for j, x in enumerate(left) if abs(x) == a))
        v = rotated(right, next(j for j, x in enumerate(right) if abs(x) == b))
        assert u[0] * v[0] < 0
        before = data(current, tri + [u, v])[0]
        assert before[a] == [-v[0]] + u[1:]
        assert before[b] == [-u[0]] + v[1:]
        tri.append(u[1:] + v[1:])
        current = current[:m]
        after, sig, _ = data(current, tri)
        assert sig == old
        for j, row in after.items():
            got = []
            for i in before[j]:
                if i == u[0]:
                    got.extend(v[1:])
                elif i == v[0]:
                    got.extend(u[1:])
                else:
                    got.append(i)
            assert got == row
    assert current == p and canon(tri) == canon(words)
    return c, w


def main():
    rng = Random(11)
    for size in range(3, 10):
        for signs in product((1, -1), repeat=size):
            if sum(signs) % 3 or all(x != signs[i - 1] for i, x in enumerate(signs)):
                continue
            row = [x * (i + 2) for i, x in enumerate(signs)]
            order = rng.sample(range(1 + size), 1 + size)
            cut = rng.randrange(1, size + 1)
            p = perm(1 + size, order[:cut], order[cut:])
            absolute_det(p, [row])
            check(p, [row])
    check(
        perm(13, (3, 6, 7), (4, 8, 9), (1, 2), (10, 11, 12)),
        [[2, -3, -4, 5], [-6, -7, -8, -9, 10], [11, 12, 13]],
    )
    p = perm(8, (0, 1, 2), (3, 4, 5, 6, 7))
    rows = [[2, 3, -4, 5, -6, 7, 8]]
    assert data(p, rows)[1] == (1, 6)
    assert absolute_det(p, rows) == 3
    group_check([check(p, rows)])
    print(
        "Signed rotations, inverse tree joins, predecessor labels and determinants verified."
    )


if __name__ == "__main__":
    main()
