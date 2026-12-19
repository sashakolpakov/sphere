"""Verify both tree projections directly on the four-port parameters."""

from itertools import permutations
from random import Random

from verify_paired_square_ports import (
    Y,
    Z,
    copies,
    count,
    cycles,
    inverse,
    mul,
    orbit_count,
    paired,
    rank,
    test,
)


def pairing(size, pairs):
    p = list(range(size))
    for i, j in pairs:
        p[i], p[j] = j, i
    return tuple(p)


def check(psi, t):
    m = len(t)
    planar, full = test(psi, t)
    pi = mul(t, t)
    unit = tuple(range(m))
    s = mul(copies(Z, m), copies(Y, m))
    tr = mul(inverse(psi), s)
    h = pairing(5 * m, ((5 * i + 4, 5 * j + 3) for i, j in enumerate(t)))
    h0 = pairing(5 * m, ((5 * i + 4, 5 * i + 3) for i in unit))
    e = pairing(5 * m, ((5 * i, 5 * j + 2) for i, j in enumerate(pi)))
    lam = mul(e, psi)
    c = mul(h, lam)
    ell = count(lam) - m
    q = (count(mul(h0, lam)) - ell) // 2
    r = count(lam) - orbit_count(lam, h)
    if planar:
        assert count(c) - m == ell + m - 2 * r
        assert orbit_count(psi, e) - orbit_count(psi, mul(h, e)) == r
    if full:
        x = [0] * (5 * m)
        for j, cycle in enumerate(cycles(lam), 1):
            for i in cycle:
                x[i] = j
        arrows = [(x[5 * i + 4], x[5 * j + 3]) for i, j in enumerate(t)]
        assert rank(arrows) == rank(arrows[i] + arrows[j] for i, j in enumerate(t)) == r
        f = sum(i == j for i, j in enumerate(t))
        assert 0 <= r + q - count(t) <= q + m - count(pi) - f

    if pi == unit:
        R = mul(e, s)
        u = orbit_count(R, tr) - m
        v = orbit_count(e, psi) - m
        assert ell == u + v - 1
        if full:
            assert r == u + m - orbit_count(mul(h, R), tr)
            assert r < min(u, v)
    return full, pi == unit, r


def main():
    rng = Random(9127)
    data = []
    for m in range(2, 7):
        y, z = copies(Y, m), copies(Z, m)
        unit = tuple(range(m))
        shift = unit[1:] + (0,)
        psi = paired(shift, unit)
        for t in permutations(unit):
            data.append(check(psi, t))
        for _ in range(300):
            q = list(psi)
            i, j = rng.sample([i for i in range(5 * m) if i % 5 != 1], 2)
            q[i], q[j] = q[j], q[i]
            k = mul(inverse(q), z)
            if (
                count(k) + count(z) + count(q) != 5 * m + 2
                or orbit_count(k, z) > 1
                or count(mul(k, y)) != count(k) + 2 * m
            ):
                continue
            psi = tuple(q)
            order = rng.sample(unit, m)
            t = pairing(m, zip(order[::2], order[1::2]))
            data.append(check(psi, t))
    total = sum(f for f, _, _ in data)
    both = sum(f and is_inv and r > 0 for f, is_inv, r in data)
    assert both
    print(
        f"Verified {len(data)} inputs, {total} full ranks and {both} full-rank involutions with nonzero projected rank."
    )


if __name__ == "__main__":
    main()
