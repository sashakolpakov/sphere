"""Test the dimension from h=1 and cycle repairs in the original action."""

from random import Random

from verify_fixed_coset_joins import joint
from verify_register_first_return import group
from verify_residue_complements import clock, cycles, inv, mul
from verify_signed_dual_pair import count, rank
from verify_simultaneous_forest import orbits


def verify(h, s, r, seen):
    assert mul(h, s) == mul(s, h)
    m = len(h)
    if len(set(orbits(r, s, h))) != 1:
        return
    w = mul(s, r)
    base = mul(w, s)
    prod = mul(w, w)
    big = mul(h, base)
    total = mul(h, prod)
    k = m - count(h)
    p = joint(r, base)
    u = joint(r, w)
    g2 = m + 2 * p - count(r) - count(base) - count(prod)
    odd = sum(len(c) % 2 for c in cycles(w))
    a = count(w) - odd + u - p
    assert a >= 0 and g2 >= 0 and g2 % 2 == 0
    # r and w variables. A step of H0 is r^-1 followed by w twice.
    rows = []
    for step in (r, base, prod):
        for cycle in cycles(step):
            row = [0] * (2 * m)
            for i in cycle:
                if step is r:
                    row[i] += 1
                else:
                    start = i
                    if step is base:
                        start = inv(r)[i]
                        row[start] -= 1
                    row[m + start] += 1
                    row[m + w[start]] += 1
            rows.append(row)
    assert 2 * m - rank(rows, 101) == m - u + g2 + a
    bh = (k + count(big) - count(base)) // 2
    bk = (k + count(total) - count(prod)) // 2
    assert bh + bk <= 2 * (k - u + 1)
    test = not k and m <= 6 and g2 + a == 0
    (free, diag), num = group(r, s, mul(h, s), test)
    if not k:
        assert free == g2 + a
        if free == 0:
            assert diag == [2] * odd
            if test:
                assert num == 4**odd
                seen.add("odd" if odd else "even")
    if not free:
        assert g2 + a <= bh + bk + u - 1
        if k and bh + bk:
            seen.add("split")
        if u > 1:
            seen.add("components")


def main():
    seen = set()
    rng = Random(2701)
    for m in range(1, 9):
        one = tuple(range(m))
        full = clock(m)
        verify(one, full, one, seen)
        verify(full, one, one, seen)
        for _ in range(40):
            r = tuple(rng.sample(one, m))
            s = tuple(rng.sample(one, m))
            verify(rng.choice([one, one, s, inv(s), mul(s, s)]), s, r, seen)
    assert seen == {"odd", "even", "split", "components"}, seen
    print(
        "Verified character dimensions, split bounds and free products of involutions."
    )


if __name__ == "__main__":
    main()
