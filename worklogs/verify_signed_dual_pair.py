"""Checks for the order-two signed pairing and the one-join transfer."""

from itertools import permutations
from random import Random


def inv(a):
    r = list(a)
    for i, j in enumerate(a):
        r[j] = i
    return tuple(r)


def mul(*args):
    r = args[-1]
    for p in reversed(args[:-1]):
        r = tuple(p[i] for i in r)
    return r


def cycle_names(p):
    names = {}
    for i in range(len(p)):
        j = i
        while j not in names:
            names[j] = i
            j = p[j]
    return tuple(names[i] for i in range(len(p)))


def count(p):
    return len(set(cycle_names(p)))


def connected(p, q):
    seen = set()
    todo = [0]
    while todo:
        i = todo.pop()
        if i not in seen:
            seen.add(i)
            todo.extend([p[i], q[i]])
    return len(seen) == len(p)


def plane(p, q):
    return connected(p, q) and count(p) + count(q) + count(mul(p, inv(q))) == len(p) + 2


def disjoint(a, b):
    return a + tuple(len(a) + i for i in b)


def verify(f, d, n, j):
    m = len(n)
    assert mul(n, n) == tuple(range(m)) and all(i != u for i, u in enumerate(n))
    assert plane(f, d) and plane(f, mul(n, d, n))
    a = disjoint(f, mul(n, inv(d), n))
    b = disjoint(d, mul(n, inv(f), n))
    c = tuple((i + m) % (2 * m) for i in range(2 * m))
    assert plane(a, c) and plane(b, c)
    assert not connected(a, b)
    h = list(range(2 * m))
    h[a[j]], h[c[j]] = c[j], a[j]
    h = tuple(h)
    aa = mul(h, a)
    assert plane(aa, b) and plane(aa, c)
    assert mul(h, aa) == a
    assert mul(n, f, n) == inv(tuple(i - m for i in b[m:]))
    assert mul(n, d, n) == inv(tuple(i - m for i in a[m:]))
    assert cycle_names(aa)[j] == cycle_names(aa)[j + m]
    # Compare symbolic tree-pinned relators with the signed lifts. Use
    # different indices for each oriented lifted letter, retaining signs.
    y = cycle_names(f)
    x = cycle_names(d)
    yy = lambda i: 0 if y[i] == y[j] else 1 + y[i]
    xx = lambda i: 0 if x[i] == x[n[j]] else 1 + x[i] + m
    xx1 = lambda i: 0 if x[i] == x[n[j]] else 1 + x[i] + 2 * m
    yy1 = lambda i: 1 + y[i] + 3 * m
    A = [yy(i) for i in range(m)] + [-xx1(n[i]) for i in range(m)]
    B = [xx(i) for i in range(m)] + [-yy1(n[i]) for i in range(m)]
    for p, t in [(aa, A), (b, B)]:
        assert all(t[i] == t[p[i]] for i in range(2 * m))
    assert len(set(A)) == count(aa) and len(set(B)) == count(b)
    assert A[j] == B[n[j]] == 0
    for i in range(m):
        lift = (yy(i), xx(i), yy1(n[i]), xx1(n[i]))
        assert lift == (A[i], B[i], -B[c[i]], -A[c[i]])
        opposite = (yy1(i), xx1(i), yy(n[i]), xx(n[i]))
        assert opposite == (-B[c[n[i]]], -A[c[n[i]]], A[n[i]], B[n[i]])


def pairing_family(r):
    # F full. D one big block and r-1 leaves. The matching joins
    # all leaves to the big block and has one internal pair there.
    m = 2 * r
    f = tuple((i + 1) % m for i in range(m))
    d = tuple(r if i == 0 else i if i < r else f[i] for i in range(m))
    n = tuple((i + r) % m for i in range(m))
    z = cycle_names(d)
    assert count(d) == r
    assert z[n[0]] == z[0]
    assert all(z[n[i]] == z[0] and z[i] != z[0] for i in range(1, r))
    return f, d, n


if __name__ == "__main__":
    rng = Random(713)
    for r in range(1, 31):
        f, d, n = pairing_family(r)
        for j in {0, r, 2 * r - 1, rng.randrange(2 * r)}:
            verify(f, d, n, j)
    extra = 0
    for m in (2, 4):
        n = tuple(i ^ 1 for i in range(m))
        for f in permutations(range(m)):
            for d in permutations(range(m)):
                if plane(f, d) and plane(f, mul(n, d, n)):
                    for j in range(m):
                        verify(f, d, n, j)
                    extra += 1
    print("Verified 30 order-two examples and", extra, "small signed pairings.")


def components(*p):
    loc = set(range(len(p[0])))
    while loc:
        todo = [min(loc)]
        seen = set()
        while todo:
            i = todo.pop()
            if i in seen:
                continue
            seen.add(i)
            todo.extend(q[i] for q in p)
        yield seen
        loc -= seen


def signed_words(n):
    rows = []
    for i in range(len(n)):
        if i < n[i]:
            rows.append((i, n[i]))
    return rows


def rank(rows, prime):
    pivots = {}
    for row in rows:
        for i in range(len(row)):
            x = row[i] % prime
            if x == 0:
                continue
            if i not in pivots:
                pivots[i] = [(y * pow(x, -1, prime)) % prime for y in row]
                break
            row = [(u - x * v) % prime for u, v in zip(row, pivots[i])]
    return len(pivots)


def tree_test(v, edges, walks):
    vert = list(range(len(v)))

    def merge(c, a, b):
        x, y = c[a], c[b]
        if x == y:
            return False
        for i, z in enumerate(c):
            if z == y:
                c[i] = x
        return True

    rest = []
    for a, b, w, z in edges:
        if not merge(vert, v[a], v[b]):
            rest.append((walks[w], walks[z]))
    faces = list(range(len(walks)))
    assert all(merge(faces, i, j) for i, j in rest)
    assert len({faces[i] for i in walks}) == len({vert[i] for i in v})


def dual(f, d, n, rng):
    m = len(f)
    g = mul(f, inv(d))
    nn = mul(d, n, inv(d))
    k = mul(n, g, nn)
    assert mul(k, d) == mul(n, f, n)
    assert count(g) == count(k)
    e = count(g) - m // 2 - 1
    orbits = list(components(g, n, nn))
    o = len(orbits)
    assert o >= e + 1
    # Matrices in the original, t-only and a-only coordinates.
    x = cycle_names(d)
    y = cycle_names(f)
    v = cycle_names(k)
    w = cycle_names(g)
    M = []
    A = []
    for i, j in signed_words(n):
        row = [0] * (2 * m)
        for t in (i, j):
            row[x[t]] += 1
            row[m + y[t]] += 1
        M.append(row)
        row = [0] * m
        for t in (i, d[j]):
            row[v[t]] += 1
        for t in (j, d[i]):
            row[v[t]] -= 1
        A.append(row)
    T = [[0] * m for _ in range(m)]
    for i in range(m):
        for t, b in [(i, -1), (inv(d)[i], 1)]:
            T[w[i]][min(t, n[t])] += b if t < n[t] else -b
    for p in (2, 3, 101):
        assert count(f) + count(d) - 1 - rank(M, p) == m // 2 - rank(T, p)
        assert rank(T, p) <= count(g) - o
        if o == e + 1:
            assert rank(T, p) == rank(A, p)
    tree_test(y, [(i, g[i], i, m + i) for i in range(m)], w + tuple(m + j for j in x))
    if o != e + 1:
        return False
    tree_test(v, [(i, j, i, j) for perm in (n, nn) for i, j in signed_words(perm)], w)
    # Independently colour along all three rotations, including small components.
    col = {}
    for block in orbits:
        todo = [(min(block), 0)]
        while todo:
            i, z = todo.pop()
            if i in col:
                assert col[i] == z
                continue
            col[i] = z
            todo.extend(((g[i], z), (n[i], 1 - z), (nn[i], 1 - z)))
    assert all(col[k[i]] == col[i] for i in range(m))
    # Noncommuting potentials on K cycles always give closed G walks.
    choices = list(permutations(range(4)))
    vals = [rng.choice(choices) for i in range(m)]
    a = [vals[i] for i in v]
    t = [mul(a[n[i]], inv(a[i])) for i in range(m)]
    q = [mul(a[nn[i]], inv(a[i])) for i in range(m)]
    for i in range(m):
        assert (q[d[i]] == t[i]) == (
            mul(inv(a[i]), a[d[i]]) == mul(inv(a[n[i]]), a[d[n[i]]])
        )
        assert mul(q[i], inv(t[i])) == mul(a[n[g[i]]], inv(a[n[i]]))
    return True


if __name__ == "__main__":
    rng = Random(123)
    totals = [0, 0]
    for m in (2, 4):
        n = tuple(i ^ 1 for i in range(m))
        for f in permutations(range(m)):
            for d in permutations(range(m)):
                if plane(f, d) and plane(f, mul(n, d, n)):
                    totals[dual(f, d, n, rng)] += 1
    for r in range(1, 21):
        assert dual(*pairing_family(r), rng)
    for m in range(6, 24, 2):
        # Cyclic examples with many joint orbits and arbitrary genus defect.
        f = tuple((i + 1) % m for i in range(m))
        d = tuple(range(m))
        n = tuple(i ^ 1 for i in range(m))
        totals[dual(f, d, n, rng)] += 1
        d = tuple((i + 1) % m for i in range(m))
        n = tuple((i + m // 2) % m for i in range(m))
        totals[dual(f, d, n, rng)] += 1
    print("Dual checks: strict inequality and equality", totals)
