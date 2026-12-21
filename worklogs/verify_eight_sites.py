"""Check the cubic transpose and its exact eight-site lift in the commuting mother."""

from itertools import permutations, product
from random import Random

from verify_higher_roots import inverse, orbits, reduce, size, window
from verify_partial_higher_roots import complete
from verify_ternary_cubic import inv, mul, perm


def coeff(d, z):
    return mul(d, d, inv(z), inv(d))


def slots(d, z):
    n = len(d)
    I = [[6 * i + k for i in range(n)] for k in range(3)]
    O = [[s + 3 for s in row] for row in I]
    T = tuple(i + 3 if i % 6 < 3 else i - 3 for i in range(6 * n))
    R = perm(
        6 * n, *[tuple(row) for bank in (I, O[::-1]) for row in zip(*bank, strict=True)]
    )
    J = perm(
        6 * n,
        *[(O[0][i], I[1][d[i]]) for i in range(n)],
        *[(O[1][d[i]], O[2][z[i]]) for i in range(n)],
        *[(I[2][z[i]], I[0][i]) for i in range(n)],
    )
    y = coeff(d, z)
    F = mul(R, J)
    assert size(F) == size(z) + size(y) + size(mul(inv(z), y))
    assert len(orbits(R, J)) == len(orbits(z, y))
    assert mul(R, T, R) == T
    for i in range(n):
        assert F[I[0][i]] == I[0][z[i]]
        assert F[O[1][i]] == O[1][z[inv(d)[i]]]
        assert mul(F, F, F, F)[I[1][i]] == I[1][inv(z)[y[i]]]
    # Value of an arbitrary variable at each directed occurrence.
    l = [0] * (6 * n)
    for i in range(n):
        for s in (I[0][i], I[1][d[i]], O[2][z[i]]):
            l[s] = i + 1
            l[T[s]] = -i - 1
    for s in range(6 * n):
        assert l[J[s]] == -l[s] == l[T[s]]
    for i in range(n):
        assert [l[r[i]] for r in I] == [i + 1, inv(d)[i] + 1, -inv(z)[i] - 1]
    return R, T, J, l


def action(d, z):
    n = len(d)
    X = perm(8 * n, *(tuple(range(8 * i, 8 * i + 8)) for i in range(n)))
    W = mul(X, X, X, X)
    V = {}
    for i in range(n):
        a, c = 8 * z[i], 8 * i + 1
        b, t = 8 * i + 2, 8 * inv(z)[d[i]] + 5
        V[a], V[c] = c, a
        V[b], V[t] = t, b
        V[8 * i + 3] = 8 * i + 3
    Y = complete(X, W, V)
    assert Y is not None
    return X, Y, V


def recover(X, Y, r):
    # Arbitrary renaming r. Use only unprimed A and the arrows.
    a = sorted(r[8 * i] for i in range(len(X) // 8))
    X = mul(r, X, inv(r))
    Y = mul(r, Y, inv(r))
    Z = tuple(a.index(Y[X[s]]) for s in a)
    D = tuple(Z[a.index(mul(*([X] * 3), Y, X, X)[s])] for s in a)
    change = tuple(a.index(r[8 * i]) for i in range(len(a)))
    return tuple(mul(inv(change), p, change) for p in (D, Z))


def local(x, y, f, t):
    s = inverse(reduce(x, y))
    p = inverse(reduce(f, y, s))
    q = reduce(y, s, inverse(t))
    z = f
    v = (x, s, y, f, p, t, q, z)
    r = tuple(reduce(row) for row in window(v, perm(8, tuple(range(8))), [4] * 8))
    l = reduce(x, f, inverse(x))
    h = reduce(t, inverse(s))
    assert tuple(r) == (l, reduce(s, l, inverse(s), inverse(h)), f, f, (), h, (), ())
    return v, r


def test_free():
    x, y, f, t = ((i,) for i in range(1, 5))
    local(x, y, f, t)
    # Symbols x_i,x_Di,x_k,L_i,L_Zi,L_k for a generic row.
    x, y, k, l, m, p = ((i,) for i in range(1, 7))
    F = reduce(inverse(x), l, x)
    g = reduce(inverse(k), p, k)
    yk = reduce(x, y)
    H = reduce(inverse(yk), g, yk)
    s = inverse(reduce(x, y))
    t = reduce(H, s)
    _, r = local(x, y, F, t)
    assert reduce(yk, t) == g
    assert reduce(inverse(t), H, t) == g
    assert reduce(x, y, s) == ()
    # Transport from A_Zi requires r_Ci=(xy)^-1 L_Zi xy.
    assert reduce(inverse(s), r[1], s) == reduce(l, inverse(g))
    assert reduce(inverse(s), s, m, inverse(s), s) == m


def test_transpose(d, z, R, T, J, L):
    group = tuple(permutations(range(3)))
    one = group[0]
    dual = 0
    classes = orbits(mul(R, T), mul(R, J))
    n = len(d)
    for a in product(group, repeat=n):
        if any(mul(a[i], a[inv(d)[i]]) != a[inv(z)[i]] for i in range(n)):
            continue
        dual += 1
        v = [a[k - 1] if k > 0 else inv(a[-1 - k]) for k in L]
        # Normalize one slot then integrate by propagation.
        q = {0: one}
        queue = [0]
        for i in queue:
            for j, w in ((R[i], mul(q[i], v[i])), (R[J[i]], q[i])):
                if j not in q:
                    q[j] = w
                    queue.append(j)
                assert q[j] == w
        assert len(q) == 6 * n
        u = [mul(q[i], inv(q[R[T[i]]])) for i in range(6 * n)]
        assert all(u[i] == u[R[i]] == inv(u[T[i]]) for i in range(6 * n))
        x = u[::6]
        assert all(mul(x[i], x[d[i]]) == x[z[i]] for i in range(n))
    if dual == 1:
        assert len(classes) == 1
    return dual > 1


def main():
    test_free()
    rng = Random(44126)
    vals = set()
    for n in range(1, 10):
        for _ in range(75):
            d, z = (tuple(rng.sample(range(n), n)) for _ in range(2))
            y = coeff(d, z)
            R, T, J, L = slots(d, z)
            if (
                len(orbits(y, z)) != 1
                or size(y) + size(z) + size(mul(inv(z), y)) != n + 2
            ):
                continue
            X, Y, _ = action(d, z)
            r = tuple(rng.sample(range(8 * n), 8 * n))
            assert recover(X, Y, r) == (d, z)
            if n <= 4:
                vals.add(test_transpose(d, z, R, T, J, L))
    assert vals == {False, True}
    print("The transpose integrations, free words, mixed cycle test and inverse agree.")


if __name__ == "__main__":
    main()
