"""Check the local words and the dual presentation of four-cycle tables."""

from itertools import permutations
from random import Random

from verify_four_cycle_rotations import (
    count,
    cycles,
    cyclic,
    expand,
    inverse,
    mul,
    orbit_labels,
    permutation,
    product_plane,
    regina_group,
    table,
)


def group(n, rows):
    return regina_group(n, [[i for i in row if i] for row in rows])


def compare(tau, v, expect=False):
    n = len(tau)
    back = inverse(tau)
    U = permutation(
        4 * n, [(i, n + i, 2 * n + j, 3 * n + j) for i, j in enumerate(back)]
    )
    W = permutation(
        4 * n, [(i, 3 * n + i, 2 * n + j, n + j) for i, j in enumerate(back)]
    )
    X = mul(v, U)
    K = permutation(
        4 * n, [(i, 3 * n + i, 2 * n + j, n + tau[i]) for i, j in enumerate(back)]
    )
    J = tuple((i + 2 * n) % (4 * n) for i in range(4 * n))
    assert mul(X, J) == mul(v, W)
    nu = tuple(h * n + i for h in range(4) for i in (tau if h % 2 == 0 else back))
    assert mul(U, K) == nu
    xk = mul(X, K)
    u = orbit_labels(xk)[0]
    s = orbit_labels(X)[0]
    A, B, a, b = [s[k * n : (k + 1) * n] for k in range(4)]
    factors = [[A[i], -a[back[i]], b[i], -a[i]] for i in range(n)]
    factors += [[B[i], -A[i]] for i in range(n)]
    factors += [[a[i], -B[tau[i]]] for i in range(n)]
    factors += [[a[back[i]], -b[back[i]]] for i in range(n)]
    c, d, z = expand(tau, v)
    extended_s = orbit_labels(mul(z, c))[0]
    dual = []
    for orb in cycles(mul(z, d)):
        native = [e for i in orb for e in (extended_s[i], -extended_s[c[i]]) if e]
        small = [e for i in orb if i < 4 * n for e in factors[i] if e]
        assert cyclic(native) == cyclic(small)
        dual.append(small)
    if not (product_plane(v, U) and product_plane(v, W)):
        return
    ns, nu = count(X) - 1, count(xk) - 1

    def shift(i):
        return ns + i if i else 0

    common = []
    for i, j in enumerate(back):
        for v1, v2, t1, t2 in [
            (i, n + i, i, n + i),
            (n + i, 2 * n + j, n + i, 2 * n + j),
            (3 * n + i, 2 * n + back[j], 2 * n + j, 3 * n + j),
        ]:
            common.append([shift(u[v1]), s[t1], -s[t2], -shift(u[v2])])
    both = group(ns + nu, common)
    if expect:
        assert not both.countGenerators()
    if count(xk) != count(v):
        return
    actual = str(both.abelianisation())
    if orbit_labels(mul(z, mul(d, c)), c)[1] == 1:
        assert len(dual) == ns + 1
        assert actual == str(group(ns, dual[1:]).abelianisation())
    if product_plane(X, K):
        t = list(range(n))
        y = list(range(n, 2 * n))
        h = t + t + [t[tau[i]] for i in range(n)] + y
        H = [h[X[2 * n + back[i]]] for i in range(n)]
        eq = [[y[i], -H[tau[i]], t[i], -H[i]] for i in range(n)]
        for i in range(1, n):
            eq.append(
                [
                    -t[i],
                    h[X[3 * n + i]],
                    -H[tau[i]],
                    h[X[n + tau[i]]],
                    -t[tau[i]],
                    h[X[i]],
                ]
            )
        assert actual == str(group(2 * n - 1, eq).abelianisation())


def main():
    rng = Random(25)
    for n in range(1, 8):
        for _ in range(20):
            compare(
                tuple(rng.sample(range(n), n)), tuple(rng.sample(range(4 * n), 4 * n))
            )
    for v in permutations(range(4)):
        compare((0,), v)
    for pi in [
        (0, 2, 1),
        (0, 3, 5, 1, 6, 2, 4),
        (0, 6, 5, 4, 3, 2, 1),
        (0, 2, 1, 4, 3, 6, 5, 8, 7),
    ]:
        n = len(pi)
        unit = tuple(range(n))
        data = table(pi, [[unit], [unit]])
        compare(tuple((i + 1) % n for i in range(n)), mul(data.s, data.r), True)
    print(
        "Checked the fixed involution, dual free words, normalized groups and local equations."
    )


if __name__ == "__main__":
    main()
