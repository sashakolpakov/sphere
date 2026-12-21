"""Verify the two orders and the orbit count at fixed cosets."""

from itertools import permutations

from verify_cubic_sequence import rank5
from verify_permuting_selected_sites import first
from verify_repeated_L import joined
from verify_residue_complements import clock, cycles, inv, mul, prefix
from verify_signed_dual_pair import count
from verify_simultaneous_forest import orbits


def joint(p, q):
    return len(set(orbits(p, q))) if p else 0


def verify(blocks, seen):
    a, p, d, t = joined(*blocks)
    n = len(a)
    f = tuple(i for i in range(n) if i == a[i])
    l = mul(inv(d), t)
    c = mul(d, a)
    assert mul(p, a, a) == mul(c, c, t) and prefix(p, d) and prefix(d, t)
    mu, lam = first(p, f), first(l, f)
    b = len(f)
    assert all(mu[i] == i or lam[i] == i for i in range(b))
    left = tuple(i for i in range(b) if lam[i] == i)
    right = tuple(i for i in range(b) if lam[i] != i)
    ma, lb = first(mu, left), first(lam, right)
    for s in permutations(range(b)):
        full = list(range(n))
        for i, j in enumerate(s):
            full[f[i]] = f[j]
        tt = mul(t, full)
        if count(tt) != 1:
            continue
        dd, pp = mul(d, inv(full)), mul(p, inv(full))
        if not (prefix(pp, dd) and prefix(dd, tt)):
            continue
        aa = mul(a, full)
        rows = []
        for i in range(n):
            row = [0] * n
            row[i] += 1
            row[aa[i]] += 1
            row[tt[i]] -= 1
            row[c[tt[i]]] -= 1
            rows.append(row)
        if rank5(rows) < n - 1:
            continue
        sq = mul(s, s)
        tau, rho, delta = first(s, left), first(s, right), first(sq, right)
        ra = count(ma) - joint(ma, tau)
        rb = count(lb) - joint(lb, rho)
        e = ea = mix = 0
        for v in cycles(s):
            even = len(v) % 2 == 0
            e += even
            if all(i in left for i in v):
                ea += even
            elif any(i in left for i in v):
                mix += 1
                assert even and len({j % 2 for j, i in enumerate(v) if i in right}) == 1
                assert all(
                    rho[right.index(i)] == delta[right.index(i)]
                    for i in v
                    if i in right
                )
        assert joint(lam, sq) - joint(lam, s) == e == len(blocks) - 1 == ra + rb + mix
        assert ea == ra and joint(lb, delta) == count(lb)
        assert prefix(inv(delta), lb)
        assert count(ma) + count(tau) + count(mul(ma, inv(tau))) == len(
            left
        ) + 2 * joint(ma, tau)
        if mix:
            seen.add("mixed")
        if rb:
            seen.add("right")
        if ra:
            seen.add("left")


def main():
    x = ((0, 1), (1, 0), (1, 0))
    y = ((0, 2, 5, 1, 4, 3), (0, 4, 2, 3, 1, 5), (5, 3, 2, 4, 1, 0))
    z = ((0, 5, 4, 1, 2, 3), (1, 0, 5, 4, 3, 2), clock(6))
    seen = set()
    for blocks in [
        (x, y),
        (y, y),
        (x, x),
        (x, y, z),
        (x, x, y),
        (x, y, y),
        (x, y, y, z),
    ]:
        verify(blocks, seen)
    assert seen == {"mixed", "left", "right"}, seen
    print("Verified both orbit identities, mixed cycles and the two prefix counts.")


if __name__ == "__main__":
    main()
