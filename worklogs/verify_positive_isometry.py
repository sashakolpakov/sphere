"""Check the path closures, triples and integer isometries, with deletions."""

from fractions import Fraction
from itertools import permutations, product
from random import Random

from verify_higher_roots import cycles, det, inv, mul, orbits, perm, size
from verify_two_rotations_positive_square import rotation


def matrix(q, t, marks):
    return [
        [
            int(j == q[i]) + int(j == q[q[i]]) + int(j == a and j not in marks)
            for j in range(len(q))
        ]
        for i, a in enumerate(t)
    ]


def close(t, marks):
    result = list(t)
    for row in cycles(t):
        cut = [i for i in row if i in marks]
        for a, b in zip(cut, cut[1:] + cut[:1]):
            result[t.index(b)] = a
    return tuple(result)


def doubled(q, t, marks):
    p = mul(t, inv(q))
    return mul(
        rotation(p, tuple(i not in marks for i in p)), rotation(q, (True,) * len(q))
    )


def check(q, t, marks):
    n = len(q)
    v = close(t, marks)
    tau = mul(t, inv(v))
    assert all(i == j or i in marks for i, j in enumerate(tau))
    h = doubled(q, t, marks)
    f = doubled(q, v, marks)
    shift = tuple(2 * tau[i // 2] if i % 2 == 0 else i for i in range(2 * n))
    assert mul(shift, f) == h
    b = len(orbits(v, q))
    assert size(t) == size(v) - n + size(tau)
    assert size(v) + size(f) >= size(t) + size(h) + 2 * (b - len(orbits(t, q)))
    mat = matrix(q, t, marks)
    assert mat == matrix(q, v, marks)
    if det(mat) != 1:
        return False
    assert size(v) + size(f) <= n + 2 * b
    if not all(len(c) == 3 for c in cycles(q)):
        return True
    p = mul(v, inv(q))
    u = mul(inv(q), v, q)
    o = len(orbits(v, u))
    base = mul(v, u) + tuple(n + i for i in inv(v))
    name = tuple(j for i in range(n) for j in (i, n + p[i]))
    first = perm(2 * n, *[(n + j, p[j]) for j in marks])
    second = perm(2 * n, *[(n + j, j) for j in marks])
    assert mul(name, f, inv(name)) == mul(second, first, base)
    nu = (size(base) - size(f)) // 2
    assert size(mul(first, base)) == size(base) - len(marks)
    assert len(orbits(v, u, *[perm(n, (i, p[i])) for i in marks if i != p[i]])) == b
    assert nu >= o - b
    if size(v) + size(f) == n + 2 * b:
        assert nu == o - b and size(v) * 2 + size(mul(v, u)) == n + 2 * o
    full = list(cycles(v))
    closed = [row for row in full if marks.isdisjoint(row)]

    def column(c, rows):
        return tuple(len(set(c) & set(row)) for row in rows)

    columns = {}
    for c in cycles(q):
        columns.setdefault(column(c, closed), []).append(column(c, full))
    assert len(columns) == len(closed)
    assert all(len(set(row)) == 1 for row in columns.values())
    assert det([list(col) for col in columns]) == 1
    if size(v) + size(f) == n + 2 * b:
        assert all(len(row) <= 2 for row in columns.values())
    return True


def solve(m, rhs):
    n = len(m)
    a = [list(map(Fraction, row + values)) for row, values in zip(m, rhs, strict=True)]
    for j in range(n):
        i = next(i for i in range(j, n) if a[i][j])
        a[i], a[j] = a[j], a[i]
        a[j] = [x / a[j][j] for x in a[j]]
        for i in range(n):
            if j != i and a[i][j]:
                a[i] = [x - a[i][j] * y for x, y in zip(a[i], a[j], strict=True)]
    assert all(x.denominator == 1 for r in a for x in r)
    return [[int(x) for x in r[n:]] for r in a]


def gram(cols, form):
    fc = [[sum(a * b for a, b in zip(r, c, strict=True)) for r in form] for c in cols]
    return [[sum(a * b for a, b in zip(c, d, strict=True)) for c in cols] for d in fc]


def isometry(q, t, marks):
    n = len(t)
    k = n + len(marks)
    e = sorted(marks)
    tc = close(t, marks)
    eye = [[int(i == j) for j in range(k)] for i in range(k)]
    a = [
        [(int(i == j) + int(q[i] == j) + int(q[j] == i)) for j in range(n)]
        + [0] * len(e)
        for i in range(n)
    ] + eye[n:]
    rhs = [
        [
            r + s
            for r, s in zip(
                a[q[q[i]]],
                eye[n + e.index(tc[i])] if t[i] in marks else [0] * k,
                strict=True,
            )
        ]
        for i in range(n)
    ]
    x = solve(matrix(q, t, marks), rhs)
    rows = [
        [int(i == j) + int(q[i] == j) - x[i][j] for j in range(k)] for i in range(n)
    ]
    rows.extend([[-d for d in x[i]] for i in e])
    assert gram(list(zip(*rows)), a) == a
    if all(len(c) == 3 for c in cycles(q)):
        assert rows[n:] == eye[n:]
        cols = [c[0] for c in cycles(q)]
        z = [[sum(rows[i][j] for i in c) for j in cols] for c in cycles(q)]
        assert sorted(z) == sorted([r[: len(cols)] for r in eye[: len(cols)]])
    return a


def main():
    rng = Random(621)
    q = (1, 2, 0, 4, 5, 3)
    # Include open paths, repeated triples and closures in distinct components.
    for t, marks in [((3, 4, 0, 5, 1, 2), {5}), ((3, 1, 0, 5, 4, 2), {2, 3})]:
        assert check(q, t, marks)
        isometry(q, t, marks)
    for t in permutations(range(3)):
        for mask in product((True, False), repeat=3):
            e = {i for i, b in enumerate(mask) if b}
            if check(q[:3], t, e):
                isometry(q[:3], t, e)
    for p in (q, (1, 2, 3, 4, 5, 0), q + (7, 8, 6), tuple(range(1, 12)) + (0,)):
        n = len(p)
        done = 0
        for _ in range(450):
            t = tuple(rng.sample(range(n), n))
            marks = {i for i in range(n) if rng.randrange(3) == 0}
            if check(p, t, marks) and done < 8:
                a = isometry(p, t, marks)
                done += 1
                if p == (1, 2, 3, 4, 5, 0):
                    b = [[1, 0, 0, 0], [0, 0, 1, 0], [1, -1, 0, 1], [-1, 1, -1, 0]]
                    assert gram(b, [r[:4] for r in a[:4]]) == [
                        [1, 0, 0, 0],
                        [0, 1, 0, 0],
                        [0, 0, 1, 0],
                        [0, 0, 0, -1],
                    ]
        assert done == 8

    # Flag action with a tree of cuts. Its full label group maps onto A5.
    a = (6, 9, 3, 10, 0, 7, 4, 11, 1, 8, 2, 5)
    b = (3, 6, 9, 0, 7, 10, 1, 4, 11, 2, 5, 8)
    c = (3, 5, 6, 0, 10, 1, 2, 8, 7, 11, 4, 9)
    t = tuple(j + 12 * i for i, p in enumerate((a, b, c)) for j in p)
    q = tuple((i + 12) % 36 for i in range(36))
    marks = {t[i] for i in (0, 1, 12, 13)}
    assert check(q, t, marks)
    assert size(t) + size(doubled(q, t, marks)) == 38
    isometry(q, t, marks)
    print(
        "Checked path closure, rotations, the integer isometry and triple multiplicities."
    )
    print("The 36-site flag example has determinant one and cycle sum 38.")


if __name__ == "__main__":
    main()
