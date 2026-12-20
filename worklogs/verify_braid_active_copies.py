"""Independent checks of the braid reduction, character space and finite quotient."""

from math import gcd
from random import Random

from verify_five_directed_returns import parts
from verify_three_layer_character_defects import rank
from verify_two_active_copies import sums, test
from verify_uniform_eight_cycle import cycles, inv, mul, perm


def signed_path(r, rng):
    """Insert pairs of edges of an even path and recover two rotations."""
    assert r >= 3 and r % 2
    num = 2 * r
    star = [[] for _ in range(num + 4)]
    edges = []

    def append(u, v):
        assert (u + v) % 2
        star[u].append(len(edges))
        star[v].append(len(edges))
        edges.append((u, v))

    def rotation(k):
        return perm(len(edges), *(row for row in star[k::2] if row))

    def circuits():
        return cycles(mul(rotation(0), rotation(1)))

    append(0, num + 1)
    append(num + 1, num)
    append(num, 1)
    append(num + 1, num + 2)
    append(num, num + 3)
    zero = len(edges) - 1
    for i in range(1, r - 1):
        append(i, i + 1)
    for j in [0, 1]:
        targets = list(range(r + j, num, 2))
        rng.shuffle(targets)
        for i, t in zip(range(j, r, 2), targets, strict=True):
            append(i, t)
    assert circuits() == 1
    for i in range(r - 1, num - 1, 2):
        append(i, i + 1)
        assert circuits() == 2
        append(i + 1, (i + 2) % num)
        row = star[i + 1]
        assert len(row) == 3
        if circuits() != 1:
            row.reverse()
        assert circuits() == 1

    assert len(edges) == 3 * r + 4
    n = len(edges) - 1
    new = perm(n + 1, (0, zero))
    p = mul(new, inv(rotation(0)), new)
    q = mul(new, rotation(1), new)
    assert q[0] == 0 and cycles(mul(inv(p), q)) == 1
    return (
        perm(2 * n + 1, *((i, i + n) for i in range(1, n + 1))),
        p + tuple(n + j for j in q[1:]),
    )


def layers(n, *blocks):
    return tuple(n * j + i for j, p in blocks for i in p)


def check_windows(d, l, tau, u, f, g, rng):
    """Check additive windows on the original four copies modulo d."""
    n = len(l)
    one = perm(n)
    a = layers(n, (0, f), (2, one), (1, one), (3, one))
    beta = layers(n, (3, one), (1, g), (2, one), (0, one))
    b = layers(n, (2, u), (0, l), (3, one), (1, mul(inv(g), inv(l))))
    k = layers(n, (1, tau), (0, inv(tau)), (2, one), (3, one))
    alpha = mul(inv(b), k, beta)
    step = mul(inv(a), k, alpha)
    assert alpha == mul(k, a, step)
    p = [-2] * (n // 3) + [1] * (2 * n // 3)
    y = [p[i] for i in tau] + [-i for i in p] + [0] * (2 * n)
    w = [y[beta[i]] - y[a[step[i]]] for i in range(4 * n)]
    assert gcd(*w, d) == 1
    for row in parts(step):
        period = len(row)
        assert sum(w[i] for i in row) % d == 0
        for sign in [1, -1]:
            length = row.index(k[row[0]]) + period * (2 + rng.randrange(2))
            x = {i: w[i] for i in row} if sign == 1 else {step[i]: -w[i] for i in row}
            for j, i in enumerate(row):

                def walk(h, x=x, row=row, j=j, sign=sign, period=period):
                    return sum(x[row[(j + sign * t) % period]] for t in range(h))

                assert (walk(length) - y[i]) % d == 0
                assert (walk(2 * length + sign) - y[beta[i]] - y[alpha[i]]) % d == 0


def check(r, s, rng):
    m = len(r)
    one = perm(m)
    assert mul(r, r) == mul(s, s, s) == one
    pi, y = mul(inv(s), r), mul(r, inv(s))
    sig = mul(y, inv(pi))
    assert cycles(sig) == 1
    assert sig == mul(r, inv(s), r, s)
    assert mul(pi, y, pi) == mul(y, pi, y) == r
    assert mul(pi, sig, pi) == mul(sig, pi, pi, sig)
    n = 3 * m
    u = layers(m, (0, one), (2, one), (1, one))
    v = layers(m, (1, one), (0, one), (2, one))
    l = layers(m, (2, inv(sig)), (0, sig), (1, sig))
    t = layers(m, (1, pi), (2, pi), (0, mul(inv(pi), inv(pi))))
    tau = mul(t, inv(l))
    f = mul(l, u)
    g = mul(v, inv(l))
    assert mul(tau, tau, tau) == mul(t, t, t) == perm(n)
    assert u == mul(t, v, inv(t))
    assert inv(l) == mul(tau, f, inv(tau), inv(tau), inv(g), tau)
    assert cycles(l) == 1 and cycles(f) + cycles(g) + cycles(u) + cycles(v) == 2 * n + 2

    # Eliminate u and T rows, then compare the substitutions with (1).
    rows = sums(tau, mul(u, tau))
    expr = [[-i - 1, -pi[i] - 1] for i in one] + [[i + 1] for i in inv(pi)] * 2
    converted = [[j for i in w for j in expr[i - 1]] for w in rows]
    simple = sums(y)
    rsr = mul(r, s, r)
    simple += [[y[i] + 1, s[i] + 1, -1 - pi[i], -1 - rsr[i]] for i in one]
    sufficient = sums(s, y) + [[i + 1, -1 - r[i]] for i in one]
    assert rank(converted) == rank(simple) == rank(simple + converted)
    assert rank(sufficient) == rank(sufficient + simple)
    defect = m + 2 - cycles(r) - cycles(s) - cycles(y)
    assert m - rank(simple) >= m - rank(sufficient) >= defect >= 0
    if m <= 13:
        assert test(f, g, l, tau, rng, True) == m - rank(simple)
    d = gcd(*(len(row) for row in parts(y)))
    if d > 1:
        check_windows(d, l, tau, u, f, g, rng)
    return defect, d


if __name__ == "__main__":
    rng = Random(9381)
    for pi, sigma in [
        ((0,), (0,)),
        ((3, 0, 4, 2, 1), (3, 2, 0, 4, 1)),
        (
            (3, 12, 6, 8, 2, 10, 5, 1, 11, 7, 9, 4, 0),
            (1, 3, 6, 7, 10, 9, 12, 5, 11, 8, 0, 2, 4),
        ),
    ]:
        s = mul(pi, sigma, pi)
        defect, d = check(mul(s, pi), s, rng)
        assert d == len(pi)
    for r in (3, 5, 7, 9, 11, 13):
        assert check(*signed_path(r, rng), rng)[0] > 0
    print("3 full-cycle checks and 6 signed paths passed.")
