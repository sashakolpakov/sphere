"""Check cut and rejoining identities on the two rows and the native paths."""

from random import Random

from verify_nielsen_permutation import (
    count,
    cycles,
    inverse,
    path_pair,
    product,
    regina,
    returns,
    rho_of,
    row_perm,
)


def orbits(*args):
    labels = list(range(len(args[0])))
    for p in args:
        for i, j in enumerate(p):
            a, b = labels[i], labels[j]
            if a != b:
                labels = [a if x == b else x for x in labels]
    return len(set(labels))


def data(r, m):
    t, n = returns(r, m)
    a = row_perm(product(n, t))
    h = product(a, inverse(r))
    j = tuple(x + m for x in inverse(product(n, t))) + product(n, t)
    assert product(j, j) == tuple(range(2 * m))
    return t, n, j, h


def groups(r, extra=()):
    m = len(r) // 2
    g = regina.GroupPresentation(2 * m)
    for i, j in enumerate(r):
        w = regina.GroupExpression()
        w.addTermLast(i, 1)
        if i < m:
            w.addTermLast(i + m, 1)
        w.addTermLast(j, -1)
        g.addRelation(w)
    for i, j in enumerate(extra):
        if i != j:
            w = regina.GroupExpression()
            w.addTermLast(m + i, 1)
            w.addTermLast(m + j, -1)
            g.addRelation(w)
    g.simplify()
    return g


def cut(t, lists, indices):
    m = len(t)
    z = list(range(m))
    for a in lists:
        starts = [x for i, x in enumerate(a) if not i or x in indices]
        for i, j in zip(starts, starts[1:] + starts[:1]):
            z[i] = j
    pi = tuple(z)
    r = rho_of(t, lists)
    ident = tuple(range(m))
    u = pi + tuple(i + m for i in ident)
    v = ident + tuple(i + m for i in pi)
    p = product(u, inverse(v))
    r0 = product(inverse(v), r)
    d = m - count(pi)
    s = count(t)

    assert count(r) == s and count(r0) == s + d
    a, n, j, h = data(r0, m)
    a1, n1, j1, h1 = data(r, m)
    assert t == a == a1 and product(pi, n) == n1
    assert product(product(u, j), inverse(u)) == j1
    assert product(product(u, h), inverse(v)) == h1
    assert count(product(j, h)) == s + 2 * d
    y, _, z = path_pair(r, product(n1, t))
    assert orbits(y, z) == orbits(j1, h1)
    g0 = groups(r0, pi)
    g = groups(r)
    assert g.abelianisation() == g0.abelianisation()
    if not (g.countRelations() or g0.countRelations()):
        assert g.countGenerators() == g0.countGenerators()
    if orbits(j1, h1) > 1:
        assert g.countGenerators() or orbits(r, row_perm(ident)) > 1
        return
    assert orbits(p, h, j) == 1
    b = orbits(j, h)
    l = orbits(p, h)
    first = m + 2 * b - s - 2 * d - count(h)
    second = 2 * d + 2 * l - count(h) - count(product(p, h))
    tree = count(h) - b - l + 1
    assert min(first, second, tree) >= 0 and first % 2 == second % 2 == 0
    assert first + second + 2 * tree == m + 2 - s - count(h1)
    return first, second, tree, b


def main():
    rng = Random(812)
    results = []
    for m in range(1, 13):
        for _ in range(10):
            t = tuple(rng.sample(range(m), m))
            ls = [[] for i in t]
            v = rng.sample(range(m), m)
            for block in cycles(t):
                ls[rng.choice(block)].append(v.pop())
            for i in v:
                ls[rng.randrange(m)].append(i)
            for indices in (set(), set(t), set(rng.sample(range(m), m // 2))):
                if result := cut(t, ls, indices):
                    results.append(result)

    for k in range(1, 13):
        t = tuple(i ^ 1 for i in range(2 * k)) + (2 * k,)
        ls = [[] for i in t]
        ls[-1] = list(range(0, len(t), 2))
        for i in range(0, 2 * k, 2):
            ls[i] = [i + 1]
        assert not groups(rho_of(t, ls)).countGenerators()
        assert cut(t, ls, set(t)) == (0, 0, 0, 2 * k + 1)
    assert all(max(v) > 0 for v in zip(*results))
    print("Verified the two defects, the orbit tree and the additional relations.")


if __name__ == "__main__":
    main()
