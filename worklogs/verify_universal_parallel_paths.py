"""Check the parallel paths, signs and the passage between the two groups."""

from collections import Counter
from random import Random

from verify_all_commuting_registers import invariants
from verify_common_runs import keep
from verify_functional_diagrams import nc
from verify_residue_complements import prefix
from verify_two_hub_rotations import cyc, inv, mul, orbs, plane


def contour(p, sign):
    q = inv(p)
    positions = []
    for i, j in enumerate(q):
        pair = [j + 1, -1 - i]
        positions.extend(pair if sign[i] else pair[::-1])
    return nc(positions)


def test(t, f, sign, stats):
    r = range(len(t))
    y = mul(t, inv(f))
    z = mul(inv(t), f, t)
    assert mul(y, t, z) == mul(t, t)
    assert f == mul(inv(y), t)
    a = inv(y)
    bsign = tuple(not sign[t[i]] for i in r)
    left = contour(a, sign)
    right = contour(z, bsign)
    for p, b, ok in [(a, sign, left), (z, bsign, right)]:
        criterion = all(b[i] == b[p[i]] for i in r)
        for value in (True, False):
            keepers = [i for i in r if b[i] == value]
            if not keepers or not criterion:
                continue
            l = cyc(len(keepers), list(range(len(keepers))))
            criterion &= prefix(keep(p, keepers), l if value else inv(l))
        if ok:
            assert criterion
    if not left or not right:
        return
    stats["admitted orders"] += 1
    assert all(sign[t[i]] == sign[i] and bsign[i] != sign[i] for i in r)
    assert plane(y, z)
    before = [[1 + i, 1 + t[i], -1 - f[i]] for i in r]
    after = [[1 + i, 1 + t[i], -1 - z[i]] for i in r]
    for i in r:
        assert before[t[i]] == [
            (1 + t[abs(j) - 1]) * (1 if j > 0 else -1) for j in after[i]
        ]
    if invariants(len(t), after) != (0, []):
        return
    stats["units"] += 1
    orbits = orbs(y, z)
    if len(orbits) > 1:
        stats["split"] += 1
    for comp in orbits:
        assert set(comp) == {t[i] for i in comp}
        if all(t[t[t[i]]] == i for i in comp):
            assert plane(keep(t, comp), keep(z, comp))
            if any(t[i] != i for i in comp):
                stats["triples"] += 1


def main():
    stats = Counter()
    rng = Random(649236)
    for n in (1, 2, 3, 4, 5, 7, 9, 13):
        sites = list(range(n))
        l = cyc(n, sites)
        for _ in range(55):
            t = tuple(rng.sample(sites, n))
            f = tuple(rng.sample(sites, n))
            y, z = mul(t, inv(f)), mul(inv(t), f, t)
            assert contour(inv(y), [False] * n) == prefix(y, l)
            assert contour(z, [True] * n) == prefix(z, l)
            for signs in ([True] * n, [rng.randrange(2) for i in sites]):
                test(t, f, signs, stats)
        if n >= 3:
            t = cyc(n, (0, 1, 2))
            for f in (tuple(sites), t, inv(t)):
                test(t, f, [False] * 3 + [True] * (n - 3), stats)
                test(t, f, [True] * 3 + [False] * (n - 3), stats)
    print(dict(stats))
    assert stats["split"] and stats["triples"]


if __name__ == "__main__":
    main()
