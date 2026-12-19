"""Compare the t,t² matching and the reduced words to the original five banks."""

from itertools import permutations
from math import comb, prod
from random import Random

from verify_permuted_square_rows import count, orbit_count
from verify_positive_tree_branch_extension import (
    cycles,
    cyclic_word,
    inverse,
    invert_word,
    word_rows,
)
from verify_positive_tree_branch_extension import product as mul

Y = (1, 0, 3, 2, 4)
Z = (1, 3, 2, 4, 0)
D = (1, 4, 0, 3, 2)


def copies(p, m):
    return tuple(5 * i + j for i in range(m) for j in p)


def rank(rows):
    basis = {}
    for word in rows:
        x = 0
        for v in word:
            x ^= 1 << (abs(v) - 1)
        while x:
            key = x.bit_length()
            if key not in basis:
                basis[key] = x
                break
            x ^= basis[key]
    return len(basis)


def test(psi, t):
    m = len(t)
    y, z = copies(Y, m), copies(Z, m)
    k = mul(inverse(psi), z)
    assert count(k) + count(z) + count(psi) == 5 * m + 2
    assert count(mul(k, y)) == count(k) + 2 * m
    assert orbit_count(k, z) == 1
    inv = inverse(t)
    d = []
    labels = []
    for i in range(m):
        for r, q in enumerate((0, -1, -2, 1, 2)):
            j = i
            w = []
            for _ in range(abs(q)):
                if q > 0:
                    w.append(j + 1)
                    j = t[j]
                else:
                    j = inv[j]
                    w.append(-1 - j)
            d.append(5 * j + D[r])
            labels.append(tuple(w))
    assert mul(d, d) == mul(y, mul(d, z))
    x = [labels[j] for j in inverse(d)]
    b = mul(d, inverse(z))
    c = mul(d, inverse(k))
    assert c == mul(b, psi) and not word_rows(b, x)
    p = [0] * (5 * m)
    for name, row in enumerate(cycles(psi), 1):
        for j in row:
            p[j] = name
    u = [(-p[b[j]], p[j]) for j in range(5 * m)]
    assert not word_rows(c, u)
    v = []
    for i, j in enumerate(t):
        h = t[j]
        assert b[5 * i + 4] == 5 * j + 3 and b[5 * i] == 5 * h + 2
        assert x[5 * h + 2] == x[5 * j + 3] + x[5 * h + 3]
        row = (
            p[5 * i],
            -p[5 * i + 4],
            p[5 * j + 3],
            -p[5 * j + 4],
            p[5 * h + 3],
            -p[5 * h + 2],
        )
        assert cyclic_word(row) == cyclic_word(
            u[5 * j + 3] + u[5 * h + 3] + invert_word(u[5 * h + 2])
        )
        v.append(row)
    o = orbit_count(b, psi)
    full = rank(word_rows(c, x)) == m
    planar = count(psi) + count(c) + count(b) == 5 * m + 2 * o
    if planar:
        assert m - rank(word_rows(c, x)) == count(psi) - o - rank(v)
    else:
        assert not full
    return planar, full


def paired(a, b):
    return tuple(
        j
        for i in range(len(a))
        for j in (5 * a[i] + 4, 5 * i + 1, 5 * b[i] + 3, 5 * i + 2, 5 * i)
    )


def main():
    rng = Random(234043)
    total = 0
    for m in range(2, 7):
        z = tuple(range(1, m)) + (0,)
        unit = tuple(range(m))
        for a, b in ((z, unit), (unit, z), (z, inverse(z))):
            psi = paired(a, b)
            good = 0
            for t in permutations(unit):
                pl, full = test(psi, t)
                assert full == pl
                good += pl
                total += 1
            assert good == prod(
                comb(2 * len(r), len(r)) // (len(r) + 1) for r in cycles(mul(b, a))
            )
    other = 0
    for m in range(2, 10):
        y, z = copies(Y, m), copies(Z, m)
        psi = paired(tuple(range(1, m)) + (0,), tuple(range(m)))
        for _ in range(120):
            q = list(psi)
            i, j = rng.sample([i for i in range(5 * m) if i % 5 != 1], 2)
            q[i], q[j] = q[j], q[i]
            k = mul(inverse(q), z)
            if (
                count(k) + count(z) + count(q) != 5 * m + 2
                or orbit_count(k, z) > 1
                or count(mul(k, y)) != count(k) + 2 * m
            ):
                continue
            psi = tuple(q)
            other += test(psi, tuple(rng.sample(range(m), m)))[0]
            total += 1
    assert other
    print(
        f"Verified {total} substitutions including {other} planar tests after perturbing the paired ports."
    )


if __name__ == "__main__":
    main()
