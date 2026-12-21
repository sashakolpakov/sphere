"""Direct checks of the short commutator propagation on matching roots."""

from collections import defaultdict
from itertools import permutations, product
from math import gcd, lcm


def mul(p, *rest):
    for q in rest:
        p = tuple(p[i] for i in q)
    return p


def inv(p):
    p_inv = list(p)
    for i, j in enumerate(p):
        p_inv[j] = i
    return tuple(p_inv)


def orbit(p, i):
    o = [i]
    while p[o[-1]] != i:
        o.append(p[o[-1]])
    return o


def parts(ps):
    seen = set()
    leaders = []
    for i in range(len(ps[0])):
        if i in seen:
            continue
        leaders.append(i)
        todo = [i]
        seen.add(i)
        for j in todo:
            for p in ps:
                if p[j] not in seen:
                    seen.add(p[j])
                    todo.append(p[j])
    return leaders


def commutes(x, y):
    return mul(x, y) == mul(y, x)


def read(y, b0, b):
    x0, x = mul(y, b0), mul(y, b)
    r = mul(inv(x0), inv(x), x0, x)
    assert r == mul(b0, y, b, b0, y, b)
    return r


def test(y, z, family):
    n = len(y)
    zi = inv(z)
    d = lcm(*(len(orbit(z, i)) for i in z))
    rows = {(b, c): read(y, b, c) for b, c in product(family, repeat=2)}
    k = max(len({rows[b, c] for c in family}) for b in family)
    survivors = family
    group = set()
    for step in range(d):
        if step == 0:
            first = mul(y, survivors[0])
            assert mul(zi, first, first, z, inv(first)) == mul(zi, y, z, y)
        choices = []
        for b0 in survivors:
            fibres = defaultdict(list)
            for b in survivors:
                fibres[rows[b0, b]].append(b)
            next_group = group | {mul(y, b0)} | {mul(zi, h, z) for h in group}
            for fibre in fibres.values():
                for b, c in product(fibre, repeat=2):
                    m = mul(c, b)
                    assert mul(inv(m), y, m, y) == mul(b, z, m, zi, b)
                    assert all(commutes(h, m) for h in next_group)
                choices.append((fibre, next_group))
        survivors, group = max(choices, key=lambda t: len(t[0]))
    assert len(family) <= len(survivors) * k**d

    shifts = [y]
    for _ in range(d - 1):
        shifts.append(mul(zi, shifts[-1], z))
    adjacent = [mul(shifts[(j + 1) % d], shifts[j]) for j in range(d)]
    reps = parts(adjacent)
    if len(parts([y, z])) == 1:
        lengths_gcd = gcd(*(len(orbit(z, i)) for i in z))
        bound = lengths_gcd * (1 if any(y[i] == i for i in y) else 2)
        assert len(reps) <= bound
        assert len(family) <= k**d * n**bound
    signatures = set()
    for b in survivors:
        m = mul(b, survivors[0])
        assert all(commutes(m, mul(p, q)) for p, q in product(shifts, repeat=2))
        signatures.add(tuple(m[i] for i in reps))
    assert len(signatures) == len(survivors)
    return len(survivors)


def check(n):
    invs = [b for b in permutations(range(n)) if inv(b) == b]
    tested = remaining = 0
    for z in permutations(range(n)):
        charts = defaultdict(list)
        for b in invs:
            y = mul(b, z, b, inv(z), b)
            charts[y].append(b)
        for y, family in charts.items():
            if len(family) > 1:
                remaining += test(y, z, family) > 1
                tested += 1
    print(f"n={n} nontrivial charts={tested} nontrivial final fibres={remaining}")
    return remaining


if __name__ == "__main__":
    assert sum(check(n) for n in range(3, 6))
