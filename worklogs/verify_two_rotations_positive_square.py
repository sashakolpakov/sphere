"""Verify the active-only rotations with gaps, including the four-role profiles."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_cross_cycle_label_exchanges import reduced_group, s3_homs
from verify_modular_edge_phases import count_components, rank
from verify_positive_triple_gadget import ROLES, replacement
from verify_residue_complements import clock, cycles, from_cycles, inv, mul
from verify_three_active_roles import ids


def rotation(p, bits):
    e = tuple(t for i in range(len(p)) for t in (2 * i + 1, 2 * p[i]))
    j = list(range(len(e)))
    for i, a in enumerate(bits):
        if a:
            s, t = 2 * i + 1, 2 * p[i]
            j[s], j[t] = t, s
    out = mul(j, e, j)
    assert len(cycles(out)) == len(cycles(p))
    return out


def expand(p, q, l, r, rng):
    n = len(p)
    b = [(i + n) % (2 * n) for i in range(2 * n)]
    d = list(p) + [i + n for i in q]
    for i, keep in enumerate(l + r):
        if keep:
            continue
        for _ in range(rng.randrange(1, 7)):
            d.append(d[i])
            d[i] = len(b)
            b.append(len(b))
    return tuple(b), tuple(d)


def compress(b, d, bank):
    first = tuple(i for i, j in enumerate(b) if i != j and bank[i] == 0)
    second = tuple(b[i] for i in first)
    assert all(bank[i] == 1 for i in second)

    def one(side):
        index = {i: j for j, i in enumerate(side)}
        order = []
        for i in side:
            j = d[i]
            while j == b[j]:
                j = d[j]
            order.append(index[j])
        return tuple(order), tuple(b[d[i]] != d[i] for i in side)

    p, l = one(first)
    q, r = one(second)
    return p, q, l, r


def check(p, q, l, r, rng):
    k = len(p)
    b, d = expand(p, q, l, r, rng)
    n = len(b)
    y, z = mul(d, b, inv(d)), mul(b, d)
    a, h = rotation(p, l), rotation(q, r)
    assert count_components(a, h) == count_components(p, q) == count_components(d, b)
    assert len(cycles(z)) == len(cycles(mul(p, q)))
    assert len(cycles(mul(y, z))) == len(cycles(mul(a, h)))
    if all(l + r):
        assert len(cycles(mul(a, h))) == len(cycles(mul(p, p, inv(q)))) + len(
            cycles(mul(inv(p), q, q))
        )
    # Trace both phases between successive active crossings, using full D.
    step = (inv(d), mul(d, d))
    bank = [-1] * len(b)
    for i in range(2 * k):
        j = i
        while bank[j] < 0:
            bank[j] = i // k
            j = d[j]
        for phase in range(2):
            t = phase
            value = i
            while True:
                value = step[t][value]
                t ^= 1
                if b[value] != value:
                    break
            assert value // k == i // k
            assert 2 * (value % k) + t == (a, h)[i // k][2 * (i % k) + phase]
    assert -1 not in bank
    assert compress(b, d, bank) == (p, q, l, r)
    # Each Z return has exactly two active visits per PQ step.
    assert sorted(sum(b[i] != i for i in row) for row in cycles(z)) == sorted(
        2 * len(row) for row in cycles(mul(p, q))
    )
    native = [(i + 1, d[i] + 1, -z[i] - 1) for i in range(n)]
    rows = [(i + 1,) + ((p[i] + 1,) * l[i]) + ((q[i] + 1,) * r[i]) for i in range(k)]
    defect = k - rank(rows)
    assert n - rank(native) == defect
    assert defect >= count_components(y, z) - count_components(d, b)
    if k <= 5:
        assert s3_homs(*reduced_group(n, native)) == s3_homs(*reduced_group(k, rows))


def role_template():
    # Twelve indices, right actions of four permutations with pair returns 2,2,2,3.
    group = list(product(permutations(range(3)), range(2)))
    m = len(group)
    a, b, c, d = (
        tuple(group.index((mul(x, p), bit ^ t)) for x, bit in group)
        for p, t in [((0, 1, 2), 0), ((0, 1, 2), 1), ((0, 2, 1), 0), ((1, 0, 2), 0)]
    )
    for x, y, period in [(a, d, 2), (a, b, 2), (b, c, 2), (c, d, 3)]:
        assert all(len(row) == period for row in cycles(mul(inv(x), y)))
    # Node cycles of the four length-three paths and two connectors.
    nodes = []
    for i in range(m):

        def site(j, i=i):
            return m * j + i

        for j in range(0, 24, 6):
            nodes.extend([(site(j + 1), site(j + 2)), (site(j + 3), site(j + 4))])
        nodes.extend(
            [
                (site(0), site(6), site(24)),
                (site(12), site(18), site(25)),
                (site(27), site(28)),
                (site(26), 11 * m + inv(b)[i], 5 * m + inv(a)[i]),
                (site(29), 23 * m + inv(d)[i], 17 * m + inv(c)[i]),
            ]
        )
    reversal = tuple((i // m ^ 1) * m + i % m for i in range(30 * m))
    order = mul(from_cycles(nodes), reversal)
    bank = [int(i // m in ROLES[1] or i // m in ROLES[3]) for i in range(len(order))]
    assert all(bank[i] == bank[j] for i, j in enumerate(order))
    return reversal, order, bank, m


def profile():
    b, d, bank, m = role_template()
    # The labels of the two graphs used by insertion I.
    y, z = mul(d, b, inv(d)), mul(b, d)
    u = ids(y, z)
    g = ids(mul(d, b), mul(y, z))
    assert len(set(u)) == len(set(g))

    def spanning():
        rng = Random(46709)
        for _ in range(100):
            rows = [u.copy(), g.copy()]
            marked = []
            for i in rng.sample(range(len(b)), len(b)):
                if any(t[i] == t[d[i]] for t in rows):
                    continue
                marked.append(i)
                for t in rows:
                    v, w = t[i], t[d[i]]
                    t[:] = [v if r == w else r for r in t]
            if len(marked) + 1 == len(set(u)):
                return marked
        raise AssertionError("fixture lacks simultaneous trees")

    bb, dd = list(b), list(d)
    for i in spanning():
        dd.append(dd[i])
        dd[i] = len(bb)
        bb.append(len(bb))
        bank.append(bank[i])
    b, d, bank, _ = replacement(bb, dd, bank)
    assert count_components(mul(d, b, inv(d)), mul(b, d)) == 1
    p, q, l, r = compress(b, d, bank)

    def counts(v):
        return Counter(map(len, cycles(v)))

    assert counts(p) == {4: 3 * m, 18: m}
    assert counts(q) == {6: 3 * m, 12: m // 2, 18: m // 3}
    assert counts(mul(p, q)) == {1: 8 * m, 2: 3 * m, 3: 4 * m, 4: m}
    assert len(cycles(mul(rotation(p, l), rotation(q, r)))) == 14 * m + 2
    assert len(b) == 2 * len(p) + (l + r).count(False)
    assert count_components(p, q) == 1
    return len(p)


def main():
    rng = Random(91283)
    for n in range(1, 25):
        for i in range(24):
            p = tuple(rng.sample(range(n), n))
            q = tuple(rng.sample(range(n), n)) if i % 2 else clock(n)
            l = tuple(rng.randrange(2) for _ in range(n)) if i else (1,) * n
            r = tuple(rng.randrange(2) for _ in range(n)) if i else (1,) * n
            check(p, q, l, r, rng)
    print(
        f"Verified the two rotations with arbitrary gaps, plus the {profile()}-letter profile."
    )


if __name__ == "__main__":
    main()
