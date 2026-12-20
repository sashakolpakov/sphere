"""Test both presentations on cycles of plane permutation pairs."""

from itertools import permutations, product
from random import Random

from verify_dihedral_hamilton_tables import cycles, rank


def mul(a, b):
    return tuple(a[j] for j in b)


def inv(p):
    r = list(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)


def orbits(P):
    unseen = set(range(len(P[0])))
    while unseen:
        v = unseen.pop()
        found = [v]
        for u in found:
            for p in P:
                if p[u] in unseen:
                    found.append(p[u])
                    unseen.remove(p[u])
        yield found


def cyc(p):
    return list(cycles(dict(enumerate(p))))


def plane(a, b):
    return len(cyc(a)) + len(cyc(b)) + len(cyc(mul(a, inv(b)))) == len(a) + 2 * len(
        list(orbits([a, b]))
    )


one = (0, 1, 2)
S3 = list(permutations(one))


def prod(seq):
    s = one
    for t in seq:
        s = mul(s, t)
    return s


def forward(P, z):
    m = len(z)
    F = [[None] * m for _ in P]
    queue = [(len(P) - 1, 0, one)]
    for i, k, value in queue:
        if F[i][k] is not None:
            continue
        p = P[i]
        q = P[(i + 1) % len(P)]
        f = {k: value}
        todo = [k]
        for x in todo:
            for y in (p[x], q[x]):
                t = mul(f[x], z[x])
                if y not in f:
                    todo.append(y)
                    f[y] = t
                assert f[y] == t
        for x in todo:
            F[i][x] = f[x]
            for j in ((i + 1) % len(P), (i - 1) % len(P)):
                queue.append((j, x, f[x]))
    assert all(None not in row for row in F)
    A = [[mul(F[i - 1][x], inv(f[x])) for x in range(m)] for i, f in enumerate(F)]
    assert all(
        all(a[x] == a[p[x]] for x in range(m)) for a, p in zip(A, P, strict=True)
    )
    assert all(prod(col) == one for col in zip(*A, strict=True))
    return A, F[-1]


def backward(P, A, roots):
    m = len(P[0])
    U = []
    row = [one] * m
    for a in A:
        row = [mul(inv(a[x]), row[x]) for x in range(m)]
        U.append(row)
    assert row == [one] * m
    links = [[] for _ in range(m)]
    for i, p in enumerate(P):
        q = P[(i + 1) % len(P)]
        for x in range(m):
            y, w = p[x], q[x]
            links[y].append((w, mul(inv(U[i][y]), U[i][w])))
    T = dict(roots)
    queue = list(T)
    for y in queue:
        for w, link in links[y]:
            t = mul(inv(link), T[y])
            if w not in T:
                queue.append(w)
                T[w] = t
            assert T[w] == t
    assert len(T) == m
    z = None
    for row, p in zip(U, P, strict=True):
        f = [mul(row[x], T[x]) for x in range(m)]
        arr = tuple(mul(inv(f[x]), f[p[x]]) for x in range(m))
        if z is not None:
            assert arr == z
        z = arr
    return z


def test(P, walks=False):
    m = len(P[0])
    L = len(P)
    D = [mul(P[(i + 1) % L], inv(p)) for i, p in enumerate(P)]
    O = list(orbits(D))
    rows = [t for p in P for t in cyc(p)]
    c = len(rows)
    s = rank([sum(1 << x for x in t) for t in rows])
    r = len(O)
    h = sum(len(list(orbits([P[i - 1], P[i]]))) for i in range(L))
    g = c - m - h + r
    b = c - h + 1 - s
    assert b >= g >= 0
    if g:
        return (1, 0, 0)
    assert m - s == b + r - 1
    if not walks:
        return (1, 1, 0)
    count = 0
    records = set()
    for z in product(S3, repeat=m):
        if any(prod(z[x] for x in t) != one for t in rows):
            continue
        A, F = forward(P, z)
        roots = {min(t): F[min(t)] for t in O}
        assert backward(P, A, roots) == z
        records.add(tuple(map(tuple, A)))
        count += 1
    assert count == len(records) * 6 ** (r - 1)
    return (1, 1, count)


def checks():
    rng = Random(7403)
    for m in (2, 3, 4, 5):
        pool = list(permutations(range(m)))
        choices = {x: [y for y in pool if plane(x, y)] for x in pool}
        for k in range(100):
            P = [rng.choice(pool)]
            for _ in range(2 + k % 5):
                P.append(rng.choice(choices[P[-1]]))
            if P[0] in choices[P[-1]] and len(list(orbits(P))) == 1:
                yield test(P, m < 5)
        T = tuple(range(1, m)) + (0,)
        yield test([T] * 4, True)


if __name__ == "__main__":
    n, g, count = map(sum, zip(*checks(), strict=True))
    print(f"{n} cycles of pairs, {g} Euler equalities, {count} S3 round trips.")
