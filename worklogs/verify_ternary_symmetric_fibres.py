"""Check the cubic action induced by ordered ternary trees."""

from itertools import product as choices
from math import comb

from verify_three_phase_planar_interpolations import cycles, inverse, perm, product

r = perm(6, (0, 1, 2), (3, 5, 4))
s = perm(6, (0, 1), (2, 4), (3, 5))
t = perm(6, (0, 3), (1, 4), (2, 5))


def group(S):
    u = [(tuple(range(6)), (0,) * 6)]
    T = set(u)
    for v, sign in u:
        for x, m in S:
            y = product(v, x), tuple(sign[i] ^ m[v[i]] for i in range(6))
            if y not in T:
                u.append(y)
                T.add(y)
    return T


for ell in (0, 1):
    m = [0, ell, 1 - ell] * 2
    x = group([(r, [0] * 6), (t, [0] * 6), (s, [m[i] ^ m[s[i]] for i in range(6)])])
    assert len(x) == 96
    assert {"".join(map(str, sig)) for a, sig in x if a == tuple(range(6))} == {
        "000000",
        "101110",
        "110101",
        "011011",
    }


def trees(ell):
    if ell == 0:
        yield ()
        return
    for i in range(ell):
        for j in range(ell - i):
            yield from choices(trees(i), trees(j), trees(ell - i - j - 1))


def check(tree, ell):
    black = [(0, 1, 2)]
    white = []

    def descend(edge, subtree):
        if not subtree:
            return
        first = 3 + 4 * (len(black) - 1)
        black.append(tuple(range(first, first + 4)))
        white.append((edge, first))
        for k, branch in enumerate(subtree, 1):
            descend(first + k, branch)

    descend(2, tree)
    m = 4 * ell + 3
    q = 3 * m + 1
    a0 = perm(m, *white)
    b0 = perm(m, *black)
    a = perm(
        q,
        *[(i, m + i) for i in range(m)],
        *[(2 * m + i, 2 * m + j) for i, j in white],
        (2 * m, 3 * m),
    )
    b = perm(q, *black, *[(m + i, 2 * m + i) for i in range(m)])
    assert sorted(map(len, cycles(a))) == [1] * (2 * ell + 2) + [2] * (5 * ell + 4)
    assert sorted(map(len, cycles(b))) == [1] + [2] * m + [3] + [4] * ell
    k = product(b, a)
    w = product(inverse(b), a, b, inverse(a), b, a)
    cube = product(k, k, k)
    assert len(cycles(k)) == len(cycles(cube)) == len(cycles(w)) == 1
    assert w == product(inverse(b), inverse(b), cube)
    for f, ret in [(cube, product(b0, a0)), (w, product(inverse(b0), a0))]:
        for i in range(m):
            j = f[i]
            while j >= m:
                j = f[j]
            assert j == ret[i]
    assert len(cycles(a)) + len(cycles(b)) == q + 1
    assert cube[0] == 1 and product(b, b, b, b) == perm(q, (0, 1, 2))
    e = [tuple(range(q)), a, b] * 2
    lifted_r = tuple(r[i] * q + j for i in range(6) for j in range(q))
    lifted_t = tuple(t[i] * q + j for i in range(6) for j in range(q))
    lifted_s = tuple(
        s[i] * q + j for i in range(6) for j in product(inverse(e[i]), e[s[i]])
    )
    p = product(lifted_r, lifted_s)
    fourth = product(p, p, p, p)
    assert len(cycles(p)) == q + 2
    assert all(len(c) == 3 for c in cycles(product(lifted_s, lifted_t)))
    for i in range(6):
        proj = [fourth[i * q + j] - i * q for j in range(q)]
        assert sorted(proj) == list(range(q))
        assert max(map(len, cycles(proj))) == [1, q, q, 3, q, q][i]


if __name__ == "__main__":
    for ell in range(1, 5):
        items = list(trees(ell))
        assert len(items) == comb(3 * ell, ell) // (2 * ell + 1)
        for item in items:
            check(item, ell)
    print(
        "Verified tree rotations, full word, alternating generators, six projections and order-96 quotient."
    )
