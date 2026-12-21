"""Check the cycle and factorial bounds directly from commuting-register words."""

from itertools import combinations
from random import Random

from verify_all_commuting_registers import HORIZONTAL, H, K, R, based, invariants
from verify_fixed_coset_joins import first, joint
from verify_residue_complements import clock, cycles, inv, mul
from verify_signed_dual_pair import count


def colouring(h, w):
    colour = {}
    nonbip = 0
    for i in range(len(h)):
        if i in colour:
            continue
        colour[i] = 0
        todo = [i]
        conflict = False
        for j in todo:
            for k, bit in ((h[j], 0), (w[j], 1)):
                val = colour[j] ^ bit
                if k in colour:
                    conflict |= val != colour[k]
                else:
                    colour[k] = val
                    todo.append(k)
        nonbip += conflict
    return joint(h, w) - nonbip


def check(r, s, v, expect=None):
    m = len(r)
    h = mul(v, inv(s))
    assert mul(s, v) == mul(v, s)
    t = mul(v, r)
    w = mul(s, r)
    big = mul(t, s)
    bigk = mul(big, r)
    assert bigk == mul(h, w, w)
    fixed = tuple(i for i in range(m) if h[i] == i)
    b = sum(not set(row).intersection(fixed) for row in cycles(big))
    o = joint(r, big)
    u = joint(h, w)
    z = colouring(h, w)
    sq = mul(w, w)
    p = joint(h, sq)
    odd = sum(len(row) % 2 for row in cycles(w))
    a = count(w) - odd + u - p
    assert a >= 0 and odd + a >= u - z
    if expect is not None:
        native = based((r, s, v), [(2, 3, -2, -3), HORIZONTAL, R, H, K])
        assert invariants(3 * m, native) == (0, expect)
        assert u <= o and z < o
    if count(big) + count(bigk) + count(r) != m + 2 * o or u > o or z >= o:
        return
    g2 = m + 2 * p - count(h) - count(sq) - count(bigk)
    assert g2 >= 0 and g2 % 2 == 0
    assert g2 + a <= count(big) - count(h) + count(r) - 1
    tau = first(big, fixed)
    j = len(fixed) - count(tau)
    assert j == len(fixed) - count(big) + b
    assert j + count(h) - len(fixed) + g2 + a <= count(r) - 1 + b
    # The complement arrows and the first return recover all of s.
    recovered = list(s)
    for i in fixed:
        recovered[i] = None
    for i in fixed:
        dest = t[i]
        while dest not in fixed:
            dest = t[recovered[dest]]
        recovered[fixed[inv(tau)[fixed.index(dest)]]] = i
    assert tuple(recovered) == s
    if count(r) == 1 and b == 0:
        assert m % 2 and count(h) == m and mul(w, w) == r and inv(w) == s


def matching(q, rng):
    n = 2 * q
    order = clock(n)
    sides = rng.sample(range(n), n)
    pair = list(range(n))
    for i, j in zip(sides[::2], sides[1::2], strict=True):
        pair[i] = j
        pair[j] = i
    product = mul(order, pair)
    left = q
    while True:
        pos = {x: i for i, x in enumerate(cycles(order)[0])}
        for i, j in combinations([i for i in range(n) if i < pair[i]], 2):
            lo, hi = sorted((pos[i], pos[pair[i]]))
            if (lo < pos[j] < hi) != (lo < pos[pair[j]] < hi):
                turn = list(range(n))
                for x in (i, j):
                    y = pair[x]
                    turn[x], turn[y] = y, x
                    pair[x], pair[y] = x, y
                order = mul(order, turn)
                assert count(order) == 1 and mul(order, pair) == product
                left -= 2
                break
        else:
            break
    assert left + 1 == count(product)


def main():
    rng = Random(82103)
    for n in range(1, 15):
        r = clock(n)
        one = tuple(range(n))
        if n % 2:
            s = tuple((i + n // 2) % n for i in range(n))
            check(r, s, s, [2])
        check(r, inv(r), one, [2 * n])
        swap = tuple(range(n, 2 * n)) + one
        check(r + tuple(n + i for i in one), swap, swap, [])
        for _ in range(30):
            s = tuple(rng.sample(range(n), n))
            check(r, s, rng.choice((inv(s), s, one)))
            matching(n, rng)
    print(
        "Verified the original return words, sign orbits, four costs and matching reconstruction."
    )


if __name__ == "__main__":
    main()
