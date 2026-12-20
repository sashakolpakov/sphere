"""The prescribed epimorphism and the twisted square on one Klein block."""

from random import Random

from verify_five_directed_returns import parts
from verify_imprimitive_klein_registrations import lift
from verify_three_coefficients_free_mother import power
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def overlap(i, j):
    t = 1 if i == 0 else 2 if i == 1 else 3
    n = 14 - t
    x = perm(n, list(range(7)))
    fix = {0: 0}
    if t >= 2:
        fix[1] = 1
    if t >= 3:
        fix[j] = i
    extra = iter(range(7, n))
    y = perm(n, [fix[u] if u in fix else next(extra) for u in range(7)])
    if t == 2:
        z = mul(x, y, x, y, y)
    else:
        if (i in (2, 5) and j in (3, 6)) or (j in (2, 5) and i in (3, 6)):
            r, s = 2, 3
        elif (i, j) == (4, 4) or t == 1:
            r, s = 1, 1
        else:
            r, s = 2, 2
        a, b = power(x, r), power(y, s)
        z = mul(a, b, inv(a), inv(b))
    assert [len(o) for o in parts(z) if len(o) % 3 == 0] == [3]


def prefix(x, s):
    return cycles(x) + cycles(mul(inv(x), s)) == len(s) + 1


def verify(s, e, d, x):
    m = len(s)
    one = perm(m)
    h = lift((0, 2, 3, 1), [s, one, one, one])
    a = lift((1, 0, 3, 2), [one, one, e, inv(e)])
    q = mul(inv(x), d, x)
    z = lift((2, 3, 0, 1), [inv(x), q, x, inv(q)])
    assert cycles(h) == m + 1
    assert (cycles(mul(h, a)) == m + 1) == prefix(inv(e), s)
    assert (cycles(mul(h, z)) == m + 1) == prefix(d, s)
    assert (mul(a, z) == mul(z, a)) == (mul(x, x) == mul(inv(d), x, e))
    assert mul(a, h, a, h, a)[:m] == e
    assert mul(h, h, h) == lift(perm(4), [power(s, 3), one, one, one])
    g = lift(perm(4), [one, x, x, x])
    assert mul(g, z, inv(g)) == lift((2, 3, 0, 1), [one, d, one, inv(d)])
    if mul(a, z) != mul(z, a):
        return
    for i in range(m):
        assert z[i] % m == inv(x)[i]
        assert z[a[i]] % m == e[inv(x)[i]]
        t = inv(x)[i]
        # After erasing the root the square reads -x(t), x(E t), -x(X t).
        assert (t, z[a[i]] % m, i) == (t, e[t], x[t])


def main():
    overlap(0, 0)
    overlap(1, 1)
    for i in range(2, 7):
        for j in range(2, 7):
            overlap(i, j)
    rng = Random(991)
    for m in [3, 4, 5, 32, 50, 90]:
        s = perm(m, list(range(m)))
        for _ in range(70):
            e, d, x = (tuple(rng.sample(range(m), m)) for _ in range(3))
            verify(s, e, d, x)
            verify(s, e, mul(x, e, inv(x), inv(x)), x)
        if m >= 32:
            for i, j in [(7, 8), (m - 4, m - 1), (m // 2, m // 2 + 1)]:
                v = sorted({0, 1, 2, 3, 4, i, j})
                e = perm(m, v)
                assert prefix(inv(e), inv(s))
                assert power(e, 36) == e
                assert 1 <= len(set(v) & {(t + 4) % m for t in v}) <= 3
    print(
        "Overlap table, stabilizer words, permutations and both lifted pairs checked."
    )


if __name__ == "__main__":
    main()
