"""Check the fusions on a fixed five-point block action."""

from itertools import permutations

from verify_one_registration_planes import cyclic, plane
from verify_residue_complements import cycles, inv


def comp(*factors):
    a = factors[0]
    for b in factors[1:]:
        a = tuple(a[i] for i in b)
    return a


def lift(w, maps):
    m = len(maps[0])
    return tuple(m * j + x for j, h in zip(w, maps, strict=True) for x in h)


def length(w):
    return len(w) - len(cycles(w))


def prefix(w, v):
    return length(w) + length(comp(inv(w), v)) == length(v)


def reverse(w):
    return tuple(-x for x in reversed(w))


def simplify(w):
    a = []
    for x in w:
        if a and a[-1] == -x:
            a.pop()
        else:
            a.append(x)
    while len(a) > 1 and a[-1] == -a[0]:
        a = a[1:-1]
    return tuple(a)


def check(v, y, z, d, j):
    m = len(v)
    e = tuple(range(m))
    assert prefix(y, v) and prefix(z, v) and comp(d, d) == comp(y, d, z)
    assert prefix(j, inv(z)) and prefix(j, comp(z, inv(d)))
    a = comp(d, j, inv(d))
    w = comp(y, a)
    u = comp(inv(d), inv(y))
    p = lift((4, 0, 1, 2, 3), (v, e, e, e, e))
    q = lift((1, 2, 0, 4, 3), (e, w, inv(y), e, e))
    t = lift((1, 4, 3, 2, 0), (d, u, u, comp(w, d), comp(d, inv(z))))
    r = lift((3, 2, 1, 4, 0), (e, e, e, comp(z, j), inv(z)))
    assert comp(inv(t), q, t) == r
    assert plane(p, q) and plane(p, r) and len(cycles(t)) == len(cycles(q))
    letters = {i: k for k, block in enumerate(cycles(j), 1) for i in block}
    assign = {}
    for i in range(m):
        assign[d[i]] = letters[i]
        assign[3 * m + i] = m + 1 + i
    site = {}
    for block in cycles(q):
        labels = [assign[i] for i in block if i in assign]
        assert len(set(labels)) == 1
        site.update((i, labels[0]) for i in block)
    rows = []
    sub = {}
    for block in cycles(t):
        word = tuple(site[i] for i in block)
        if min(block) < m:
            assert len(word) == 3 and max(word) == word[-1]
            sub[word[-1]] = reverse(word[:2])
        else:
            rows.append(word)
    assert len(sub) == m
    zi = inv(z)
    expected = [
        tuple(
            x for i in block for x in (-letters[d[zi[i]]], -letters[zi[i]], letters[i])
        )
        for block in cycles(j)
    ]
    actual = [tuple(x for i in row for x in sub.get(i, (i,))) for row in rows]
    assert sorted(map(cyclic, expected)) == sorted(map(cyclic, actual))
    return expected


def modular():
    v = tuple((i + 1) % 10 for i in range(10))
    d = (0, 9, 4, 6, 7, 1, 8, 2, 3, 5)
    j = (1, 0, 2, 3, 4, 6, 5, 9, 7, 8)
    a = comp(v, d)
    e = tuple(range(10))
    assert comp(a, a) == comp(d, d, d) == e
    assert len(cycles(a)) == 5 and len(cycles(d)) == 4
    rows = [simplify(w) for w in check(v, v, v, d, j)]
    assert rows == [
        (-5, -6),
        (-6, -1, 2),
        (-4, -2, 3),
        (-5, -3, 4),
        (-6, -4, 5, -1),
        (-6, -5, 6, -3, -2),
    ]
    for letter, word in ((5, (-6,)), (6, (-1, 2)), (4, (-2, 3)), (2, (1, -3))):
        sub = {letter: word, -letter: reverse(word)}
        rows = [simplify(k for i in w for k in sub.get(i, (i,))) for w in rows]
        rows.remove(())
    assert rows == [(-1,), (-3, -1)]


def main():
    modular()
    count = 0
    for m in range(1, 6):
        v = tuple((i + 1) % m for i in range(m))
        perms = list(permutations(range(m)))
        for z in perms:
            if not prefix(z, v):
                continue
            zi = inv(z)
            roots = [j for j in perms if prefix(j, zi)]
            for d in perms:
                y = comp(d, d, zi, inv(d))
                if not prefix(y, v):
                    continue
                for j in roots:
                    if prefix(j, comp(z, inv(d))):
                        check(v, y, z, d, j)
                        count += 1
    print("Five-block lifts and word substitutions checked", count)


if __name__ == "__main__":
    main()
