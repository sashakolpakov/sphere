"""Verify the determinant compression and the row/column deletions."""

from itertools import permutations
from random import Random

from verify_four_commutator import ok
from verify_simultaneous_forest import cycles, inv
from verify_ternary_cubic import mul
from verify_three_forests import det


def example(r):
    cells = []
    for i in range(r - 1):
        q = ((i, i), (i + 2, i), (i + 1, i + 3), (i + 2, i + 3))
        cells.append(q)
        cells.append(tuple((v + 5, u) for u, v in (q[0], q[2], q[1], q[3])))
    return [[u % r * r + v % r for u, v in q] for q in cells]


def four(r, t, squares):
    s = list(range(r * t))
    p = [(i + t) % (r * t) for i in s]
    y = [i // t * t + (i + 1) % t for i in s]
    x = s.copy()
    assert len({i for q in squares for i in q}) == 4 * len(squares)
    for a, b, c, d in squares:
        s[a], s[b], s[c], s[d] = b, a, d, c
        x[a], x[b], x[c], x[d] = c, d, a, b
    return tuple(s), tuple(p), tuple(x), tuple(y)


def compress(r, t, squares):
    c = []
    for q in squares:
        row = [0] * (r + t)
        for i, h in zip(q, [1, -1, -1, 1], strict=True):
            row[i // t] += h
            row[r + i % t] += h
        c.append(row[1:r] + row[r + 1 :])
    return c


def cofactor(s, p, x, y):
    n = len(s)
    m = [[0] * n for _ in range(n)]
    for i in range(n):
        for q in [i, s[x[i]], i, p[y[i]]]:
            m[q][i] += 1
        for q in [s[i], x[i], p[i], y[i]]:
            m[q][i] -= 1
    return det([row[1:] for row in m[1:]])


def peel(s, p, x, y, squares):
    live = {i: tuple(q) for q in squares for i in q}
    rows = [(c, x) for c in cycles(y) if 0 not in c]
    columns = [(c, s) for c in cycles(inv(p)) if 0 not in c]

    def reduce(c, w):
        a = [i for i in c if i in live]
        while len(a) > 1:
            for j, i in enumerate(a):
                if a[j - 1] == w[i]:
                    a = [v for v in a if v not in (i, w[i])]
                    break
            else:
                break
        return a

    todo = rows + columns
    while live:
        for j, (c, w) in enumerate(todo):
            a = reduce(c, w)
            if len(a) == 1:
                for i in live[a[0]]:
                    del live[i]
                todo.pop(j)
                break
        else:
            return False
    return True


def words(s, p, x, y, rng):
    group = list(permutations(range(3)))
    e = group[0]
    names = range(len(s))
    u = [rng.choice(group) for _ in names]
    a = [mul(inv(u[i]), u[s[i]]) for i in names]
    b = [mul(inv(u[i]), u[p[i]]) for i in names]
    d = [mul(u[i], inv(u[y[i]])) for i in names]
    g = [mul(a[x[i]], inv(a[i])) for i in names]
    h = [mul(u[i], g[i], inv(u[i])) for i in names]
    v = [mul(b[i], inv(b[y[i]])) for i in names]
    w = [mul(d[p[i]], inv(d[i])) for i in names]
    for i in names:
        assert g[x[i]] == inv(g[i]) and h[s[i]] == inv(h[i])
        assert mul(u[i], v[i], inv(u[i])) == w[i]
    for c in cycles(y):
        assert mul(*(v[i] for i in c)) == e
    for c in cycles(inv(p)):
        assert mul(*(w[i] for i in c)) == e


if __name__ == "__main__":
    rng = Random(37)
    for r in range(10, 21):
        squares = example(r)
        s, p, x, y = four(r, r, squares)
        assert ok(s, p) and ok(x, inv(y))
        assert peel(s, p, x, y, squares)
        assert abs(det(compress(r, r, squares))) == 1
        if r == 10:
            assert abs(cofactor(s, p, x, y)) == 1
        words(s, p, x, y, rng)
    for r, t in ((6, 9), (8, 8), (8, 9), (10, 10)):
        for _ in range(7):
            e = list(range(r * t))
            rng.shuffle(e)
            squares = [e[4 * i : 4 * i + 4] for i in range(r + t - 2)]
            assert (
                abs(cofactor(*four(r, t, squares))) == det(compress(r, t, squares)) ** 2
            )
    print(
        "Verified eleven passing rectangles and 28 additional determinant identities."
    )
