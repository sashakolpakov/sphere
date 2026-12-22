"""Transposed positive systems with assignments in the permutations of 3 items."""

from itertools import permutations, product

from verify_tree_collision import cycles, inv, mul

group = tuple(permutations(range(3)))
one = group[0]


def plane(a, b):
    seen = {0}
    for _ in a:
        seen.update(b[i] for i in list(seen))
        seen.update(a[i] for i in list(seen))
    return (
        len(seen) == len(a)
        and len(cycles(a)) + len(cycles(b)) + len(cycles(mul(inv(b), a))) == len(a) + 2
    )


def words(x, k, z):
    return all(z[i] == z[k[i]] for i in k) and all(
        mul(*(z[i] for i in row)) == one for row in cycles(x)
    )


def assignments(x, k):
    classes = cycles(k)
    z = [None] * len(x)
    for labels in product(group, repeat=len(classes)):
        for row, value in zip(classes, labels):
            for i in row:
                z[i] = value
        if words(x, k, z):
            yield tuple(z)


def transport(x, k, z, o):
    assert words(k, x, z)
    u = [None] * len(x)
    for j, row in enumerate(cycles(k)):
        u[row[0]] = group[(j + 2) % 6]
        for i in row:
            a = mul(u[i], z[i])
            assert u[k[i]] in (None, a)
            u[k[i]] = a
    d = [mul(u[i], inv(u[x[i]])) for i in range(len(x))]
    cycles_k = cycles(k)
    name = {i: j for j, row in enumerate(cycles_k) for i in row}
    s = {0: group[3]}
    t = {}
    face = mul(inv(x), inv(k), x, k)
    for i, j in enumerate(face):
        assert mul(inv(d[i]), d[k[i]]) == mul(u[k[x[i]]], inv(u[k[x[j]]]))
    for _ in range(len(x)):
        for i in x:
            a, b = name[i], name[x[i]]
            if a in s:
                t[b] = mul(s[a], d[i])
            if b in t:
                s[a] = mul(t[b], inv(d[i]))
    for i in x:
        assert mul(s[name[i]], d[i]) == t[name[x[i]]]
    a = tuple(mul(s[name[i]], u[i]) for i in range(len(x)))
    w = tuple(a[inv(x)[i]] for i in range(len(x)))
    w = tuple(mul(inv(w[o]), v) for v in w)
    v = tuple(mul(w[i], inv(w[x[i]])) for i in range(len(x)))
    assert w[o] == one and all(w[k[i]] == mul(w[i], z[i]) for i in x)
    assert words(x, k, v)
    return v, w


def test(x, k):
    assert plane(x, mul(inv(k), x, k))
    assert plane(k, mul(inv(x), k, x))
    direct = set(assignments(x, k))
    transpose = set(assignments(k, x))
    nonabelian = 0
    for o in (0, len(x) - 1):
        images = set()
        for z in transpose:
            v, w = transport(x, k, z, o)
            images.add(v)
            t, h = transport(k, x, v, o)
            assert z == t
            assert all(inv(w[i]) == h[i] for i in x)
            nonabelian += any(mul(a, b) != mul(b, a) for a, b in product(w, repeat=2))
        assert images == direct
    return len(direct), nonabelian


def main():
    assert test((1, 2, 0, 3), (3, 1, 0, 2)) == (1, 0)
    assert test((4, 2, 0, 5, 1, 3), (3, 4, 5, 2, 1, 0)) == (16, 12)


if __name__ == "__main__":
    main()
