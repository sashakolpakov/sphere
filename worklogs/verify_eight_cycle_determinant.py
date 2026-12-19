"""Exact matrix checks for the order-three sector and the perfect obstruction."""

from random import Random

from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def orbits(p):
    todo = set(p)
    while todo:
        pts = []
        i = min(todo)
        while i in todo:
            todo.remove(i)
            pts.append(i)
            i = p[i]
        yield pts


def det(matrix):
    # Bareiss elimination with exact divisions
    a = [row[:] for row in matrix]
    n = len(a)
    sign, previous = 1, 1
    for i in range(n - 1):
        if not a[i][i]:
            j = next((j for j in range(i + 1, n) if a[j][i]), None)
            if j is None:
                return 0
            a[i], a[j] = a[j], a[i]
            sign = -sign
        pivot = a[i][i]
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                numerator = pivot * a[j][k] - a[j][i] * a[i][k]
                a[j][k], rem = divmod(numerator, previous)
                assert rem == 0
        previous = pivot
    return sign * a[-1][-1] if n else 1


def check_det(a, b, u):
    n = len(a)
    aa = list(orbits(a))
    bb = list(orbits(b))
    assert mul(a, a, a) == mul(u, u) == perm(n)
    alts = [[0] * n for c in bb if not len(c) % 2]
    for col, c in zip(alts, (x for x in bb if not len(x) % 2)):
        for j, i in enumerate(c):
            col[i] = (-1) ** j
    assert len(aa) == len(alts) + 1
    mat = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in [i, a[i], a[a[i]]]:
            mat[i][j] += 1
        for j in [u[i], b[u[i]]]:
            mat[i][j] -= 1

    def minor(h):
        r = [[sum(col[h[i]] for i in c) for col in alts] for c in aa]
        return abs(det(r[:-1]))

    fixed = sum(len(c) == 1 for c in aa)
    odd = len(bb) - len(alts)
    d = abs(det(mat))
    assert 6 * d == n * 3**fixed * 2**odd * minor(perm(n)) * minor(u)
    return d


def prescribed(lengths, rng):
    pts = list(range(sum(lengths)))
    rng.shuffle(pts)
    return perm(len(pts), *[[pts.pop() for _ in range(length)] for length in lengths])


def check_perfect(u, v, t, p):
    n = len(p)
    assert transitive(u, v, t)
    assert mul(p, t, p) == mul(v, p, p, p, u)
    assert cycles(mul(u, t)) + cycles(mul(inv(t), v)) == n + 2
    f = {0: 0}
    stack = [0]
    for i in stack:
        for g in [u, v, t]:
            if g[i] not in f:
                stack.append(g[i])
                f[g[i]] = 1 - f[i]
            assert f[i] != f[g[i]]
    x = [f[i] ^ f[p[i]] ^ 1 for i in range(n)]
    mod = 2
    if not any(x):
        mod = 3
        x = [(-1) ** f[i] for i in range(n)]
    for i in range(n):
        assert (x[i] + x[p[i]] + x[p[p[i]]] - x[u[i]] - x[t[p[u[i]]]]) % mod == 0
    assert any(x)
    return mod


def check():
    two = perm(2, (0, 1))
    assert check_perfect(two, two, two, two) == 3
    assert (
        check_perfect(
            (1, 0, 3, 2, 5, 4),
            (1, 0, 4, 5, 2, 3),
            (1, 2, 3, 0, 5, 4),
            (0, 2, 5, 1, 3, 4),
        )
        == 2
    )
    u = perm(6, (1, 2), (3, 4))
    v = perm(6, (0, 1), (2, 3), (4, 5))
    t = perm(6, (0, 1, 2, 3))
    b = (4, 5, 3, 0, 1, 2)
    a = mul(u, v, inv(b))
    p = mul(u, a, u)
    assert cycles(mul(u, v)) == 1
    assert cycles(mul(u, t)) + cycles(mul(inv(t), v)) == 7
    assert mul(b, b) == mul(u, t, v)
    assert mul(u, t, p, u) == b
    assert mul(p, t, p) == mul(v, p, p, p, u)
    assert check_det(a, b, u) == 1
    rng = Random(60071)
    nonsingular = set()
    for al, bl in [
        ([3], [3]),
        ([3, 1], [2, 1, 1]),
        ([3, 3], [6]),
        ([3] * 3, [4, 2, 3]),
        ([3] * 4, [4, 4, 4]),
        ([3] * 5, [2, 2, 2, 2, 7]),
        ([3, 3, 1, 1], [4, 2, 2]),
        ([3] * 6, [2, 4, 4, 4, 4]),
    ]:
        assert sum(al) == sum(bl)
        n = sum(al)
        for _ in range(50):
            a, b, u = (
                prescribed(lengths, rng)
                for lengths in [al, bl, [2] * (n // 2) + [1] * (n % 2)]
            )
            if check_det(a, b, u):
                nonsingular.add(n)
    assert {3, 4, 6, 8, 9, 12, 15, 18} == nonsingular
    print(
        "Both characters, a six-index equality case and exact determinants through size 18 verified."
    )


if __name__ == "__main__":
    check()
