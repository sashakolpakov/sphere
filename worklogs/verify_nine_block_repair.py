"""Test the imprimitive lifts and the free quotient before and after repair."""

from itertools import combinations, permutations
from math import comb

from verify_cross_cycle_label_exchanges import reduced_group
from verify_order_three_twisted_square import defect
from verify_residue_complements import prefix
from verify_restored_targets import read_prefix, reduce_word, rel
from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs
from verify_two_name_targets import coeff, restore


def lift(pi):
    m = len(pi)
    alpha = cyc(m, tuple(range(m)))
    ti = cyc(9, (0, 4, 6, 3, 2), (1, 5), (7, 8))
    zi = cyc(9, (0, 7, 6, 5, 1), (2, 3))
    unit = tuple(range(m))
    gi = [inv(pi), inv(pi), pi, unit, pi, unit, unit, unit, alpha]
    t = tuple(ti[j] * m + i for j in range(9) for i in gi[j])
    z = tuple(zi[j] * m + i for j in range(9) for i in unit)
    return t, z, set(range(3 * m, 4 * m))


def check(pi, all_masks):
    m = len(pi)
    n = 9 * m
    t, z, pins = lift(pi)
    d, w = coeff(t, z)
    assert o(z, d) == 1 and (c(z), c(d), c(w)) == (4 * m, 3 * m + 1, 2 * m + 1)
    assert defect(inv(d), z) == 0
    a = mul(z, t)
    q = read_prefix(a, {z[j] for j in pins})
    test = prefix(q, w)
    assert test == prefix(pi, cyc(m, tuple(range(m))))
    tp, zp = restore(t, z, pins)
    dp, _ = coeff(tp, zp)
    assert o(zp, dp) == 1 and (defect(inv(dp), zp) == 0) == test
    labels = {v: h for h, b in enumerate(orbs(w)) for v in b}
    u = list(range(1, m + 1))
    v = [-u[i] for i in pi]
    values = u + u + v + [0] * m + v + [0] * (4 * m)
    for row in rel(t, z):
        assert not reduce_word(values[abs(x) - 1] * (1 if x > 0 else -1) for x in row)
    for i, h in enumerate(pi):
        if i == h:
            continue
        choices = {j for j, k in enumerate(values) if abs(k) == h + 1}
        assert {j for j in choices if labels[j] == labels[a[j]]} == {2 * m + i}
        assert a[2 * m + i] == 7 * m + h
    for subset in (set(), pins, set(sorted(pins)[::2])):
        gs, words = reduced_group(n, rel(t, z, subset))
        assert not words and len(gs) == m - len(subset)
    if all_masks:
        found = False
        possible = [k for k in range(n) if labels[k] == labels[a[k]]]
        for r in range(len(possible) + 1):
            for b in combinations(possible, r):
                if not prefix(read_prefix(a, b), w):
                    continue
                gs, words = reduced_group(n, rel(t, z, {z.index(x) for x in b}))
                if not gs:
                    assert not words and test
                    found = True
        assert found == test
    return d, test


def main():
    for m in range(1, 6):
        count = 0
        ds = set()
        for pi in permutations(range(m)):
            d, test = check(pi, m <= 2)
            ds.add(d)
            count += test
        assert len(ds) == 1 and count == comb(2 * m, m) // (m + 1)
        print(m, count)


if __name__ == "__main__":
    main()
