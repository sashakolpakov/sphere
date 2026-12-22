"""Check common return kernels, packet ranks and cutting at four parallel cycles."""

from collections import Counter
from itertools import combinations, permutations, product
from random import Random

from verify_all_parallel_classes import generated, restricted
from verify_forced_double_merges import BLOCK
from verify_residue_complements import cycles, inv, mul
from verify_two_hub_rotations import c, cyc, o, orbs, plane


def rank(rows):
    pivots = {}
    for row in rows:
        v = sum(1 << i for i in row)
        while v:
            key = v.bit_length()
            if key not in pivots:
                pivots[key] = v
                break
            v ^= pivots[key]
    return len(pivots)


def valid(*ps):
    n = len(ps[0])
    return (
        sum(map(c, ps)) == n + 2
        and all(o(p, q) == 1 and plane(p, q) for p, q in combinations(ps, 2))
        and rank(z for p in ps for z in cycles(p)) == n
    )


def check(stats, u, v, w):
    assert valid(u, v, w)
    stats["passes"] += 1
    n = len(w)
    x, y, d = mul(inv(u), w), mul(inv(v), w), mul(v, inv(u))
    rows = [z for p in (u, v, x, y) for z in cycles(p)]
    parts = orbs(d, w)
    assert n - rank(rows) == len(parts) - 1
    for part in parts:
        z = [int(j in part) - int(i in part) for i, j in enumerate(u)]
        assert all(not sum(z[i] for i in r) for r in rows)

    for t, r in product(cycles(u), cycles(v)):
        common = [i for i in t if i in r]
        if len(common) < 2:
            continue
        tests = [common, *combinations(common, 2)]
        for s in tests:
            stats["packets"] += 1
            h = cyc(n, s)
            p, q = mul(u, inv(h)), mul(v, inv(h))
            blocks = orbs(p, q)
            assert len(blocks) == len(s)
            assert all(len(set(s).intersection(z)) == 1 for z in blocks)
            a, b = restricted(x, s), restricted(y, s)
            beta = len(s) - c(a) - c(b) + o(a, b)
            assert beta == o(p, q, w) - 1
            if not beta:
                stats["forests"] += 1
            if c(a) == c(b) == 1:
                stats["four common cycles"] += 1
                for z in blocks:
                    assert all(w[i] in z for i in z)
                    assert valid(*(restricted(h, z) for h in (p, q, w)))


def glue(inputs):
    u, v, w = [], [], []
    marks = []
    for ps in inputs:
        a = len(u)
        marks.append(a)
        for p, t in zip(ps, (u, v, w), strict=True):
            t.extend(a + i for i in p)
    j = cyc(len(u), marks)
    u, v, w = mul(u, j), mul(v, j), tuple(w)
    for p in (u, v, mul(inv(u), w), mul(inv(v), w)):
        assert c(restricted(p, marks)) == 1
    return u, v, w


if __name__ == "__main__":
    stats = Counter()
    for n in range(1, 5):
        for ps in product(permutations(range(n)), repeat=3):
            if valid(*ps):
                check(stats, *ps)
    rng = Random(85427)
    for i in range(24):
        example = generated(11, rng)
        check(stats, *example)
        check(stats, *glue([BLOCK[1:], example, generated(1 + i % 5, rng)]))
    print(dict(stats))
