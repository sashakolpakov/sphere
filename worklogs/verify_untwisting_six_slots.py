"""Check signed transports, twists, noncommuting labels and marked recovery."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_alternating_register_layers import cycles, reduce_word
from verify_two_square_powers import prefix
from verify_uniform_eight_cycle import inv, inverse, mul, perm, transitive


def classes(*moves):
    names = list(range(len(moves[0])))
    for move in moves:
        for i, j in enumerate(move):
            if names[i] != names[j]:
                x, y = sorted((names[i], names[j]))
                names = [x if a == y else a for a in names]
    return tuple(names)


def components(*rows):
    return classes(*(mul(inv(rows[0]), r) for r in rows[1:]))


def tree(left, right, edges, rng):
    vertices = {(k, i) for k, row in enumerate([left, right]) for i in row}
    parts = {v: v for v in vertices}
    used = []
    for cycle in rng.sample(edges, len(edges)):
        i = rng.choice(cycle)
        x, y = parts[0, left[i]], parts[1, right[i]]
        if x != y:
            used.append(i)
            parts = {v: (x if t == y else t) for v, t in parts.items()}
    assert len(used) == len(vertices) - 1
    return used


def common_cycle(p, d):
    order = p
    while True:
        names = {i: row[0] for row in cycles(order) for i in row}
        if not any(names.values()):
            break
        q = mul(inv(order), d)
        i = next(i for i, j in enumerate(q) if names[i] != names[j])
        order = mul(order, perm(len(p), (i, q[i])))
    assert prefix(p, order) and prefix(d, order)
    return order


def products(*words):
    return reduce_word([x for w in words for x in w])


def build(a, b, c, d, tx, tz, singles):
    m = len(a)

    def slot(name, i):
        return 6 * i + "xyzXYZ".index(name)

    n = 6 * m + len(tz)
    C = perm(
        n,
        *[[slot(s, i) for s in triple] for i in range(m) for triple in ("xyz", "YXZ")],
    )
    sigma = list(range(n))
    for i in range(m):
        for s, t, j in [("x", "X", a[i]), ("y", "Y", c[i])]:
            u, w = slot(s, i), slot(t, j)
            sigma[u], sigma[w] = w, u
        sigma[slot("z", i)] = slot("Z", b[i])
        sigma[slot("Z", d[i])] = slot("z", i)
    q = mul(sigma, inv(C))
    p = inv(q + tuple(n + q[inv(C)[i]] for i in range(n)))
    v = perm(2 * n, *[(i, n + C[i]) for i in range(n)])
    f = mul(inv(p), v, p)
    assert f == tuple((i + n) % (2 * n) for i in range(2 * n))

    def score():
        r = mul(p, f, v, f)
        assert r == mul(v, p, v, inv(p), v, p)
        return len(cycles(r)) + len(cycles(p)) + len(cycles(v))

    assert score() == 2 * n + 2 * (len(singles) + len(tx) + len(tz) + 1 + len(tz))

    def cut(target):
        nonlocal v, f
        t = perm(2 * n, (target, target + n))
        v = mul(v, p, t, inv(p))
        f = mul(f, t)
        assert f == mul(inv(p), v, p)

    for i in tx + singles:
        before = score()
        cut(slot("X", a[i]))
        assert score() >= before - 2
    for i in tx + singles:
        j = a[i]
        r = mul(p, f, v, f)
        assert r[slot("Z", j)] == slot("y", i)
        assert r[slot("y", i)] == n + slot("Y", j)
        before = score()
        x = slot("x", i)
        if i in tx:
            cut(x)
        else:
            p = mul(p, perm(2 * n, (x, n + x)))
        assert score() >= before
    extras = {}
    for k, i in enumerate(tz):
        before = score()
        u = slot("Z", b[i])
        t = 6 * m + k
        extras[i] = t
        p = mul(p, perm(2 * n, (u, t), (u + n, t + n)))
        assert score() >= before - 4
    assert f == mul(inv(p), v, p)
    dd = mul(f, v, f)
    x = mul(f, v)
    assert {len(w) for w in cycles(x)} <= {1, 3, 6}
    assert len([i for i, j in enumerate(dd) if i == j]) == 4 * len(tx) + 2 * len(
        singles
    )
    assert mul(dd, x, dd) == inv(x) and mul(x, x, p) == mul(dd, p, dd, x)
    assert transitive(p, v) and transitive(p, dd) and score() == 2 * n + 2
    assert len(cycles(common_cycle(p, dd))) == 1
    # Read the second equation of (1) directly on F-antisymmetric labels.
    val = [[i + 1] if f[i] != i else [] for i in range(n)]
    val += [inverse(w) for w in val]
    actual = []
    for i in range(2 * n):
        j = p[i]
        if j < n and j != v[j]:
            word = products(val[j], val[x[j]], inverse(val[i]))
            assert word == products(val[j], inverse(val[v[j]]), inverse(val[i]))
            actual.append(tuple(word))

    def words(values):
        out = []
        for i in range(m):

            def at(s, i=i):
                j = {"X": a[i], "Y": c[i]}.get(s, i)
                return values[slot(s, j)]

            u, w, z, X, Y = map(at, "xyzXY")
            Z = values[slot("Z", b[i])]
            revZ = values[slot("Z", a[i])]
            if i in tx + singles:
                assert not X
            else:
                out.append(products(w, z, inverse(X)))
            if i in tx:
                assert not u
            else:
                out.append(
                    products(
                        revZ, values[slot("Y", a[i])], u if i in singles else inverse(u)
                    )
                )
            out.append(products(z, u, inverse(Y)))
            out.append(
                products(values[slot("X", c[i])], values[slot("Z", c[i])], inverse(w))
            )
            out.append(
                products(values[slot("Y", d[i])], values[slot("X", d[i])], inverse(z))
            )
            if i in extras:
                t = values[extras[i]]
                out.extend([products(u, w, inverse(t)), products(t, t, inverse(Z))])
            else:
                out.append(products(u, w, inverse(Z)))
        return out

    assert Counter(actual) == Counter(map(tuple, words(val)))
    # Neither signs nor slot types encode any local index.
    marks = [
        (("xyzXYZ"[i % 6] if i < 6 * m else "t"), s) for s in [1, -1] for i in range(n)
    ]
    recover(p, f, v, marks, (a, b, c, d))
    return words


def recover(p, f, v, marks, rows):
    # Restrict P, ignoring names of the singleton slots.
    m = len(rows[0])
    p = list(p)
    for i, mark in enumerate(marks):
        if mark[0] != "t":
            while marks[p[i]][0] == "t":
                p[i] = p[p[i]]
    by_type = {
        mark: [i for i, s in enumerate(marks) if s == mark] for mark in set(marks)
    }
    x = by_type["x", 1]
    X = by_type["X", 1]

    def get(i, mark):
        assert marks[i] == mark
        return i

    def y(i):
        return get(f[v[i]], ("y", 1))

    # In the first sets, +X maps to +y and +y maps to +X.
    bnodes = {y(i): i for i in x}
    aa = {bnodes[p[j]]: j for j in X}
    cc = {i: get(p[y(i)], ("X", 1)) for i in x}
    # The other sets contain -x and -X. Propagate both marks by a and c.
    xn = by_type["x", -1]
    Xn = by_type["X", -1]
    zn = {get(f[v[i]], ("z", -1)): i for i in xn}
    yn = {get(v[i], ("Y", 1)): i for i in Xn}
    an = {zn[p[j]]: j for j in Xn}
    cn = {get(v[p[i]], ("x", -1)): j for i, j in yn.items()}
    assert len(cn) == m
    corr = {i: f[i] for i in x + X if f[i] != i}
    while True:
        old = len(corr)
        for l, r in [(aa, an), (cc, cn)]:
            for i, j in l.items():
                if i in corr:
                    corr[j] = r[corr[i]]
                if j in corr:
                    corr[i] = {v: k for k, v in r.items()}[corr[j]]
        if old == len(corr):
            break
    assert len(corr) == 2 * m
    # b via +Z -> +x, d via +z -> +Y
    bb = {get(p[f[v[j]]], ("x", 1)): j for j in X}
    dest = {k: j for j, k in corr.items()}
    dd = {i: dest[yn[p[v[corr[i]]]]] for i in x}
    actual = [tuple(X.index(move[i]) for i in x) for move in [aa, bb, cc, dd]]
    assert tuple(actual) == rows


def label_test(rows, tx, tz, singles):
    # In a second run make the tree edges single cuts too. This permits
    # nontrivial AC values, testing the ordered products without commuting.
    a, b, c, d = rows
    m = len(a)
    ia, ib, ic, _ = map(inv, rows)
    abc, acd, abd, bcd = (
        components(*s) for s in [(a, b, c), (a, c, d), (a, b, d), (b, c, d)]
    )
    # Formal words V_abc^{-1} U_acd are constant along a,c.
    V = [[1 + i] for i in abc]
    U = [[1 + m + i] for i in acd]
    J = [products(inverse(v), u) for v, u in zip(V, U, strict=True)]
    # Pin the two potential lists against each other on the bd tree.
    K, N = {abd[0]: [2 * m + 1]}, {}
    while True:
        old = len(K) + len(N)
        for i in tz:
            if abd[i] in K:
                N[bcd[i]] = products(K[abd[i]], inverse(V[i]))
            if bcd[i] in N:
                K[abd[i]] = products(N[bcd[i]], V[i])
        if old == len(K) + len(N):
            break
    selected = tx + singles
    p = [None] * m
    for i in selected:
        p[ic[a[i]]] = inverse(K[abd[i]])
        p[i] = products(inverse(J[i]), p[ic[a[i]]])
    pp = [p[ic[j]] for j in range(m)]
    L = [products(K[abd[i]], p[i]) for i in range(m)]
    M = [products(N[bcd[i]], V[i], p[i]) for i in range(m)]
    LL = [products(K[abd[ia[j]]], pp[j]) for j in range(m)]
    MM = [products(N[bcd[ic[j]]], U[ic[j]], pp[j]) for j in range(m)]
    z = [products(MM[d[i]], inverse(LL[d[i]])) for i in range(m)]
    zz = [products(L[ib[j]], inverse(M[ib[j]])) for j in range(m)]
    assert all(not zz[b[i]] for i in tz)
    slots = [
        w
        for i in range(m)
        for w in (L[i], inverse(M[i]), z[i], inverse(LL[i]), MM[i], zz[i])
    ]
    slots.extend([] for _ in tz)
    for i in range(m):
        h = products(inverse(M[i]), z[i], L[i])
        assert h == products(inverse(p[i]), J[i], p[i]) and h
        for j in [a[i], c[i]]:
            assert h == products(inverse(LL[j]), zz[j], MM[j])
    words = build(*rows, [], tz, selected)
    assert not any(words(slots))


def check(rows, rng):
    a, b, c, d = rows
    ac = cycles(mul(inv(c), a))
    bd = cycles(mul(inv(d), b))
    assert all(len(w) == 2 for w in ac)
    tx = tree(components(a, b, c), components(a, c, d), ac, rng)
    tz = tree(components(a, b, d), components(b, c, d), bd, rng)
    singles = [rng.choice(w) for w in ac if set(w).isdisjoint(tx)]
    build(*rows, tx, tz, singles)
    label_test(rows, tx, tz, singles)
    return len(singles)


def coxeter(width):
    # Adjacent transpositions 0,1,3,2, with any cuts between the intervals.
    letters = list(range(width))

    def move(p, j):
        q = list(p)
        q[j], q[j + 1] = q[j + 1], q[j]
        return tuple(q)

    def odd(p):
        return sum(x > y for j, x in enumerate(p) for y in p[j + 1 :]) % 2

    pos, neg = ([p for p in permutations(letters) if odd(p) == s] for s in (0, 1))
    return tuple(tuple(neg.index(move(p, j)) for p in pos) for j in (0, 1, 3, 2))


def main():
    rng = Random(718)
    tests = [
        tuple(tuple(i ^ k for i in range(m)) for k in shifts)
        for m, shifts in [(2, (0, 0, 1, 0)), (4, (0, 2, 1, 2)), (8, (0, 2, 1, 4))]
    ]
    tests.append(coxeter(5))
    for case in tests:
        count = check(case, rng)
        print("Black sites", len(case[0]), "negative wires", count)


if __name__ == "__main__":
    main()
