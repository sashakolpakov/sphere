"""Check connected coefficient extensions and the fixed three-site power.

Run with worklogs on PYTHONPATH. Products act rightmost first.
"""

from math import gcd
from random import Random

from verify_residue_complements import (
    clock,
    cycles,
    from_cycles,
    inv,
    length,
    mul,
    prefix,
)
from verify_six_equation_lift import encode
from verify_three_letter_square_root import c, orbits
from verify_universal_six_equation_lift import check, common_order, relabel


def turn(n, *row):
    out = list(range(n))
    for i, j in zip(row, row[1:] + row[:1]):
        out[i] = j
    return tuple(out)


def coefficients(s, f, z=None):
    t = mul(s, s, inv(f), inv(s))
    e = mul(inv(f), t)
    n = len(s)
    assert mul(t, s, f) == mul(s, s)
    assert len(orbits(t, f)) == 1
    assert c(t) + c(f) + c(e) == n + 2
    if z is not None:
        assert c(z) == 1 and prefix(inv(f), z) and prefix(e, z)
    return t, e


def words(s, f, killed):
    """Cyclically reduce the square relators after setting selected letters to one."""
    out = []
    for i, (j, k) in enumerate(zip(s, f)):
        row = []
        for u in (i + 1, j + 1, -k - 1):
            if abs(u) - 1 in killed:
                continue
            if row and row[-1] == -u:
                row.pop()
            else:
                row.append(u)
        while row and row[-1] == -row[0]:
            row = row[1:-1]
        if row:
            out.append(tuple(row))
    return sorted(out)


def elementary(s, f):
    killed = set()
    while len(killed) < len(s):
        new = {abs(row[0]) - 1 for row in words(s, f, killed) if len(row) == 1}
        assert new
        killed |= new


def insert_after(p, i, *js):
    return mul(p, turn(len(p), i, *js))


def extend(s, f, i, count, z=None):
    """Lengthen once or add a triple and extend a clock."""
    n = len(s)
    m = n + count
    a = s[i]
    h = s[a]
    u = s[h]
    assert f[i] == i and i != a
    t, e = coefficients(s, f, z)
    before = [c(t), c(f), c(e), c(s)]
    fresh = tuple(range(n, m))
    ss, ff, tt, ee = (p + fresh for p in (s, f, t, e))
    if z is not None:
        z += fresh
    if count == 1:
        v = n
        p = turn(m, a, v)
        ss = mul(ss, p)
        ff = relabel(p, ff)
        tt = insert_after(tt, a, v)
        ee = relabel(p, mul(turn(m, inv(f)[a], v), ee))
        assert z is None
        kills = [a, v]
        increments = [0, 1, 0, 0]
    else:
        j, k, l = fresh
        assert f[a] == a
        ss = mul(ss, turn(m, j, k, l))
        ff = mul(ff, turn(m, a, k, j))
        tt = mul(insert_after(tt, h, l), turn(m, j, k))
        assert tt == mul(turn(m, u, l, j), t + fresh, turn(m, j, k, l))
        ee = mul(turn(m, a, j), insert_after(ee, h, l))
        if z is not None:
            z = mul(turn(m, a, j, k), insert_after(z, h, l))
            assert z[j] == k and z[k] == a
        kills = [a, j, k, l]
        increments = [1, 1, 1, 1]

    assert coefficients(ss, ff, z) == (tt, ee)
    after = [c(tt), c(ff), c(ee), c(ss)]
    assert [y - x for x, y in zip(before, after)] == increments
    assert (a + 1,) in words(s, f, set())
    killed = set()
    for r in kills:
        assert (r + 1,) in words(ss, ff, killed)
        killed.add(r)
    assert words(ss, ff, killed) == words(s, f, {a})
    return ss, ff, z


def undo(s, f, history):
    for i, count in reversed(history):
        n = len(s) - count
        a = s[i]
        if count == 1:
            f = relabel(turn(n + 1, a, n), f)
            s = mul(s, turn(n + 1, a, n))
        else:
            f = mul(f, turn(len(f), a, *range(n, len(f))))
        s, f = s[:n], f[:n]
        assert sorted(s) == sorted(f) == list(range(n))
    return s, f


def check_triples(t, f):
    """Follow all translates and verify connected support."""
    support = {0, 1, 2}
    assert mul(f, f) == turn(len(t), 0, 1, 2)
    assert all({g[i] for i in support} & support for g in (t, f))
    frontier = {tuple(sorted(support))}
    while len(support) < len(t):
        new = {tuple(sorted(g[i] for i in row)) for g in (t, f) for row in frontier}
        old = set(support)
        changed = True
        while changed:
            changed = False
            for row in new:
                if support.intersection(row) and not support.issuperset(row):
                    support.update(row)
                    changed = True
        assert support > old
        frontier = new


def build(s, f, indices, rng):
    old = s, f
    n = len(s)
    history = []
    assert c(s) % 2 == 0 and length(f) % 2 == 0 and f == inv(f)
    for i in indices:
        t, _ = coefficients(s, f)
        assert len(next(row for row in cycles(t) if s[i] in row)) == 3
        s, f, _ = extend(s, f, i, 1)
        history.append((i, 1))
    i = indices[-1]
    h = common_order(inv(f), coefficients(s, f)[1])
    z = relabel(inv(h), clock(len(s)))
    j = len(s)
    a = s[i]
    s, f, z = extend(s, f, i, 3, z)
    history.append((i, 3))
    m = len(s)
    assert m == n + 3 + len(indices)
    order = [j]
    for _ in range(m - 1):
        order.append(z[order[-1]])
    assert order[:3] == [j, j + 1, a]
    h = inv(order)
    s, f = (relabel(h, p) for p in (s, f))
    t, _ = coefficients(s, f, clock(m))
    assert t[:2] == (1, 0)
    sizes = [len(row) for row in cycles(t)]
    assert sizes.count(5) == 1 and sizes.count(4) == len(indices) - 1
    assert set(sizes) <= {2, 3, 4, 5}
    assert undo(relabel(order, s), relabel(order, f), history) == old
    check_triples(t, f)
    elementary(s, f)
    if gcd(m, 6) != 1:
        return 0
    assert not any(length(w) % 2 for w in (s, f, t))
    sr, fr, ok, matching = check(t, mul(t, s), rng)
    assert ok and sr == s and fr == f
    idm = tuple(range(m))
    aa, bb, _ = encode(idm, idm, idm, idm)
    x = mul(aa, bb, bb, matching)
    y = mul(inv(aa), matching, inv(bb))
    w = mul(inv(y), inv(x), y, inv(x), y)
    for word, transport in [(x, t), (y, mul(t, s)), (w, f)]:
        assert all(word[12 * i + 6] == 12 * transport[i] + 6 for i in range(m))
    vv = turn(12 * m, *(12 * i + 6 for i in range(m)))
    assert mul(relabel(mul(w, w), vv), inv(vv)) == turn(12 * m, 6, 18, 42)
    return 1


def seed(r):
    """An involution on triples with one fixed letter in each triple."""
    z = from_cycles([(i, i + 1, i + 2) for i in range(0, 3 * r, 3)])
    rev = [0] * (r - 1) + [1]
    pairs = [
        (3 * i + rev[i], 3 * ((i + 1) % r) + 1 - rev[(i + 1) % r]) for i in range(r)
    ]
    b = from_cycles(pairs + [(3 * i + 2,) for i in range(r)])
    d = mul(b, z)
    y = relabel(d, b)
    assert mul(d, d) == mul(y, d, z)
    s = inv(d)
    f = inv(y)
    assert coefficients(s, f)[0] == inv(z)
    assert mul(z, s, s) == mul(s, f)
    elementary(s, f)
    return s, f


def main():
    rng = Random(118)
    runs = matches = 0
    for r in (4, 6, 8, 10, 12):
        s, f = seed(r)
        h = tuple(rng.sample(range(len(s)), len(s)))
        s, f = (relabel(h, p) for p in (s, f))
        fixed = [i for i in range(len(f)) if f[i] == i]
        for _ in range(3):
            rng.shuffle(fixed)
            for b in range(4):
                matches += build(s, f, fixed[: 1 + b], rng)
                runs += 1
    assert matches
    print(
        f"Verified {runs} extensions and {matches} six-row actions with the fixed three-cycle."
    )


if __name__ == "__main__":
    main()
