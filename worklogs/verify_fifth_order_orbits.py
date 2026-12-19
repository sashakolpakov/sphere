"""Check fifth-order pairings against the labelled cube and its integral rows."""

from fractions import Fraction
from random import Random

from regina import engine as regina
from verify_opposite_quartic_conjugations import reduced
from verify_positive_tree_branch_extension import cycles
from verify_positive_tree_branch_extension import inverse as iv
from verify_positive_tree_branch_extension import invert_word as back
from verify_positive_tree_branch_extension import product as mul


def det(a):
    return regina.MatrixInt(a).det().longValue() if a else 1


def inverse(a):
    n = len(a)
    rows = [
        [Fraction(x) for x in r] + [int(i == j) for j in range(n)]
        for i, r in enumerate(a)
    ]
    for i in range(n):
        j = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        q = rows[i][i]
        rows[i] = [x / q for x in rows[i]]
        for j in range(n):
            if j != i and rows[j][i]:
                rows[j] = [x - rows[j][i] * y for x, y in zip(rows[j], rows[i])]
    assert all(x.denominator == 1 for r in rows for x in r[n:])
    return [[int(x) for x in r[n:]] for r in rows]


def system(a, p):
    n = len(a)
    orbs = cycles(a)
    v = len(orbs)
    loc = {i: j for j, o in enumerate(orbs) for i in o}
    N = [[0] * (n + v) for _ in range(n + v)]
    for i in range(n):
        N[i][i] += 1
        N[i][iv(p)[i]] += 1
        N[i][n + loc[i]] = -1
    for j, o in enumerate(orbs):
        N[n + j][n + j] = 2
        for i in o:
            N[n + j][i] = -5 // len(o)
    return N


def cube(a, p):
    n = len(a)
    t = mul(a, a)
    y, z = mul(a, p), mul(a, iv(p))
    assert mul(mul(t, t), a) == tuple(range(n))
    assert a == mul(y, mul(mul(t, t), z))
    rows = []

    def path(i, k):
        w = []
        for _ in range(k):
            w.append(i + 1)
            i = t[i]
        return tuple(w)

    b = [back(path(a[i], 2)) for i in range(n)]
    for i in range(n):
        u = back(path(i, 5))
        assert reduced(back(u) + b[i] + b[a[i]]) == (i + 1,)
        assert reduced(u + b[i]) == reduced(b[i] + back(path(a[i], 5)))
        j = i
        w = ()
        for _ in range(5):
            w += b[j]
            j = a[j]
        assert w == u + u
        row = path(i, 3) + back(path(z[i], 2))
        assert reduced(row) == reduced(back(u) + b[i] + b[iv(p)[i]])
        rows.append(row)
    return rows


def check(a, p):
    n = len(a)
    N = system(a, p)
    words = cube(a, p)
    order = abs(
        det([[w.count(j) - w.count(-j) for j in range(1, n + 1)] for w in words])
    )
    assert order == abs(det(N))
    if order != 1:
        return
    X = [r[n:] for r in inverse(N)[n:]]
    for i, r in enumerate(X):
        r[i] += 1
    assert all(sum(map(abs, r)) == 1 for r in X)
    perm = [next(i for i, x in enumerate(r) if x) for r in X]
    assert sorted(perm) == list(range(len(X)))
    ao = cycles(a)
    co = cycles(p)
    C = [tuple(len(set(r) & set(o)) % 2 for o in co) for r in ao]
    D = [
        tuple(
            sum((-1) ** j for j, x in enumerate(o) if x in r)
            for o in co
            if len(o) % 2 == 0
        )
        for r in ao
    ]
    d = []
    assert len(set(C)) == len(co) == len(cycles(perm))
    assert sum(len(r) == 1 for r in ao) <= sum(len(o) % 2 for o in co)
    for o in cycles(perm):
        assert len({C[i] for i in o}) == 1
        if any(D[o[0]]):
            d.append(D[o[0]])
            assert len(o) % 2 == 0
            assert all(
                len(ao[i]) == 5 and D[i] in (D[o[0]], tuple(-x for x in D[o[0]]))
                for i in o
            )
            assert all(sum(D[i][j] for i in o) == 0 for j in range(len(D[0])))
        else:
            assert all(not any(D[i]) for i in o)
    assert len(d) == len(D[0]) and abs(det(d)) == 1
    return True


if __name__ == "__main__":
    a = (1, 3, 4, 2, 0, 6, 8, 9, 7, 5)
    p = (5, 4, 3, 6, 2, 9, 8, 0, 7, 1)
    assert check(a, p)
    y, z = mul(a, p), mul(a, iv(p))
    assert len(cycles(y)) + len(cycles(z)) + len(cycles(mul(p, p))) == 12
    from verify_four_active_sites import cube as check_chart
    from verify_four_active_sites import top

    s = top(z, y)
    h = list(range(10))
    for i, j in zip(s, s[1:] + s[:1]):
        h[i] = j
    check_chart(mul(a, a), tuple(h), z, True)
    rng = Random(452)
    for m in [1, 2, 5, 6, 10, 12, 15, 20]:
        a = tuple(i // 5 * 5 + (i + 1) % 5 if i < 5 * (m // 5) else i for i in range(m))
        assert check(a, a)
        for _ in range(32):
            check(a, tuple(rng.sample(range(m), m)))
    print("Checked the fifth-order integral test and the ten-letter pass.")
