"""Integer-block arithmetic for ordered W triples and their isometries."""

from verify_five_directed_returns import parts
from verify_positive_klein_cube import group_check
from verify_two_cubic_orthogonality import add, det, diag, inverse, mm, transpose
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def put(matrix, i, j, power, scale=1):
    # Multiplication by omega^power in basis 1,omega.
    for k in range(2):
        p = (power + k) % 3
        if p == 2:
            for l in range(2):
                matrix[2 * i + l][2 * j + k] -= scale
        else:
            matrix[2 * i + p][2 * j + k] += scale


def check(c, w):
    n = len(c)
    assert inv(w) == mul(w, w)
    d = mul(inv(w), c, w)
    assert len(parts(c, d)) == 1
    assert 2 * cycles(c) + cycles(mul(c, d)) == n + 2
    wc = parts(w)
    cc = parts(c)
    u = [[int(i in v) for v in wc] for i in range(n)]
    f = [[int(i in v) for v in cc] for i in range(n)]
    l = diag([3 // len(x) for x in wc])
    p = [[int(inv(c)[i] == j) - int(i == j) for j in range(n)] for i in range(n)]
    m = add(p, mm(u, l, transpose(u)))
    assert det(m) == 3
    o = add(diag([2] * len(wc)), mm(transpose(u), inverse(m), u, l), -1)
    assert all(x in (0, 1) for row in o for x in row)
    pi = [row.index(1) for row in transpose(o)]
    assert len(set(pi)) == len(wc)
    assert cycles(pi) == len(cc)
    mat = mm(transpose(f), u)
    reps = [v[0] for v in parts(pi)]
    assert det([[row[j] for j in reps] for row in mat]) == 1
    assert max(map(len, parts(pi))) <= 2
    assert sum(len(wc[j]) == 1 for j in reps) == 1
    assert len({tuple(row) for row in transpose(mat)}) == len(cc)

    triples = [i for i, x in enumerate(wc) if len(x) == 3]
    t = len(triples)
    U = [[0] * (2 * t) for _ in range(2 * n)]
    star = [[0] * (2 * n) for _ in range(2 * t)]
    for j, k in enumerate(triples):
        for b, i in enumerate(wc[k]):
            put(U, i, j, -b)
            put(star, j, i, b)
    M = mm(U, star)
    for i in range(n):
        put(M, i, inv(c)[i], 0)
        put(M, i, i, 0, -1)
    # Ground one coordinate, using the zero column sums of both maps.
    reduced = [row[:-2] for row in M[:-2]]
    assert det(reduced) == 1
    x = mm(inverse(reduced), U[:-2]) + [[0] * (2 * t) for _ in range(2)]
    assert mm(M, x) == U
    answer = add(diag([2] * (2 * t)), mm(star, x), -1)
    names = {i: j for j, v in enumerate(cc) for i in v}
    expected = [[0] * (2 * t) for _ in range(2 * t)]
    for i, j in enumerate(triples):
        source = [names[k] for k in wc[j]]
        target = [names[k] for k in wc[pi[j]]]
        shift = next(k for k in range(3) if target[k:] + target[:k] == source)
        put(expected, triples.index(pi[j]), i, shift)
    assert answer == expected
    return len(cc), len(wc)


def four(a, b, s):
    n = len(a)
    w = (*range(n, 3 * n), *range(n), *[3 * n + i for i in s])
    c = (*a, *[2 * n + i for i in b], *range(3 * n, 4 * n), *[n + i for i in s])
    d = mul(inv(w), c, w)
    h = mul(b, s)
    R = mul(a, inv(s), a, b, b)
    assert cycles(mul(c, d)) == n + cycles(R)
    assert cycles(c) == cycles(a) + cycles(h)
    assert len(parts(c, d)) == len(parts(h, a, mul(s, a, inv(s)), mul(b, b, inv(s))))
    aa = inv(a)
    y = (
        [[i + 1] for i in range(n)]
        + [[-aa[i] - 1, i + 1, s[i] + 1] for i in range(n)]
        + [[-s[i] - 1, -i - 1] for i in range(n)]
        + [[inv(s)[i] + 1] for i in range(n)]
    )
    from verify_commuting_matching_expansion import reduce_word

    for j in range(4 * n):
        row = reduce_word(y[inv(c)[j]] + y[w[j]] + y[w[w[j]]])
        if 2 * n <= j < 3 * n:
            i = j - 2 * n
            assert tuple(row) == tuple(
                reduce_word(y[n + inv(b)[i]] + [i + 1] + y[n + i])
            )
        else:
            assert not row
    return c, w


if __name__ == "__main__":
    c = perm(16, (2, 3), (4, 11, 15, 7, 9, 13, 6, 10, 14), (5, 8, 12))
    w = perm(16, (0, 4, 8), (1, 5, 9), (2, 6, 10), (3, 7, 11), (12, 13, 14))
    a = perm(4, (2, 3))
    v = perm(4, (0, 3, 1))
    assert (c, w) == four(a, v, mul(a, v, v, a))
    four(perm(6, (0, 1, 2)), perm(6, (1, 3, 5)), perm(6, (3, 4, 5)))
    four(perm(7), perm(7, (0, 1, 2, 3)), perm(7, (2, 3, 4)))
    assert check(c, w) == (5, 6)
    b = perm(16, (2, 6, 10))
    cases = [(c, w), (mul(b, c, inv(b)), w)]
    assert check(*cases[1]) == (5, 6)
    group_check(cases)
    print(
        "Incidence determinant, rotation phases, both isometries and GAP order 3 checked."
    )
