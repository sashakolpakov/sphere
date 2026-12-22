"""Close the universal two-shore holes and verify both pure substitutions."""

from collections import Counter

from verify_involution_square_trees import address, construct, flag_matchings, regina
from verify_positive_shores import add_three, signs
from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_three_letter_square_root import orbits


def gadget(m):
    if m == 8:
        p = [(0, 1, 2), (3, 4), (5, 6, 7)]
        r = [(1, 5), (2, 3), (4, 7, 6)]
        powers = (0, 1, 1, 1, 0, 0, -1, -1)
    else:
        assert m == 11
        p = [(0, 1, 2), (3, 4), (5, 6, 7), (8, 9, 10)]
        r = [(1, 5, 8), (2, 9, 6), (3, 7), (4, 10)]
        powers = (0, 1, 0, -1, -1, 1, 0, 0, 1, 0, 0)
    return from_cycles(p), from_cycles([(0,), *r]), powers


def local(m):
    p, r, t = gadget(m)
    assert len(orbits(p, r)) == 1
    assert t[0] == 0 and t[1] == 1
    assert all(t[i] == t[p[i]] + t[r[i]] for i in range(1, m))
    y = list(range(2 * m))
    z = p + tuple(m + j for j in r)
    for i in range(1, m):
        u, w = r[i], m + p[i]
        y[u], y[w] = w, u
    assert y[0] == 0 and y[m + 1] == m + 1
    parts = orbits(y, z)
    assert len(parts) == 2 and m in parts[0] and m + 1 in parts[1]
    faces = cycles(mul(y, z))
    assert len(faces) == (4 if m == 8 else 5)
    assert (m in faces[0]) == (m == 11)
    assert len(cycles(y)) + len(cycles(z)) + len(faces) == 2 * m + 4
    print(m, "local chart", tuple(map(len, parts)), tuple(map(len, faces)))


def visible(b, z):
    d = mul(b, z)
    y = mul(d, b, inv(d))
    assert len(orbits(y, z)) == 1
    assert len(cycles(y)) + len(cycles(z)) + len(cycles(mul(y, z))) == len(b) + 2
    return y, d


def close(b, z, s, m):
    y, d = visible(b, z)
    assert b[s] == s
    h, u = y[s], d[s]
    assert y[u] == u
    cut = list(y)
    cut[h] = h
    cut[s] = s
    if m == 8:
        assert len(orbits(cut, z)) == 2
    n = len(b)
    left = list(range(n, n + m))
    right = [s, *range(n + m, n + 2 * m - 1)]
    bb = list(b) + [0] * (2 * m - 1)
    zz = list(z) + [0] * (2 * m - 1)
    p, r, _ = gadget(m)
    for i, (a, c) in enumerate(zip(left, right)):
        bb[a], bb[c] = c, a
        zz[a] = left[p[i]]
        if i:
            zz[c] = right[r[i]]
    bb, zz = tuple(bb), tuple(zz)
    yy, _ = visible(bb, zz)
    assert yy[h] == left[0] and yy[u] == right[1]
    assert all(yy[left[r[i]]] == right[p[i]] for i in range(1, m))
    assert len(cycles(mul(yy, zz))) - len(cycles(mul(y, z))) == (2 if m == 8 else 3)
    return bb, zz


def read(b, z, positive, size, f, m, inspect=None):
    y, d = visible(b, z)
    col = signs(b, z)
    left = [i for i in range(len(b)) if col[i] == col[positive]]
    right = [b[i] for i in left]
    q = len(left)
    assert all(i != j for i, j in enumerate(b))
    assert q == 216 * size + m * f
    ids = {i: k for k, pair in enumerate(zip(left, right)) for i in pair}
    p, r = [tuple(ids[z[i]] for i in row) for row in (left, right)]
    a = mul(inv(p), r, p)
    c = mul(inv(r), p, r)
    v = mul(inv(p), r)
    assert mul(v, v, c) == mul(a, v)
    assert mul(v, c, inv(v)) == p and mul(p, v) == r
    assert len(orbits(a, c)) == 1
    assert len(cycles(a)) + len(cycles(c)) + len(cycles(mul(a, c))) == q + 2
    expected = {2: 72 * size + f, 3: 24 * size + (2 if m == 8 else 3) * f}
    assert all(Counter(map(len, cycles(k))) == expected for k in [a, c, p, r])
    ell = [left[j] for j in r]
    e = [right[j] for j in p]
    assert all(y[i] == j for i, j in zip(ell, e))
    assert all(d[i] == j for i, j in zip(left, e))
    group = regina.GroupPresentation(q)
    for i in range(q):
        j = c[i]
        assert z[ell[i]] == ell[j]
        assert z[b[ell[i]]] == b[ell[v[j]]]
        w = regina.GroupExpression()
        for k, t in [(i, -1), (j, 1), (v[j], 1)]:
            w.addTermLast(k, t)
        group.addRelation(w)
    group.simplify()
    assert group.countGenerators() == 0
    if inspect is not None:
        inspect(p, r)
    return q


def check(sph, inspect=None):
    rows = flag_matchings(sph)
    n = len(rows[0])
    rows = (tuple(range(n)), *rows)
    b, _, z, _, _ = construct(tuple(rows[i] for i in (3, 0, 2, 1)))
    c = mul(b, z, b)
    for k in range(n):
        b, c = add_three(b, c, address(24, k, n))
    z = mul(b, c, b)
    fixed = [i for i, j in enumerate(b) if i == j]
    for m in (8, 11):
        bb, zz = b, z
        for s in fixed:
            bb, zz = close(bb, zz, s, m)
        q = read(bb, zz, bb[fixed[0]], sph.size(), len(fixed), m, inspect)
        print(
            "N, old fixed sites, local size, square degree",
            sph.size(),
            len(fixed),
            m,
            q,
        )


if __name__ == "__main__":
    for m in (8, 11):
        local(m)
    for sph in regina.Example3.threeSphere(), regina.Example3.simplicialSphere():
        check(sph)
