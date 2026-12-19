"""Base two return words, recover their orbits and fold the common registration graph."""

from itertools import permutations, product

from verify_four_cycle_registration_words import (
    check_words,
    labels,
    length,
    product_of,
    sheet_perm,
)
from verify_four_cycle_rotations import (
    inverse,
    mul,
    orbit_labels,
    permutation,
    product_plane,
)
from verify_mixed_four_cycle_action import charts, native


def testfold(tau, X, j, extra=False):
    n = len(tau)
    U, _, _ = charts(tau)
    V = mul(X, inverse(U))
    I = mul(U, U)

    x = orbit_labels(X, I)[0]
    a = orbit_labels(V, permutation(4 * n, [(i, 2 * n + i) for i in range(n)]))[0]
    z = list(range(max(x) + 1 + max(a) + 1))

    def h(v):
        return max(x) + 1 + a[v]

    links = [
        [(x[i], x[n + t]), (h(i), h(3 * n + t)), (h(n + i), h(t))]
        for i, t in enumerate(tau)
    ]

    def join(a, b):
        u, v = z[a], z[b]
        if u == v:
            return 0
        for i in range(len(z)):
            if z[i] == v:
                z[i] = u
        return 1

    join(x[j], h(U[j]))
    done = False
    while not done:
        done = True
        for slot in links:
            for (a1, b1), (a2, b2) in product(slot, repeat=2):
                if z[a1] == z[a2] and join(b1, b2):
                    done = False
                if z[b1] == z[b2] and join(a1, a2):
                    done = False
    if extra:
        return [{(z[i], z[j]) for i, j in group} for group in links]
    return len(set(z))


def rooted_return(p, root):
    out = [root]
    while p[out[-1]] != root:
        out.append(p[out[-1]])
    return out


def check(tau, X, j, sig):
    k = len(sig[0])
    unit = tuple(range(k))
    H = permutation(k, [unit])
    tt = sheet_perm(tau, sig)
    x0 = sheet_perm(X, [unit] * len(X))
    xt = sheet_perm(X, [H if i == j else unit for i in range(len(X))])
    U, K, J = charts(tt)
    V = mul(xt, inverse(U))
    assert product_plane(xt, K) and product_plane(V, mul(U, J))
    check_words(tt, xt, True)
    assert not native(tau, mul(X, inverse(charts(tau)[0]))).countGenerators()
    root = X[j]
    _, bk, bj = charts(tau)
    e = []
    for base, rot, word in zip([bj, bk], [J, K], labels(tau), strict=True):
        turns = rooted_return(mul(X, base), root)
        perm = product_of([word[i] for i in reversed(turns)], sig)
        e.append(perm)
        for y, expected in [(x0, perm), (xt, mul(H, perm))]:
            ret = mul(y, rot)
            for s in range(k):
                d = root * k + s
                for i in turns:
                    assert d // k == i
                    d = ret[d]
                assert d == root * k + expected[s]
        assert length(perm) + length(mul(H, perm)) == k - 1
    assert orbit_labels(*sig) == orbit_labels(*e)
    return e


def main():
    x = (10, 9, 11, 7, 4, 8, 2, 3, 5, 1, 0, 6)
    tau = (1, 2, 0)
    check(tau, x, 4, ((0, 2, 1), (1, 0, 2), (1, 0, 2)))
    assert testfold(tau, x, 4) == 1
    assert testfold(tau, x, 7) == 3
    assert testfold(tau, x, 7, True) == [
        {(0, 0), (4, 1), (1, 4)},
        {(1, 0), (4, 4)},
        {(0, 1), (4, 4)},
    ]
    for k in [2, 3]:
        unit = tuple(range(k))
        H = permutation(k, [unit])
        xt = sheet_perm(x, [H if i == 7 else unit for i in range(len(x))])
        for sig in product(permutations(unit), repeat=3):
            a, b, c = sig
            u, kk, j = charts(sheet_perm(tau, sig))
            v = mul(xt, inverse(u))
            aa = mul(a, a)
            assert length(mul(xt, j)) - (len(xt) - k * 6) == length(
                mul(H, aa)
            ) + length(aa) + 2 * length(mul(b, c)) + 2 * length(c)
            if product_plane(v, mul(u, j)) and product_plane(xt, kk):
                assert all(s == unit for s in sig)
    check((1, 0), (0, 1, 7, 5, 4, 6, 2, 3), 2, ((1, 2, 0), (0, 2, 1)))
    print("Checked noncommuting registrations, named orbits and the three-vertex fold.")


if __name__ == "__main__":
    main()
