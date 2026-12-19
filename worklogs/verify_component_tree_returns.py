"""Verify marked component trees, then align both charts and check the original group."""

from random import Random

from verify_auxiliary_split_return_matchings import table
from verify_cyclic_periodic_anchor import free_reduce
from verify_split_three_bank_cycle import first_return
from verify_unrestricted_dihedral_returns import (
    c_pair,
    cycles,
    inverse,
    mul,
    orbit_labels,
    permutation,
    plane,
    reduced,
    regina_group,
)


def extended(x, n):
    return (*x, *range(len(x), n))


def defect(a, b):
    return (
        len(a)
        + 2 * orbit_labels(a, b)[1]
        - sum(len(cycles(x)) for x in [a, b, mul(a, b)])
    )


def component_test(x0, y, lam):
    t = len(lam)
    d = tuple(range(t))
    assert first_return(x0, d) == d
    sigma = first_return(mul(x0, y), d)
    x = mul(extended(lam, len(y)), x0)
    assert first_return(mul(x, y), d) == mul(lam, sigma)
    labels, a = orbit_labels(x0, y)
    assert len(set(labels[:t])) == a
    b = orbit_labels(lam, sigma)[1]
    bridges = permutation(t, [[i for i in d if labels[i] == j] for j in range(a)])
    cc = orbit_labels(bridges, lam, sigma)[1]
    assert cc == orbit_labels(x, y)[1]
    assert defect(x, y) == defect(x0, y) + defect(lam, sigma) + 2 * (
        len(cycles(sigma)) - a - b + cc
    )
    return x, sigma


def complete(p, r, s):
    t = len(p)
    sigma = mul(inverse(p), r)
    lam = mul(s, p)
    assert defect(lam, sigma) == 0
    labels, _ = orbit_labels(lam, sigma)
    reps = set()
    star = []
    parts = []
    for row in cycles(sigma):
        v = labels[row[0]]
        if v not in reps:
            star.append(row)
            reps.add(v)
        else:
            parts.append([row])
    parts.append(star)
    y = list(range(t))
    rows = []

    def edge():
        a = len(y)
        y.extend([a + 1, a])
        return a, a + 1

    for part in parts:
        v = [list(row) for row in part]
        for j in range(1, len(v)):
            a, b = edge()
            v[j - 1].append(a)
            v[j].append(b)
        first = True
        for row in v:
            out = []
            for i in row:
                if i < t and not first:
                    a, b = edge()
                    out.extend([a, i, b])
                else:
                    out.append(i)
                if i < t:
                    first = False
            rows.append(out)
    y = tuple(y)
    z = permutation(len(y), rows)
    assert len(y) <= 5 * t
    x0 = mul(z, y)
    x, ret = component_test(x0, y, lam)
    assert ret == sigma and plane(x, y)
    return mul(extended(p, len(y)), z), y


def align(q, p, r, s, rng):
    t = len(s)
    charts = [complete(k, r, s) for k in [q, p]]
    names = [dict(enumerate(range(t))) for _ in range(2)]
    z = list(r)
    for i in range(t):
        pos = i
        nexts = [a[i] for a, _ in charts]
        while any(j >= t for j in nexts):
            a = [j for j in (0, 1) if nexts[j] >= t]
            if not rng:
                a = a[:1]
            elif rng.randrange(2):
                a = [rng.choice(a)]
            z[pos] = len(z)
            pos = len(z)
            z.append(r[i])
            for k in a:
                names[k][nexts[k]] = pos
                nexts[k] = charts[k][0][nexts[k]]
        assert nexts == [r[i], r[i]]
    involutions = []
    for (_, y), lookup in zip(charts, names):
        assert len(lookup) == len(y)
        h = list(range(len(z)))
        for i, j in enumerate(y):
            h[lookup[i]] = lookup[j]
        involutions.append(tuple(h))
    assert len(z) <= 9 * t
    return tuple(z), *involutions


def check_aligned(data, rng):
    q, p, r, s = data.q, data.p, data.r, data.s
    assert orbit_labels(mul(inverse(p), r), mul(inverse(q), r))[1] == 1
    z, c, d = align(q, p, r, s, rng)
    t = mul(c, d)
    e = inverse(t)
    e3 = mul(mul(e, e), e)
    e4 = mul(e3, e)
    P, L = mul(c, e3), mul(c, e4)
    ff = mul(extended(s, len(z)), z)
    f = mul(ff, e4)
    assert c_pair(P, L)[1] == c and mul(L, P) == t
    marks = tuple(range(len(s)))
    assert first_return(ff, marks) == mul(s, r)
    for g, u, y in [(p, P, d), (q, L, c)]:
        x = mul(f, u)
        assert x == mul(ff, y)
        assert first_return(x, marks) == mul(s, g)
        assert plane(ff, y)
    if rng is None:
        assert ff == f
        assert all(not free_reduce(row) for row in reduced(P, L, f, 0)[2])
    if len(cycles(f)) == len(cycles(ff)):
        rows = reduced(P, L, f, 0)[2]
        group = regina_group(len(rows), rows)
        if not group.countGenerators():
            assert plane(f, P) and plane(f, L)
            return True
    return False


def main():
    rng = Random(177)
    for t in range(1, 27):
        for _ in range(12):
            n = rng.randint(t, 3 * t)
            slots = [[i] for i in range(t)]
            for i in range(t, n):
                rng.choice(slots).append(i)
            x0 = permutation(n, slots)
            names = rng.sample(range(n), n)
            y = permutation(n, [names[i : i + 2] for i in range(0, n - 1, 2)])
            lam = tuple(rng.sample(range(t), t))
            component_test(x0, y, lam)
    for n, pi in [
        (1, (0,)),
        (5, (0, 3, 2, 1, 4)),
        (7, (0, 3, 2, 1, 4, 5, 6)),
        (9, (0, 5, 2, 7, 4, 1, 6, 3, 8)),
    ]:
        unit = tuple(range(n))
        for layers in [[[unit], [unit]], [[unit, pi, unit], [unit, unit, unit]]]:
            u = table(pi, layers)
            check_aligned(u, None)
            for _ in range(6):
                check_aligned(u, rng)
    # Single three-site path. C and D share exactly one endpoint.
    c = (1, 0, 2)
    d = (0, 2, 1)
    t = mul(c, d)
    ff = (2, 1, 0)
    f = mul(ff, inverse(t))
    p, l = c, mul(c, inverse(t))
    assert plane(ff, c) and plane(ff, d)
    assert plane(f, p) and plane(f, l)
    assert not regina_group(1, reduced(p, l, f, 0)[2]).countGenerators()
    print(
        "Checked component deficits, tree completions, simultaneous alignments and a three-site overlap."
    )


if __name__ == "__main__":
    main()
