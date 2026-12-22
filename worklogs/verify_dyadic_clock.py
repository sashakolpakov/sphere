"""Run PYTHONPATH=worklogs uv run --offline --no-project --with regina python3 -B worklogs/verify_dyadic_clock.py."""

from random import Random

from verify_involution_square_trees import construct, flag_matchings, regina
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs
from verify_universal_six_pair_line import inverse_word, reduce_word


def word(X, Q, i, a):
    return reduce_word(a[Q[i]] + a[i] + inverse_word(a[Q[X[i]]]))


def symbols(X):
    return [() if i == j else (i + 1,) if i < j else (-j - 1,) for i, j in enumerate(X)]


def back(X, n):
    return cyc(n, *(tuple(i for i in part if i < n) for part in orbs(X)))


def check(X, Y, Z, x, y, z, a):
    n = len(X)
    q = mul(x, z)
    Q = mul(X, Z)
    assert mul(x, x) == tuple(range(len(x)))
    assert mul(q, x) == mul(y, q)
    assert all(a[i] == inverse_word(a[j]) for i, j in enumerate(x))
    assert o(y, z) == o(Y, Z)
    assert (
        c(y) + c(z) + c(mul(y, inv(z))) - len(y) == c(Y) + c(Z) + c(mul(Y, inv(Z))) - n
    )
    assert back(x, n) == X
    return Q, q


def join(X, Y, Z, tree):
    n = len(X)
    Q = mul(X, Z)
    x, y, z, F = (list(p) for p in (X, Y, Z, mul(Y, inv(Z))))
    a = symbols(X)
    images = {}
    for i, j in tree:
        r, v, h = range(len(x), len(x) + 3)
        assert X[i] == j and i != j and i not in images and j not in images
        x.extend((v, r, h))
        y.extend((r, h, v))
        z.extend((Z[i], Z[j], v))
        z[i], z[j] = r, h
        F.extend((Y[i], v, Y[j]))
        F[Z[i]], F[Z[j]] = r, h
        a.extend((a[i], a[j], ()))
        images[i], images[j] = r, v
    x, y, z = tuple(x), tuple(y), tuple(z)
    _, q = check(X, Y, Z, x, y, z, a)
    assert tuple(F) == mul(y, inv(z))
    assert back(q, n) == mul(Q, cyc(n, *tree))
    assert back(z, n) == Z
    for i in range(n):
        z0 = reduce_word(a[i] + a[Z[X[i]]] + inverse_word(a[Z[i]]))
        r = images.get(i, i)
        assert reduce_word(a[r] + a[z[x[r]]] + inverse_word(a[z[r]])) == z0
        if r != i:
            assert not word(x, q, i, a)
    return x, y, z


def pad(X, Y, Z, indices):
    n = len(X)
    x, y, q, z, F = (list(p) for p in (X, Y, mul(X, Z), Z, mul(Y, inv(Z))))
    a = symbols(X)
    for l in indices:
        r, s, t = range(len(x), len(x) + 3)
        A = q[l]
        x.extend((t, s, r))
        q.extend((s, t, A))
        q[l] = r
        y.extend((r, s, t))
        if y[A] != A:
            v = y[A]
            y[v], y[r] = r, v
        y[A], y[s] = s, A
        F.extend((None, None, None))
        F[z[A]], F[s] = s, F[z[A]]
        src = F.index(A)
        F[src], F[r] = r, A
        F[z[l]], F[t] = t, F[z[l]]
        z.extend((s, r, z[l]))
        z[l] = t
        a.extend((a[A], (), inverse_word(a[A])))
    x, y, z = tuple(x), tuple(y), tuple(z)
    Q, qq = check(X, Y, Z, x, y, z, a)
    assert qq == tuple(q)
    assert back(qq, n) == Q
    assert tuple(F) == mul(y, inv(z))
    assert c(qq) == c(Q) and c(z) == c(Z) + len(indices)
    for i in range(len(x)):
        assert word(x, qq, i, a) == (word(X, Q, i, a) if i < n else ())
    return x, y, z


def perfect(X, Y, Z):
    n = len(X)
    x, y, q = (list(p) for p in (X, Y, mul(X, Z)))
    a = symbols(X)
    for h, j in enumerate(X):
        if j != h:
            continue
        u, v, w = range(len(x), len(x) + 3)
        A = q[h]
        x.extend((v, u, h))
        x[h] = w
        y.extend((A, w, v))
        y[A] = u
        q.extend((v, w, A))
        q[h] = u
        a.extend((a[A], inverse_word(a[A]), ()))
    x, y, q = tuple(x), tuple(y), tuple(q)
    z = mul(x, q)
    Q, qq = check(X, Y, Z, x, y, z, a)
    assert qq == q and back(q, n) == Q and c(qq) == c(Q)
    assert all(i != a0 for i, a0 in enumerate(x))
    assert sorted(map(len, orbs(z))) == sorted(
        [len(part) for part in orbs(Z)] + [1, 2] * ((len(x) - len(X)) // 3)
    )
    for i in range(len(x)):
        assert word(x, q, i, a) == (word(X, Q, i, a) if i < n else ())
    return x, y, z


def middle(X, Y, Z, m):
    n = len(X)
    Q = mul(X, Z)
    assert c(Q) == 22 * m // 12
    assert o(Y, Z) == 1 and c(Y) + c(Z) + c(mul(Y, inv(Z))) == n + 2
    assert c(X) == n - 15 * m
    assert n - 30 * m <= 25 * m // 12 - 1
    assert sum(len(t) == 3 for t in orbs(Z)) == 4 * m + n - 30 * m
    size = {i: len(t) for t in orbs(Z) for i in t}
    candidates = [(6 * r + 2, 6 * r + 3) for r in range(4 * m)]
    positions = {i for e in candidates for i in e}
    assert all(len(positions.intersection(t)) <= 1 for t in orbs(Z))
    assert all(X[i] == j and size[i] in (2, 3) and size[j] == 2 for i, j in candidates)
    parent = list(range(n))

    def root(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, j in enumerate(Q):
        parent[root(i)] = root(j)
    tree = []
    for i, j in candidates:
        if root(i) != root(j):
            parent[root(i)] = root(j)
            tree.append((i, j))
    assert len(tree) == c(Q) - 1
    return tree


def main():
    rng = Random(84257)
    for n in range(1, 45):
        for _ in range(7):
            sites = rng.sample(range(n), 2 * rng.randint(0, n // 2))
            pairs = list(zip(sites[::2], sites[1::2]))
            X = cyc(n, *pairs)
            Q = tuple(rng.sample(range(n), n))
            Y = mul(Q, X, inv(Q))
            Z = mul(X, Q)
            a, b, d = join(X, Y, Z, pairs)
            perfect(*pad(a, b, d, rng.sample(range(len(a)), len(a))))
    print("308 generic checks including padding at all sites and the signed free words")
    for example in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        N = example.size()
        r = flag_matchings(example)
        rows = (r[2], tuple(range(len(r[0]))), r[1], r[0])
        X, Y, Z, _, _ = construct(rows)
        tree = middle(X, Y, Z, 12 * N)
        V = example.countVertices()
        assert len(X) == 375 * N + 2 * V - 1
        x, y, z = join(X, Y, Z, tree)
        a, _b, d = perfect(x, y, z)
        assert (
            c(mul(a, d)) == 1
            and len(a) == 552 * N + 8 * V - 10 <= 560 * N + 14
            and max(map(len, orbs(d))) <= 4
        )
        L = [t[0] for t in orbs(z) if len(t) == 3]
        e, _f, g = perfect(*pad(x, y, z, L))
        assert (
            c(mul(e, g)) == 1
            and len(e) <= 1062 * N + 20 * V - 22 <= 1082 * N + 38
            and mul(g, g, g, g) == tuple(range(len(g)))
        )
        print(
            "N, input, joins, max-four size, paddings, dyadic size",
            N,
            len(X),
            len(tree),
            len(a),
            len(L),
            len(e),
        )


if __name__ == "__main__":
    main()
