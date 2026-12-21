"""Test separation, component amalgamation and all three inverse prefixes."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_all_commuting_registers import invariants
from verify_common_runs import keep
from verify_register_first_return import hom
from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_signed_dual_pair import count, cycle_names, plane
from verify_simple_edge_partitions import packets
from verify_twin_tour import orb, planar
from verify_two_hub_rotations import cyc


def triangle(a, b, c):
    omit = {z[0] for z in orb(a, b)}
    rows = [[] for i in a]
    n = 0
    for j, p in enumerate((a, b, c)):
        for z in cycles(p):
            if (j == 2 and 0 in z) or (j == 0 and not omit.isdisjoint(z)):
                continue
            n += 1
            for i in z:
                rows[i].append(n)
    return invariants(n, rows), hom(n, rows, {})


def pref(a, b):
    return count(a) + count(mul(inv(a), b)) == len(a) + count(b)


def state(a, b, c, components, old, extra=0):
    assert len(orb(a, b)) == components and planar(a, b)
    assert plane(a, c) and plane(b, c)
    assert count(a) + count(b) + count(c) == len(a) + components + 1 - extra
    assert triangle(a, b, c) == old


def verify(a, b, c, rng, stats):
    n = len(a)
    j = packets(a, b)
    r = n - count(j)
    old = triangle(a, b, c)
    state(a, b, c, 1, old)
    p, q, u = a, b, c
    k = 1
    for z in cycles(j):
        for x in reversed(z[1:]):
            t = cyc(n, (z[0], x))
            p, q, u = (mul(t, w) for w in (p, q, u))
            k += 1
            state(p, q, u, k, old)
    assert (p, q, u) == tuple(mul(inv(j), w) for w in (a, b, c))
    assert pref(inv(j), u)
    assert count(packets(p, q)) == n
    assert k == r + 1

    before = p, q, u
    blocks = [(i,) for i in range(n)]
    while k > 1:
        m = len(p)
        comp = {i: min(z) for z in orb(p, q) for i in z}
        i = rng.choice([i for i in range(m) if comp[i] != comp[u[i]]])
        d = u[i]
        sites = [i0 for i0 in range(m) if i0 != d]
        t = cyc(m, (i, d))
        if cycle_names(c)[blocks[i][0]] != cycle_names(c)[blocks[d][0]]:
            stats["across original cycles"] += 1
        ps, qs = tuple(mul(cyc(m, (v[i], d)), v) for v in (p, q))
        assert all(w[i] == d for w in (ps, qs, u))
        state(ps, qs, u, k - 1, old, 1)
        p, q = tuple(keep(mul(v, t), sites) for v in (p, q))
        assert (p, q) == (keep(ps, sites), keep(qs, sites))
        u = keep(u, sites)
        k -= 1
        state(p, q, u, k, old)
        assert count(packets(p, q)) == m - 1
        if len(blocks[d]) > 1:
            stats["nested"] += 1
        blocks[i] += blocks[d]
        del blocks[d]
    assert len(p) == n - r
    for h, g in zip((p, q, u), before, strict=True):
        full = from_cycles([sum((blocks[i] for i in z), ()) for z in cycles(h)])
        assert pref(g, full)
        if g is before[2]:
            assert full == g
        else:
            assert count(g) - count(full) == r
    assert (a, b, c) == tuple(mul(j, v) for v in before)
    stats["inputs"] += 1
    stats["removed"] += r
    stats["nonzero torsion"] += int(bool(old[0][1]))
    stats["multiple"] += int(r > 1)


def main():
    rng = Random(53693)
    stats = Counter()
    verify(
        cyc(4, (0, 1), (2, 3)),
        cyc(4, (0, 2), (1, 3)),
        cyc(4, (0, 3), (1, 2)),
        rng,
        stats,
    )
    for n in range(2, 9):
        total = 0
        while total < 40:
            a, b, c = (tuple(rng.sample(range(n), n)) for _ in range(3))
            if count(a) + count(b) + count(c) != n + 2:
                continue
            if not all(plane(u, v) for u, v in combinations((a, b, c), 2)):
                continue
            j = packets(a, b)
            if count(j) + count(c) - n != len(orb(j, c)):
                continue
            verify(a, b, c, rng, stats)
            total += 1
    for n in (9, 16, 23):
        h = cyc(n, tuple(range(n)))
        verify(h, h, tuple(range(n)), rng, stats)
    print(dict(stats))
    assert min(stats.values()) > 0


if __name__ == "__main__":
    main()
