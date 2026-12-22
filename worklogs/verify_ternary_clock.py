"""Run PYTHONPATH=worklogs uv run --offline --no-project --with regina python3 -B worklogs/verify_ternary_clock.py."""

from random import Random

from verify_involution_square_trees import construct, flag_matchings, regina
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs
from verify_universal_six_pair_line import inverse_word, reduce_word


def back(p, n):
    return cyc(n, *(tuple(i for i in t if i < n) for t in orbs(p)))


def word(X, Q, i, a):
    return reduce_word(a[Q[i]] + a[i] + inverse_word(a[Q[X[i]]]))


def symbols(X):
    return [() if i == j else (i + 1,) if i < j else (-j - 1,) for i, j in enumerate(X)]


def validate(X, Q, x, q, a):
    assert mul(x, x) == tuple(range(len(x)))
    assert all(a[i] == inverse_word(a[j]) for i, j in enumerate(x))
    Y, Z = mul(Q, X, inv(Q)), mul(X, Q)
    y, z = mul(q, x, inv(q)), mul(x, q)
    assert o(Y, Z) == o(y, z)
    assert c(Y) + c(Z) + c(mul(Y, inv(Z))) - len(X) == c(y) + c(z) + c(
        mul(y, inv(z))
    ) - len(x)
    return Y, Z, y, z


def tree(X, Q):
    p = list(range(len(X)))

    def root(i):
        while p[i] != i:
            p[i] = p[p[i]]
            i = p[i]
        return i

    for i, j in enumerate(Q):
        p[root(i)] = root(j)
    out = []
    for i, j in enumerate(X):
        if i < j and root(i) != root(j):
            out.append((i, j))
            p[root(i)] = root(j)
    assert len(out) == c(Q) - o(X, Q)
    return out


def stretch(X, Q, edges):
    n = len(X)
    x, q = list(X), list(Q)
    a = symbols(X)
    newedges = []
    endpoint = {}
    for i, j in edges:
        b, e, f, l, d, r = range(len(x), len(x) + 6)
        x.extend((d, r, j, i, b, e))
        x[i], x[j] = l, f
        q.extend((e, f, Q[i], Q[j], l, d))
        q[i], q[j] = b, r
        u = a[i]
        v = reduce_word(a[Q[j]] + a[j])
        w = inverse_word(reduce_word(v + u))
        a.extend((v, w, u, a[j], inverse_word(v), inverse_word(w)))
        newedges.append((b, d))
        endpoint[i], endpoint[j] = f, l
    x, q = tuple(x), tuple(q)
    Y, Z, y, z = validate(X, Q, x, q, a)
    assert back(q, n) == Q
    assert c(z) == c(Z) + 3 * len(edges)
    assert back(mul(y, inv(z)), n) == mul(Y, inv(Z))
    assert c(mul(y, inv(z))) == c(mul(Y, inv(Z)))
    for i, j in edges:
        assert x[endpoint[i]] == j and x[endpoint[j]] == i
        assert q[q[q[i]]] == endpoint[i] and q[q[q[j]]] == endpoint[j]
    assert sorted(len(t) for t in orbs(z)) == sorted(
        [len(t) for t in orbs(Z)] + [2] * 3 * len(edges)
    )
    for i, j in enumerate(X):
        if i not in endpoint:
            assert word(x, q, i, a) == word(X, Q, i, a)
    for i, j in edges:
        assert (
            not word(x, q, i, a)
            and not word(x, q, q[i], a)
            and not word(x, q, q[q[i]], a)
        )
        r = endpoint[i]
        assert word(x, q, r, a) == word(X, Q, i, a)
    return x, q, newedges


def join(X, Q, edges):
    n = len(X)
    Z = mul(X, Q)
    x, z = list(X), list(Z)
    a = symbols(X)
    ends = {}
    repl = {}
    for i, j in edges:
        x0, y0, u, h, v, k, m, l, r, s, t = range(len(x), len(x) + 11)
        assert X[i] == j
        x.extend((y0, x0, i, h, j, k, l, m, s, r, t))
        x[i], x[j] = u, v
        z.extend((Z[i], Z[j], h, m, k, s, u, t, l, v, r))
        z[i], z[j] = x0, y0
        a.extend((a[i], a[j], a[j], (), a[i], (), a[j], a[i], (), (), ()))
        ends[i], ends[j] = x0, y0
        repl[i], repl[j] = v, u
    x, z = tuple(x), tuple(z)
    q = mul(x, z)
    Y, Z, y, zz = validate(X, Q, x, q, a)
    assert z == zz
    assert back(z, n) == Z
    zz0 = inv(z)
    assert all(zz0[q[i]] == j for i, j in edges)
    assert back(mul(y, inv(z)), n) == mul(Y, inv(Z))
    assert c(mul(y, inv(z))) == c(mul(Y, inv(Z))) + len(edges)
    assert back(q, n) == mul(Q, cyc(n, *edges))
    assert c(q) == o(X, Q)
    for i, j in edges:
        x0 = ends[i]
        _, y0, u, h, v, k, m, l, r, s, t = range(x0, x0 + 11)
        A, B = repl.get(Q[i], Q[i]), repl.get(Q[j], Q[j])
        assert [q[p] for p in (i, y0, j, x0)] == [y0, B, x0, A]
        assert [q[p] for p in (u, h, l, t, s)] == [h, l, t, s, j]
        assert [q[p] for p in (v, k, r, m)] == [k, r, m, i]
    for i, j in enumerate(X):
        assert word(x, q, ends.get(i, i), a) == word(X, Q, i, a)
    for i in set(range(len(x))) - set(ends.values()):
        if i >= n or i in ends:
            assert not word(x, q, i, a)
    return x, q


def pad(X, Q, sites):
    n = len(X)
    Z = mul(X, Q)
    x, q = list(X), list(Q)
    a = symbols(X)
    for i in sites:
        r, s, w, t = range(len(x), len(x) + 4)
        x.extend((t, s, w, r))
        q.extend((s, w, t, Q[i]))
        q[i] = r
        a.extend((a[Q[i]], (), (), inverse_word(a[Q[i]])))
    x, q = tuple(x), tuple(q)
    Y, Z, y, z = validate(X, Q, x, q, a)
    assert c(z) == c(Z) + len(sites)
    assert back(q, n) == Q and back(z, n) == Z
    assert back(mul(y, inv(z)), n) == mul(Y, inv(Z))
    for i in range(len(x)):
        assert word(x, q, i, a) == (word(X, Q, i, a) if i < n else ())
    return x, q


def perfect(X, Q):
    n = len(X)
    x, q = list(X), list(Q)
    a = symbols(X)
    for h, j in enumerate(X):
        if h != j:
            continue
        u = [h] + list(range(len(x), len(x) + 13))
        x.extend([None] * 13)
        q.extend(u[2:] + [Q[h]])
        q[h] = u[1]
        a.extend([a[Q[h]], inverse_word(a[Q[h]])] + [()] * 11)
        for i, j in [(0, 13), (1, 2), (3, 12), (4, 7), (5, 9), (6, 10), (8, 11)]:
            x[u[i]], x[u[j]] = u[j], u[i]
    x, q = tuple(x), tuple(q)
    Y, Z, y, z = validate(X, Q, x, q, a)
    f = (len(x) - n) // 13
    assert all(i != j for i, j in enumerate(x))
    assert back(q, n) == Q and back(x, n) == X
    assert back(mul(y, inv(z)), n) == mul(Y, inv(Z))
    assert sorted(map(len, orbs(z))) == sorted(
        [len(t) for t in orbs(Z)] + [1, 3, 3, 3, 3] * f
    )
    for i in range(len(x)):
        assert word(x, q, i, a) == (word(X, Q, i, a) if i < n else ())
    return x, q


def drop(X, Q):
    n = len(X)
    pairs = []
    used = set()
    for i, j in enumerate(X):
        if i not in used and Q[i] == j:
            pairs.append((i, j))
            used.update([i, j])
    x, q = list(X), list(Q)
    a = symbols(X)
    for i, j in pairs:
        assert i != j and X[j] == i
        u = [i] + list(range(len(x), len(x) + 8)) + [j]
        x.extend([None] * 8)
        q.extend(u[2:])
        q[i] = u[1]
        a.extend((a[j], (), (), a[i], a[j], (), (), a[i]))
        for l, r in [(1, 4), (2, 6), (3, 7), (5, 8)]:
            x[u[l]], x[u[r]] = u[r], u[l]
    x, q = tuple(x), tuple(q)
    Y, Z, y, z = validate(X, Q, x, q, a)
    assert all(i != j for i, j in enumerate(x))
    assert back(q, n) == Q and back(x, n) == X
    assert back(mul(y, inv(z)), n) == mul(Y, inv(Z))
    assert c(mul(y, inv(z))) == c(mul(Y, inv(Z))) + 2 * len(pairs)
    assert c(z) == c(Z) + 2 * len(pairs)
    for i in range(len(x)):
        assert word(x, q, i, a) == (word(X, Q, i, a) if i < n else ())
    return x, q


def test(X, Q):
    x, q, edges = stretch(X, Q, tree(X, Q))
    x, q = join(x, q, edges)
    z = mul(x, q)
    assert max(map(len, orbs(z))) <= max(3, max(map(len, orbs(mul(X, Q)))))
    sites = [r[0] for r in orbs(z) if len(r) == 2]
    x, q = pad(x, q, sites)
    x, q = drop(*perfect(x, q))
    if any(i == j for i, j in enumerate(mul(x, q))):
        x, q = drop(x, q)
    assert all(i != j for i, j in enumerate(mul(x, q)))
    assert c(q) == o(X, Q)
    if max(map(len, orbs(mul(X, Q)))) <= 3:
        z = mul(x, q)
        assert mul(z, z, z) == tuple(range(len(z)))
    return x, q


def main():
    rng = Random(3177)
    for n in range(1, 30):
        for trial in range(8):
            sites = rng.sample(range(n), 2 * rng.randint(0, n // 2))
            X = cyc(n, *zip(sites[::2], sites[1::2]))
            Q = (
                tuple(rng.sample(range(n), n))
                if trial % 3
                else X
                if trial
                else tuple(range(n))
            )
            test(X, Q)
            perfect(*pad(X, Q, list(range(n))))
    print("232 generic tests")
    for example in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        N = example.size()
        r = flag_matchings(example)
        X, _Y, Z, _, _ = construct((r[2], tuple(range(len(r[0]))), r[1], r[0]))
        x, q = test(X, mul(X, Z))
        z = mul(x, q)
        assert c(q) == 1 and mul(z, z, z) == tuple(range(len(z)))
        assert len(x) == 8100 * N - 24 * (len(X) - 360 * N) - 126
        assert len(x) == 7740 * N - 48 * example.countVertices() - 102
        w = mul(q, q, q, z)
        assert c(w) == len(x) // 6 + 2 and len(x) % 12 == 6
        print(N, len(X), len(x))


if __name__ == "__main__":
    main()
