"""Replay the registration relators and commuting sheet recovery in U coordinates."""

from itertools import product
from math import lcm

from verify_four_cycle_rotations import (
    count,
    cycles,
    inverse,
    mul,
    orbit_labels,
    permutation,
    product_plane,
    regina_group,
    table,
)
from verify_mixed_four_cycle_action import charts, native, original
from verify_repeated_four_cycle_blocks import length, power


def reduce_word(row):
    out = []
    for i in row:
        if out and out[-1] == -i:
            out.pop()
        else:
            out.append(i)
    return out


def labels(tau):
    m = len(tau)
    w = list(range(1, m + 1))
    a = [-w[i] for i in inverse(tau)]
    return w + w + a + a, w + a + w + a


def local(tau):
    m = len(tau)
    _, K, J = charts(tau)
    f, e = labels(tau)
    t = [[1 + m + i] for i in range(m)]
    q = [t[i] + [i + 1] for i in inverse(tau)]
    p = t + q + t + q

    def inv(x):
        return [-a for a in reversed(x)]

    # Literal dual words, converted from the original a,b coordinates.
    dual = [t[i] + inv(t[i]) + q[j] + inv(t[j]) for i, j in enumerate(tau)]
    dual.extend(q[i] + inv(t[i]) for i in range(m))
    dual.extend(t[i] + inv(q[i]) for i in range(m))
    dual.extend(t[j] + inv(q[j]) for j in inverse(tau))
    for j in range(4 * m):
        assert reduce_word(inv(p[j]) + p[K[j]]) == [e[j]]
        assert reduce_word(p[j] + [f[j]] + inv(p[J[j]])) == reduce_word(dual[j])


def sheet_perm(p, shifts):
    return tuple(p[i] * len(s) + j for i, s in enumerate(shifts) for j in s)


def product_of(row, perms):
    p = tuple(range(len(perms[0])))
    for i in row:
        p = mul(p, perms[i - 1] if i > 0 else inverse(perms[-i - 1]))
    return p


def combine(p, q):
    return mul(p, q) == mul(q, p)


def registration(tau, X, join, sig):
    k = len(sig[0])
    m = len(tau)
    U, K, J = charts(tau)
    unit = tuple(range(k))
    H = permutation(k, [unit])
    V = mul(X, inverse(U))
    Y, Z = mul(X, J), mul(X, K)
    xs = [unit] * (4 * m)
    xs[join] = H
    Xt = sheet_perm(X, xs)
    tt = sheet_perm(tau, sig)
    Ut, Kt, Jt = charts(tt)
    Vt = mul(Xt, inverse(Ut))
    assert product_plane(Xt, inverse(Ut))
    assert count(Xt) == k * count(X) - k + 1 and count(Vt) == k * count(V) - k + 1
    assert all(combine(s, t) for s in sig for t in sig)
    roots = []
    data = []
    for base, factor, target, lift, ws in [
        (Y, J, count(Xt), Jt, labels(tau)[0]),
        (Z, K, count(Vt), Kt, labels(tau)[1]),
    ]:
        others = []
        distinguished = None
        for cyc in cycles(base):
            p = product_of([ws[i] for i in cyc], sig)
            if join in (factor[i] for i in cyc):
                distinguished = p
            else:
                others.append(p)
        a = length(mul(H, distinguished)) + sum(map(length, others))
        assert count(mul(Xt, lift)) == k * count(base) - a
        if count(mul(Xt, lift)) != target:
            return False
        assert a == k - 1
        assert length(distinguished) == sum(map(length, others))
        roots.append(distinguished)
        data.append(others)
    # For a passing base, products at the two distinguished cycles suffice
    # to find all the orbits even if the lift fails the group test.
    orb, _ = orbit_labels(*roots)
    assert orb == orbit_labels(*sig)[0]
    for root, others in zip(roots, data, strict=True):
        for part in set(orb):
            sites = [i for i in range(k) if orb[i] == part]
            active = [p for p in others if any(p[i] != i for i in sites)]
            assert len(active) <= 1
            if active:
                assert all(root[active[0][i]] == i for i in sites)
    if len(set(sig)) == 1:

        def order(g):
            return lcm(*(len(o) for o in cycles(g)))

        assert order(sig[0]) == lcm(*map(order, roots))
    if product_plane(Vt, mul(Ut, Jt)) and product_plane(Xt, Kt):
        check_words(tt, Xt)
    return True


def check_words(tau, X, require=False):
    m = len(tau)
    U, K, J = charts(tau)
    V = mul(X, inverse(U))
    assert product_plane(V, U) and product_plane(V, mul(U, J)) and product_plane(X, K)
    rows = []
    for c, w in zip((J, K), labels(tau), strict=True):
        rows.extend([[w[j] for j in o] for o in cycles(mul(X, c))])
    assert len(rows) == 3 * m + 2
    full = native(tau, V)
    if require:
        assert not full.countGenerators()
    if not full.countGenerators():
        assert not regina_group(m, rows).countGenerators()


def main():
    cases = []
    for pi in [(0,), (0, 2, 1), (0, 6, 5, 4, 3, 2, 1)]:
        m = len(pi)
        nums = tuple(range(m))
        tau = permutation(m, [nums])
        data = table(pi, [[nums], [nums]])
        v = original(inverse(tau), mul(data.s, data.r))
        cases.append((tau, mul(v, charts(tau)[0])))
    tau = (1, 0)
    v = original(tau, (2, 3, 0, 1, 4, 6, 7, 5))
    cases.append((tau, mul(v, charts(tau)[0])))
    count_active = 0
    for tau, X in cases:
        local(tau)
        check_words(tau, X, True)
        m = len(tau)
        for join in (0, 2 * m + 1, 4 * m - 1):
            for k in [2, 3, 4]:
                H = permutation(k, [tuple(range(k))])
                abelian = [power(H, i) for i in range(k)]
                if k == 4:
                    a, b = (1, 0, 3, 2), (2, 3, 0, 1)
                    abelian = [tuple(range(4)), a, b, mul(a, b)]
                samples = (
                    product(abelian, repeat=m)
                    if m <= 2
                    else [(x,) * m for x in abelian]
                )
                for sig in samples:
                    if registration(tau, X, join, sig) and any(length(x) for x in sig):
                        count_active += 1
    assert count_active
    print(
        "Checked free word identities, presentation tests and commuting lift recovery."
    )


if __name__ == "__main__":
    main()
