"""Signed first returns and interleaved lifts of a four-mark base."""

from itertools import permutations, product

from verify_five_directed_returns import parts
from verify_modular_interval_words import test
from verify_two_block_five_returns import nullity, relations
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, perm

# Words here are in traversal order, with letters 1..5 = c,h,D,L,f.
M = (5, 4, -3, 1, -4, -5, 2)
WORDS = [(1,), (2,), (3,), M, (4,), (5,), (2, 1, -5), (*M, 3, -4)]


def full(p):
    assert cycles(p) == 1
    return parts(p)[0]


def verify(c, h, D, L, f):
    d = len(c)
    s = mul(c, h)
    u = mul(L, f)
    m = mul(h, inv(u), c, inv(D), u)
    t = mul(D, m)
    if cycles(s) != 1 or cycles(t) != 1:
        return 0
    data = (c, h, D, L, f)
    rel = relations(data, WORDS)
    pairs = [(c, h), (D, m), (f, mul(inv(f), s)), (L, mul(inv(L), t))]
    total = sum(cycles(a) + cycles(b) for a, b in pairs)
    assert total == len(rel) <= 4 * d + 4
    defect = nullity(data, rel)
    assert defect >= 4 * d + 4 - total
    if total != 4 * d + 4:
        return 1

    def x(i):
        return 2 * i

    def y(i):
        return 2 * h[i] + 1

    def r(i):
        return 2 * d + 2 * i

    def v(i):
        return 2 * d + 2 * inv(f)[s[i]] + 1

    p = perm(4 * d, tuple(a for i in full(s) for a in (x(i), r(i), y(i), v(i))))
    q = perm(
        4 * d,
        tuple(
            a
            for i in full(t)
            for a in (x(i), y(inv(h)[m[i]]), r(inv(u)[t[i]]), v(inv(s)[t[i]]))
        ),
    )

    def z(a):
        return a // 2 if a < 2 * d else f[(a - 2 * d) // 2]

    gamma = mul(inv(p), q)
    assert all(gamma[v(i)] == v(i) for i in range(d))
    rows = []
    for i in range(d):
        j = inv(h)[m[i]]
        k = inv(s)[u[j]]
        tri = (x(i), r(j), y(k))
        assert tuple(gamma[a] for a in tri) == (r(j), y(k), x(i))
        w = [b for a in tri for b in (-z(a) - 1, z(q[a]) + 1)]
        # Compare with the paths M and h u^-1 c D^-1 u in the free groupoid.
        val = [-1 - i, 1 + m[i], -1 - f[j], 1 + u[j], -1 - inv(D)[u[i]], 1 + f[i]]
        assert w == val
        rows.append(w)
    assert nullity((perm(d),), rows + [[1]]) == defect
    count, e, _ = test(p, q)
    assert count == 2 * d and e == defect

    # Reconstruct the five generators without using the transports.
    def cx(i):
        return p[p[p[p[x(i)]]]] // 2

    def hx(i):
        return (p[p[x(i)]] - 1) // 2

    def fx(i):
        return p[2 * d + 2 * i + 1] // 2

    def mx(i):
        return q[x(i)] // 2

    def tx(i):
        return q[q[q[q[x(i)]]]] // 2

    def ux(i):
        return q[q[r(i)]] // 2

    maps = [tuple(g(i) for i in range(d)) for g in (cx, hx, fx, mx, tx, ux)]
    assert maps == [s, h, f, m, t, u]
    if not defect:
        try:
            eliminate(rows + [[1]], d)
        except ValueError:
            return 2
        return 3
    return 2


def main():
    outcomes = set()
    for n in range(1, 4):
        for vals in product(permutations(range(n)), repeat=5):
            outcomes.add(verify(*vals))
    assert outcomes == set(range(4))
    # Every red transport and both blue choices move sheets.
    assert (
        verify((0, 2, 1, 3), (1, 0, 3, 2), (1, 3, 2, 0), (2, 1, 0, 3), (3, 0, 2, 1))
        == 3
    )
    # Distinct solutions over the same two numerical rotations.
    f = (5, 4, 3, 2, 1, 0)
    tau = (1, 3, 2, 4, 0, 5)
    s = perm(6, tuple(range(6)))
    for u in ((0, 2, 3, 5, 1, 4), (2, 4, 1, 3, 5, 0)):
        assert mul(u, u) == mul(tau, u, f)
        assert verify(s, perm(6), perm(6), mul(u, inv(f)), f) == 3
        eliminate([[1 + i, 1 + u[i], -1 - f[i]] for i in range(6)], 6)
    print(
        "Eight returns, signed triangles, rank defect and inverse sheet actions passed."
    )


if __name__ == "__main__":
    main()
