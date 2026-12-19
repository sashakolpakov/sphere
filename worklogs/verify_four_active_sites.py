"""Check the four-site test through all three original Schreier returns."""

from random import Random

from verify_coarser_prefix_gain import EXPS, D, Y, Z
from verify_complementary_positive_systems import positive_group
from verify_cube_identifications import length, prefix
from verify_opposite_quartic_conjugations import reduced
from verify_positive_tree_branch_extension import (
    cycles,
    invert_word,
    word_rows,
)
from verify_positive_tree_branch_extension import inverse as iv
from verify_positive_tree_branch_extension import product as mul
from verify_twisted_square_cycles import check, shorten


def top(k, z):
    """Select the merging transpositions of k^-1 z, preserving their order."""
    v = list(k)
    for row in cycles(mul(iv(k), z)):
        i = row[0]
        for j in row[:0:-1]:
            if any(i in r and j in r for r in cycles(v)):
                continue
            v[i], v[j] = v[j], v[i]
    assert len(cycles(v)) == 1 and prefix(k, v) and prefix(z, v)
    return cycles(v)[0]


def power(t, i, r):
    if r < 0:
        j, w = power(iv(t), i, -r)
        return j, tuple(-iv(t)[a - 1] - 1 for a in w)
    word = []
    for _ in range(r):
        word.append(i + 1)
        i = t[i]
    return i, tuple(word)


def four(t, T):
    m = len(t)
    R = range(4 * m)
    sigma = tuple(i // 4 * 4 + (i + 1) % 4 for i in R)
    j = tuple(i // 4 * 4 + (0, 2, 1, 3)[i % 4] for i in R)
    assert length(mul(T, j)) == length(T) + m
    assert len(cycles(T)) + len(cycles(mul(sigma, iv(T)))) == 3 * m + 2
    lifting = [power(t, i // 4, (-2, 1, 2, -1)[i % 4]) for i in R]
    L = tuple(4 * a + i % 4 for i, (a, _) in enumerate(lifting))
    P = mul(L, iv(sigma))
    lands = [lifting[i][1] for i in iv(L)]
    C = mul(P, iv(T))
    index = [5 * (i // 4) + (0, 3, 2, 4)[i % 4] for i in R]
    E = list(range(5 * m))
    for i in R:
        E[index[i]] = index[T[i]]

    def repeat(r):
        return tuple(5 * i + h for i in range(m) for h in r)

    y, z = repeat(Y), repeat(Z)
    k = mul(E, y)
    d = []
    x = [() for _ in y]
    for i in range(m):
        for r in range(5):
            a, w = power(t, i, EXPS[r])
            d.append(5 * a + D[r])
            x[d[-1]] = w
    v = top(k, z)

    def rename(p):
        return mul(iv(v), mul(p, v))

    rows, c, err = check(*map(rename, (y, k, z, d)))
    assert not length(err)
    assert [x[i] for i in index] == lands
    assert word_rows(c, [x[i] for i in v]) == word_rows(C, lands)
    return sigma, P, lands, rows


def compare(t, s, alpha):
    m = len(t)
    B = tuple(4 * s[i // 4] + 1 if i % 4 == 1 else i for i in range(4 * m))
    assert all(sum(i % 4 in (1, 2) for i in r) <= 1 for r in cycles(alpha))
    sigma, P, lands, rows = four(t, mul(alpha, B))
    A, H = mul(sigma, iv(B)), mul(P, iv(B))
    assert prefix(alpha, A) and prefix(alpha, H)
    assert len(cycles(A)) == len(cycles(H)) == 1
    f = [power(t, i // 4, (2, 0, 1, 3)[i % 4])[1] for i in range(4 * m)]
    for i, j in enumerate(H):
        assert reduced(f[i] + invert_word(f[j])) == lands[j]
    return rows, f


def cube(t, s, z, check_group=False):
    t2 = mul(t, t)
    y = mul(mul(mul(t2, t), iv(z)), iv(t2))
    assert prefix(y, s) and prefix(z, s)
    a = list(range(4 * len(t)))
    for i, j in enumerate(z):
        p, q = 4 * i + 3, 4 * j
        a[p], a[q] = q, p
    rows, f = compare(t, s, a)
    for i, j in enumerate(z):
        assert f[4 * i + 3] == (1 + i, 1 + t[i], 1 + t2[i])
        assert f[4 * j] == (1 + j, 1 + t[j])
    if check_group:
        g = positive_group(rows)
        g.simplify()
        assert g.countGenerators() == 0


if __name__ == "__main__":
    rng = Random(751)
    for n in [1, 2, 3, 5, 8, 13, 23, 41]:
        s = tuple(range(1, n)) + (0,)
        for _ in range(5):
            t = rng.sample(range(n), n)
            compare(t, s, tuple(range(4 * n)))
            cube(s, s, shorten(s, rng))
            z = shorten(s, rng)
            cube(z, s, z, n <= 8)
    # A full cycle on copies, without the prescribed b order in T.
    four((1, 2, 3, 0), (5, 1, 2, 13, 12, 0, 6, 7, 9, 4, 10, 8, 11, 3, 15, 14))
    print("Verified the four-site action, both cyclic orders and the labelled cube.")
