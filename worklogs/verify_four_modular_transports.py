"""Check the four-generator modular quotient in traversal order."""

from collections import Counter

from verify_five_directed_returns import parts
from verify_four_block_full_return import path
from verify_modular_regular_48 import regular
from verify_nine_quaternion_comparisons import cyclic_class
from verify_uniform_eight_cycle import inv, perm

# X,Y,Z,T have codes 4,1,2,3.
TABLE = (
    ((), (), (), ()),
    ((), (), (3,), (3,)),
    ((), (1, -3), (), (1,)),
    ((), (2,), (3,), (4,)),
)
PIVOTS = {"AB01", "AB23", "AC02", "BD02", "BC13"}
WORDS = (
    (4,),
    (1,),
    (2,),
    (-4, 1),
    (-4, 2),
    (-4, 3),
    (-3, 1),
    (-3, 2),
    (-3, -2, 3, 1),
)


def rectangle(name):
    def reverse(w):
        return tuple(-i for i in reversed(w))

    i, j = map("ABCD".index, name[:2])
    a, b = map(int, name[2:])
    return cyclic_class(
        TABLE[i][a] + reverse(TABLE[j][a]) + TABLE[j][b] + reverse(TABLE[i][b])
    )


def check_table(rect):
    target = {cyclic_class(w): n for w, n in zip(WORDS, (1, 4, 3, 1, 1, 3, 4, 1, 1))}
    words = {s: rectangle(s) for s in set(rect.values())}
    assert {s for s, w in words.items() if not w} == PIVOTS
    assert Counter(w for w in words.values() if w) == target
    assert words["CD12"] == cyclic_class(WORDS[-1])


def check_reading(p, y, z, t):
    k = path(t, inv(p))
    d = path(t, y, inv(t), inv(z))
    expected = []
    for a in (k, path(t, inv(y)), path(t, inv(z))):
        expected.extend(cyclic_class(tuple(i + 1 for i in o)) for o in parts(a))
    expected.extend(
        cyclic_class(tuple(j for i in o for j in (i + 1, -z[d[i]] - 1)))
        for o in parts(d)
    )
    actual = []
    arrows = dict(enumerate((y, z, t, p), 1))
    arrows.update({-a: inv(r) for a, r in arrows.items()})
    for w in WORDS[5:]:
        for o in parts(path(*(arrows[a] for a in w))):
            at = o[0]
            row = []
            for i in o:
                assert at == i
                for a in w:
                    if a == 3:
                        row.append(at + 1)
                    at = arrows[a][at]
                    if a == -3:
                        row.append(-at - 1)
            assert at == o[0]
            actual.append(cyclic_class(tuple(row)))
    assert sorted(expected) == sorted(actual)
    return k, d


def check_positive(b, z0, rect):
    p = perm(8, (0, 1, 2, 4, 5, 6, 7, 3))
    y = perm(8, (0, 1, 2), (3, 4, 5), (6, 7))
    ell = (7, 6, 4, 3, 5, 0, 1, 2)
    z = path(ell, y, inv(ell))
    t = path(ell, y)
    k, d = check_reading(p, y, z, t)
    assert all(len(parts(a)) + len(parts(path(a, inv(p)))) == 9 for a in (y, z))
    assert d == perm(8) and len(parts(k)) == 3
    letters = {inv(ell)[i]: j for j, o in enumerate(parts(y), 1) for i in o}
    assert all(letters[z[i]] == letters[i] for i in z)

    def products(a):
        return sorted(cyclic_class(tuple(letters[i] for i in o)) for o in parts(a))

    assert products(ell) == products(path(t, inv(z)))
    # The inverse L rotation gives the same classes on the Y letters.
    assert products(ell) == sorted(
        cyclic_class(w) for w in ((1, 3, 1, 2, 2), (1, 3), (2,))
    )
    arrows = dict(enumerate((y, z, t, p), 1))
    arrows.update({-a: inv(r) for a, r in arrows.items()})
    identities = {
        s
        for s in rect.values()
        if not rectangle(s) or path(*(arrows[a] for a in rectangle(s))) == perm(8)
    }
    assert identities == PIVOTS | {"CD12"}
    marked = {i for i, s in rect.items() if s in identities}
    assert sorted(marked) == [16, 17, 18, 20, 21, 23, 32, 33, 35, 36, 37, 38]
    keep = {i for i in marked if path(b, z0)[i] not in marked}
    assert keep == {16, 17, 38}
    keep = {i for i in keep if path(z0, b, inv(z0))[i] in marked}
    assert keep == {16, 17}
    assert {i for i in keep if path(b, z0, b, z0)[i] in marked} == {16}


def check_two_full():
    p = perm(8, tuple(range(8)))
    q = perm(8, (0, 1, 2, 5, 4, 3, 7, 6))
    u = perm(8, (0, 1, 2))
    v = perm(8, (3, 4), (6, 7))
    y, z, t = path(inv(u), p), path(inv(v), p), path(inv(q), p)
    assert all(
        len(parts(a)) + len(parts(path(inv(a), r))) == 9 for a in (u, v) for r in (p, q)
    )
    k, d = check_reading(p, y, z, t)
    assert k == inv(q) and d == path(k, p, inv(u), inv(k), inv(p), v)
    f = {i: j for j, o in enumerate(parts(u, v)) for i in o}
    for a in (k, path(k, u), path(k, v)):
        assert all(
            not cyclic_class(tuple(x for i in o for x in (-f[i], f[k[i]])))
            for o in parts(a)
        )
    agreed = []
    for o in parts(d):
        raw = tuple(x for i in o for x in (-f[i], f[k[i]], -f[k[z[d[i]]]], f[z[d[i]]]))
        new = tuple(
            x for i in o for x in (f[p[inv(v)[i]]], -f[i], f[k[i]], -f[p[k[i]]])
        )
        assert cyclic_class(raw) == cyclic_class(new)
        agreed.append(cyclic_class(new))
    assert any(agreed)


if __name__ == "__main__":
    b, z, rect = regular()
    check_table(rect)
    check_positive(b, z, rect)
    check_two_full()
    print(
        "Nine classes, lifted products, joint potentials and six-rectangle marker verified"
    )
