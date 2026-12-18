"""Check the two cycle-incidence trees and the cube relations in the flag mother."""

from itertools import permutations
from random import Random

from regina import engine as regina
from verify_complementary_positive_systems import positive_group
from verify_three_block_twisted_square import (
    anchor,
    cycles,
    inverse,
    product,
    word_rows,
)


def length(p):
    return len(p) - len(cycles(p))


def prefix(a, b):
    return length(a) + length(product(inverse(a), b)) == length(b)


def tree(p, s, first, last):
    parent = {}

    def root(i):
        while parent.setdefault(i, i) != i:
            i = parent[i]
        return i

    def vertices(j, row):
        return {i: (j, k) for k, cyc in enumerate(cycles(row)) for i in cyc}

    a = vertices(0, p)
    b = vertices(1, s)
    for i in range(len(p)):
        if first <= i < last:
            continue
        x, y = root(a[i]), root(b[i])
        assert x != y
        parent[x] = y
    assert len({root(i) for i in [*a.values(), *b.values()]}) == 1


def check(b, c, r, l):
    n = len(b)
    d = product(c, b)
    a = product(inverse(r), inverse(d))
    y = product(d, inverse(c))
    z = product(inverse(b), d)
    q = product(c, product(r, inverse(c)))
    assert product(d, d) == product(y, product(d, z))
    assert product(d, r) == product(y, product(q, product(inverse(y), d)))
    p = tuple(n + i for i in b) + tuple(2 * n + i for i in c) + a
    t, u = anchor(n)
    t = l + t[n:]
    u = u[: 2 * n] + tuple(2 * n + i for i in l)
    s, f = product(t, p), product(u, p)
    assert product(p, product(p, p))[:n] == inverse(r)
    target = n + 1 + length(r)
    for row, v, w in ((s, z, r), (f, y, q)):
        vw = product(v, w)
        assert (len(cycles(row)) == target) == (prefix(v, vw) and prefix(vw, l))
    if not len(cycles(s)) == len(cycles(f)) == target:
        return None
    tree(p, s, 0, n)
    tree(p, f, n, 2 * n)
    names = [(i + 1,) for i in range(n)]
    bi = inverse(b)
    first = names + [(-1 - i, 1 + z[i]) for i in bi] + [(-1 - i,) for i in bi]
    second = [(1 + i, -1 - b[i]) for i in range(n)] + names + [(-1 - i,) for i in a]
    for row, labels in ((s, first), (f, second)):
        assert not word_rows(p, labels) and not word_rows(row, labels)
    small = regina.GroupPresentation(n)
    for i in range(n):
        for rel in (((i, 1), (d[i], 1), (z[i], -1)), ((i, 1), (r[i], -1))):
            word = regina.GroupExpression()
            for x, sign in rel:
                word.addTermLast(x, sign)
            small.addRelation(word)
    small.simplify()
    full = positive_group((p, s, f))
    assert small.abelianisation() == full.abelianisation()
    if not small.countRelations() and not full.countRelations():
        assert small.countGenerators() == full.countGenerators()
        return full.countGenerators()
    return -1


def verify():
    b, c, l = (1, 3, 2, 4, 0), (4, 1, 3, 2, 0), (4, 2, 0, 1, 3)
    assert check(b, c, tuple(range(5)), l) == 1
    assert check(b, c, (2, 1, 0, 3, 4), l) == 0
    rng = Random(13442)
    eligible = moved = 0
    for n in range(2, 13):
        full = tuple((i + 1) % n for i in range(n))
        ident = tuple(range(n))

        def sample(n=n):
            return tuple(rng.sample(range(n), n))

        tests = [(ident, ident, full)]
        if n <= 4:
            pool = list(permutations(range(n)))
            tests.extend((b, c, r) for b in pool for c in pool for r in pool)
        else:
            tests.extend((sample(), sample(), sample()) for _ in range(60))
            for _ in range(20):
                b, c, r = [list(ident) for _ in range(3)]
                for row in (b, c, r):
                    i, j = rng.sample(range(n), 2)
                    row[i], row[j] = j, i
                tests.append(tuple(map(tuple, (b, c, r))))
        for b, c, r in tests:
            if check(b, c, r, full) is not None:
                eligible += 1
                moved += r != ident
    print("Verified the free generator and its elimination.")
    print(
        "Paired tree and group checks", eligible, "including nonidentity cubes", moved
    )


if __name__ == "__main__":
    verify()
