"""Two Klein squares, the powers on their labels and the incidence determinant."""

from random import Random

from verify_commuting_tree_slope import S3
from verify_five_directed_returns import parts
from verify_imprimitive_klein_registrations import lift
from verify_two_cubic_banks import det
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def power(p, exponent):
    if not exponent:
        return perm(len(p))
    return mul(*([p] * exponent))


def prefix(p, cycle):
    return cycles(p) + cycles(mul(cycle, inv(p))) == len(p) + 1


def power_equations(d, p, x):
    return mul(d, x, d) == inv(x) and mul(power(x, 4), p) == mul(d, p, d, power(x, 3))


def equations(d, p, x):
    # This also tests labelled permutations by using the expanded action.
    xx = power(x, 2)
    v = mul(d, power(x, 4))
    r = mul(p, d)
    w = mul(inv(r), v, r, v)
    y = mul(d, v)
    ok = mul(p, inv(xx), d, x) == mul(inv(xx), d, xx, p)
    assert ok == power_equations(d, p, x)
    assert ok == (
        inv(v) == v
        and mul(y, w) == mul(w, y)
        and power(y, 7) == power(w, 4)
        and mul(y, y, inv(w)) == x
    )
    if ok:
        assert w == power(x, 7)
    return ok


def check_lift(d, p, cycle, x, *, incidence=False):
    m = len(d)
    e = perm(m)
    h = (0, 2, 4, 5, 1, 7, 3, 6)
    a = tuple(i ^ 1 for i in range(8))
    z = tuple(i ^ 2 for i in range(8))
    hh = lift(h, [cycle] + [e] * 7)
    aa = lift(a, [e] * 4 + [p, inv(p), p, inv(p)])
    zz = lift(z, [e] * 4 + [d] * 4)
    xx = mul(x, x)
    change = lift(perm(8), [e, x, x, xx, x, xx, xx, xx])
    assert mul(hh, change) == mul(change, hh)
    reg = mul(inv(change), zz, change)
    assert transitive(hh, aa) and transitive(hh, reg)
    assert cycles(hh) == 2 * m + 1
    assert cycles(mul(hh, aa)) == cycles(mul(cycle, inv(p))) + cycles(p) + m
    assert cycles(mul(hh, reg)) == cycles(mul(cycle, d)) + cycles(d) + m
    if not incidence:
        assert prefix(d, cycle) and prefix(p, cycle)
    ok = equations(d, p, x)
    assert ok == (mul(aa, reg) == mul(reg, aa))
    if incidence:
        assert ok
        # Original square equations on all unpinned H cycles.
        columns = parts(hh)[1:]
        return det(
            [
                [
                    int(i in block)
                    - int(reg[i] in block)
                    + int(aa[reg[i]] in block)
                    - int(aa[i] in block)
                    for block in columns
                ]
                for offset in (0, 4 * m)
                for i in range(offset, offset + m)
            ]
        )
    return ok


def triple_slots(d0, e0, x0):
    size = len(d0)
    n = 3 * size
    m = 2 * n
    d = tuple((i + n) % m for i in range(m))
    t = list(range(n))
    b = list(range(n))
    s = list(range(n))
    positive = []
    for i in range(size):
        j = 3 * i
        t[j] = 3 * inv(e0)[i]
        b[j : j + 3] = [3 * inv(d0)[i] + 1, j + 2, j]
        s[j : j + 3] = [3 * x0[i] + 1, j + 2, j]
        positive.extend((j, j + 2, j + 1))
    cycle = perm(m, positive + [n + j for j in reversed(positive)])
    p = tuple(t + [n + i for i in b])
    x = tuple(s + [n + i for i in inv(s)])
    assert all((s[3 * i] - 1) // 3 == x0[i] for i in range(size))
    expected = mul(x0, x0) == mul(inv(d0), x0, e0)
    assert expected == (mul(power(s, 4), t) == mul(b, power(s, 3)))
    assert check_lift(d, p, cycle, x) == expected
    if expected:
        killed = set()
        for i in range(n):
            if i % 3:
                assert t[i] == i
                killed.add(power(s, 3)[i])
        assert killed == {i for i in range(n) if i % 3}
        for i in range(size):
            j = 3 * e0[i]
            left = [power(s, a)[t[j]] for a in range(4)]
            right = [power(s, a)[j] for a in range(3)]
            assert [v // 3 for v in left if v not in killed] == [i, x0[i]]
            assert [v // 3 for v in right if v not in killed] == [e0[i]]
    return expected


def doubled_cycles(lengths):
    n = 2 * sum(lengths)
    d = tuple(i ^ 1 for i in range(n))
    ys = []
    start = 0
    for length in lengths:
        top = list(range(start, start + 2 * length, 2))
        ys.extend((top, [i ^ 1 for i in reversed(top)]))
        start += 2 * length
    y = perm(n, *ys)
    return d, y, mul(d, y), ys


def incidence(lengths, blocks, rng):
    d, y, v, ys = doubled_cycles(lengths)
    n = len(d)
    # No planarity assumption is needed for this word determinant.
    slots = list(range(0, n, 2))
    rng.shuffle(slots)
    rs = []
    matrix = []
    for count, paired in blocks:
        selected = [i if rng.randrange(2) else v[i] for i in slots[:count]]
        del slots[:count]
        other = [v[i] for i in selected]
        if paired:
            rs.extend((selected, other))
            matrix.append(
                [
                    sum(int(i in col) - int(v[i] in col) for i in selected)
                    for col in ys[::2]
                ]
            )
        else:
            rs.append(selected + other)
    assert not slots and len(matrix) == len(lengths)
    r = perm(n, *rs)
    p = mul(r, d)
    assert mul(r, v) == mul(v, r)
    x = power(y, 2)
    actual = check_lift(d, p, perm(n, list(range(n))), x, incidence=True)
    factor = 2 ** sum(not paired for _, paired in blocks) * 7 ** lengths.count(1)
    assert actual == factor * det(matrix) ** 2
    return actual


def labels(rng):
    # R=1, DV of order seven. Use noncommuting S3 labels whose product
    # around each seven-cycle is one. The opposite V arrows are inverse.
    d, y, v, ys = doubled_cycles([7])
    one = perm(3)
    lifts = [one] * len(d)
    u = ys[0]
    for i in u[:-1]:
        lifts[i] = rng.choice(S3)
    lifts[u[-1]] = inv(mul(*(lifts[i] for i in reversed(u[:-1]))))
    for i in u:
        lifts[v[i]] = inv(lifts[i])
    assert any(mul(g, h) != mul(h, g) for g in lifts for h in lifts)
    vv = lift(v, lifts)
    dd = lift(d, [one] * len(d))
    yy = mul(dd, vv)
    assert inv(vv) == vv and power(yy, 7) == perm(len(yy))
    xx = power(yy, 2)
    assert equations(dd, dd, xx)
    assert mul(dd, power(xx, 4)) == vv
    assert tuple(xx[3 * i] // 3 for i in range(len(d))) == power(y, 2)


def main():
    rng = Random(437)
    accepted = 0
    total = 0
    for n in range(3, 9):
        e = perm(n)
        f = perm(n, list(range(n)))
        x = perm(n, (0, 2, 1))
        a = perm(n, (0, 1))
        for d0, e0 in [(e, x), (inv(x), e), (a, mul(inv(x), a, x, x))]:
            assert prefix(d0, f) and prefix(inv(e0), f)
            for test in (x, e, tuple(rng.sample(range(n), n))):
                accepted += triple_slots(d0, e0, test)
                total += 1
    values = set()
    for _ in range(8):
        values.add(incidence([7], [(7, True)], rng))
        values.add(incidence([1, 7], [(3, True), (2, False), (3, True)], rng))
        values.add(incidence([7, 7], [(6, True), (8, True)], rng))
    labels(rng)
    print("Two-copy block comparisons", total, "numerical solutions", accepted)
    print("Square determinant comparisons", 24, "values", sorted(map(int, values)))
    print("Noncommuting lift and seventh powers checked")


if __name__ == "__main__":
    main()
