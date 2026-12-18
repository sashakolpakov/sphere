"""Free input arrows and the integral lift matrix on rigid triangular actions."""

from verify_dual_cube_equations import chart_data
from verify_opposite_quartic_conjugations import reduced
from verify_split_cubic_clock import back, product, pure, reverse


def flatten(moves, roots):
    gauge = [None] * len(moves[0][0])
    todo = list(roots)
    for i in todo:
        gauge[i] = ()
    for i in todo:
        for p, x in moves:
            j = p[i]
            y = reduced(back(x[i]) + gauge[i])
            if gauge[j] is None:
                gauge[j] = y
                todo.append(j)
            assert gauge[j] == y
    assert all(t is not None for t in gauge)
    return list(range(len(gauge))), gauge


def change(g, p):
    return product(reverse(g), p, g)


def free_check(b, s):
    n = len(b) // 13
    roots = list(range(8 * n, 9 * n))
    x = [()] * len(b)
    for i in range(n):
        for k, t in [(1, i + 1), (2, n + i + 1)]:
            j = k * n + i
            x[j], x[s[j]] = (t,), (-t,)
    S = (s, x)
    B = pure(b)
    X = product(reverse(B), S, B)
    g = flatten([S, X], roots)
    b1, s1, x1 = [change(g, v) for v in [B, S, X]]
    assert s1 == pure(s) and x1 == pure(X[0])
    d = product(s1, x1)
    w = product(reverse(d), b1, d)
    t = product(x1, s1, x1)
    assert product(t, w) == product(w, t, d)
    assert product(w, w, w) == pure(list(range(13 * n)))
    # Undo with the physical B tree, without the input labels.
    s0 = [i if i // n in (1, 9, 2, 5) else j for i, j in enumerate(s)]
    h = flatten([b1, pure(s0)], roots)
    assert change(h, s1) == S and change(h, b1) == B


def verify_det(words):
    n = len(words)
    a = [[w.count(i) - w.count(-i) for i in range(1, n + 1)] for w in words]
    last = 1
    for j in range(n - 1):
        t = next(i for i in range(j, n) if a[i][j])
        a[t], a[j] = a[j], a[t]
        for i in range(j + 1, n):
            for k in range(j + 1, n):
                q, r = divmod(a[j][j] * a[i][k] - a[i][j] * a[j][k], last)
                assert not r
                a[i][k] = q
        last = a[j][j]
    assert abs(a[-1][-1]) == 1


def lift_check(b, u, s):
    m = len(b)
    lab = [None] * m
    k = 0
    for i in range(m):
        if u[i] == i:
            lab[i] = ()
        if lab[i] is not None:
            continue
        j = u[i]
        for v, row in zip([i, j, u[j]], [(k + 1,), (k + 2,), (-k - 2, -k - 1)]):
            lab[v] = row
            lab[s[u[v]]] = back(row)
        k += 2
    U = u, lab
    assert product(U, U, U) == pure(list(range(m)))
    assert product(pure(s), U, pure(s)) == reverse(U)
    C = product(reverse(U), pure(b))
    c = C[0]
    words = product(C, C, C)[1]
    rows = [words[i] for i in range(m) if i < min(c[i], c[c[i]])]
    assert len(rows) == k == 4 * (m // 13)
    verify_det(rows)


if __name__ == "__main__":
    cases = [([0], [0])]
    for k in (2, 4, 7):
        d = list(range(k, 3 * k)) + [(i + 1) % k for i in range(k)]
        p = (
            list(range(k))
            + [2 * k + (i + 1) % k for i in range(k)]
            + list(range(k, 2 * k))
        )
        p[k], p[2 * k + 1] = p[2 * k + 1], p[k]
        cases.append((p, d))
    for p, d in cases:
        b, u, s = chart_data(p, d)
        free_check(b, s)
        lift_check(b, u, s)
    print(
        "Recovered free words and verified absolute determinant one for 1, 6, 12 and 21 charts."
    )
