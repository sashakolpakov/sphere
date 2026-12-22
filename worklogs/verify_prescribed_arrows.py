"""Test the prescribed-arrow square in both directions, including missing names."""

from itertools import combinations, permutations
from random import Random

from verify_involution_square_trees import (
    address,
    construct,
    flag_matchings,
    regina,
)
from verify_positive_shores import add_three, signs
from verify_residue_complements import cycles, inv, mul
from verify_three_letter_square_root import orbits


def table(a, c, marks):
    q = len(a)
    n = 2 * q + len(marks)
    z = list(c) + [q + i for i in a] + list(range(2 * q, n))
    y = list(range(n))
    for i in range(q):
        other = marks[i][0] if i in marks else i
        y[other], y[q + i] = q + i, other
    for w, d in marks.values():
        assert a[a[d]] == d
        z[q + a[d]] = w
        z[w] = q + d
    return tuple(y), tuple(z)


def inspect(a, c, marks, v, y, z):
    q = len(a)
    b = tuple(q + i for i in v) + inv(v) + tuple(range(2 * q, len(y)))
    D = mul(b, z)
    t = tuple(marks[i][1] if i in marks else v[i] for i in range(q))
    ok = mul(t, v, c) == mul(a, v)
    assert ok == (mul(D, b) == mul(y, D)) == (mul(D, D) == mul(y, D, z))
    if not ok:
        return None
    assert {v[j] for j in marks} == {d for _, d in marks.values()}
    p = mul(inv(t), a)
    assert p == mul(v, c, inv(v))
    if len(orbits(y, z)) == 1:
        partial = {i: v[i] for i in range(q) if i not in marks}
        for row in cycles(c):
            root = next(i for i in row if i in partial)
            for _ in row:
                partial[c[root]] = p[partial[root]]
                root = c[root]
        assert tuple(partial[i] for i in range(q)) == v
    # Compare the reduced signed equations letter by letter in the free group.
    letters = [i + 1 for i in range(q)] + [-i - 1 for i in inv(v)] + [0] * len(marks)
    cinv = inv(c)
    for j in range(q):
        i = cinv[j]
        old = tuple(a for a in (letters[i], letters[z[b[i]]], -letters[z[i]]) if a)
        expected = (i + 1,) + (() if v[j] in marks else (-v[j] - 1,)) + (-j - 1,)
        assert old == expected
    return b, D


def small():
    checks = solutions = 0
    a = (1, 0, 3, 2, 5, 4)
    c = (1, 2, 0, 4, 5, 3)
    allv = list(permutations(range(6)))
    for f in (0, 1, 2):
        for domain in combinations(range(6), f):
            marks = {j: (12 + k, 2 * k + 1) for k, j in enumerate(domain)}
            y, z = table(a, c, marks)
            for v in allv:
                solutions += inspect(a, c, marks, v, y, z) is not None
                checks += 1
    print(f"Checked {checks} candidate equations. Passing numerical tests = {solutions}.")


def read(b, z, rng, check=None):
    D = mul(b, z)
    y = mul(D, b, inv(D))
    sign = signs(b, z)
    fixed = [i for i, j in enumerate(b) if i == j]
    assert fixed
    left = [i for i in range(len(b)) if sign[i] != sign[fixed[0]]]
    rng.shuffle(left)
    q = len(left)
    e = [D[i] for i in left]
    lookup = {i: k for k, i in enumerate(e)}
    holes = {D[b[i]]: k for k, i in enumerate(left) if D[b[i]] in fixed}
    assert set(holes) == set(fixed)
    leaves = [i for i in left if y[i] == i]
    rng.shuffle(leaves)
    ell = [leaves.pop() if D[b[i]] in holes else D[b[i]] for i in left]
    assert not leaves
    lo = {i: k for k, i in enumerate(ell)}
    c = tuple(lo[z[i]] for i in ell)
    a = tuple(lookup[z[z[i]] if z[i] in holes else z[i]] for i in e)
    v = tuple(lookup[b[i]] for i in ell)
    marks = {j: (2 * q + k, lookup[z[i]]) for k, (i, j) in enumerate(holes.items())}
    names = inv(ell + e + list(holes))
    yy, zz = table(a, c, marks)
    assert all(len(cyc) in (2, 3) for p in (a, c) for cyc in cycles(p))
    assert all(any(i not in marks for i in cyc) for cyc in cycles(mul(v, c, inv(v))))
    assert len(orbits(yy, zz)) == 1
    assert sum(len(cycles(u)) for u in (yy, zz, mul(yy, zz))) == len(b) + 2
    bb, dd = inspect(a, c, marks, v, yy, zz)
    for old, new in ((b, bb), (D, dd), (y, yy), (z, zz)):
        assert mul(names, old, inv(names)) == new
    if check is not None:
        check(a, c, marks, v)
    return q, len(fixed)


def main():
    small()
    rng = Random(4540)
    for sph in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        rows = flag_matchings(sph)
        m = len(rows[0])
        rows = (tuple(range(m)), *rows)
        b, _, z, _, _ = construct(tuple(rows[i] for i in (3, 0, 2, 1)))
        c = mul(b, z, b)
        for k in range(m):
            b, c = add_three(b, c, address(24, k, m))
        z = mul(b, c, b)
        for _ in range(4):
            q, f = read(b, z, rng)
            assert q == 216 * sph.size()
        print(
            f"Recovered all arrows on {q} indices with {f} replacements in four namings."
        )


if __name__ == "__main__":
    main()
