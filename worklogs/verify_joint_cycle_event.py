"""Cross-check single and simultaneous maxima directly by integer minors."""

from collections import Counter
from itertools import combinations, permutations, product
from math import factorial

from verify_residue_complements import cycles, inv
from verify_simultaneous_forest import comp, orbits, plane, rows
from verify_three_forests import bits, det


def connected(a, b):
    return len(set(orbits(a, b))) == 1 and plane(a, b)


def check(a, b, summary):
    n = len(a)
    if not connected(a, b):
        return
    summary["anchors"] += 1
    d = comp(inv(a), b)
    bank = (d, b, a)
    targets = [len(rows(e)) for e in bank]
    l = bits(rows(a)[1:] + rows(b)[1:] + rows(d), n)
    ell = abs(det(l))
    assert ell
    k = len(rows(a)) + len(rows(b)) - 2
    r = l[:k] + [[w[j] for j in inv(a)] for w in l[k:]]
    masses = [0] * 3
    for c in permutations(range(n)):
        rel = (c, comp(inv(a), c), comp(inv(b), c))
        allpass = all(connected(p, q) for p, q in [(a, c), (b, c), (rel[1], rel[2])])
        # Compute one cofactor of L-P_C R without using M.
        mass = abs(
            det(
                [
                    [w[i] - v[c[i]] for i in range(1, n)]
                    for w, v in zip(l[:-1], r[:-1], strict=True)
                ]
            )
        )
        counts = [len(rows(z)) for z in rel]
        if mass:
            assert all(h <= m for h, m in zip(counts, targets, strict=True))
        for j, z in enumerate(rel):
            if counts[j] != targets[j]:
                continue
            q = det(
                bits(
                    [row for u, p in enumerate(bank) if u != j for row in rows(p)[1:]]
                    + rows(z),
                    n,
                )
            )
            assert q * q == mass
            masses[j] += mass
            summary["single"] += 1
        if allpass:
            m = det(bits([w for z in rel for w in rows(z)[1:]] + [(1 << n) - 1], n))
            assert counts == targets and m * m == mass
            summary["joint"] += int(bool(mass))
        if counts == targets and mass:
            assert allpass
    for j, target in enumerate(targets):
        p, q = [z for s, z in enumerate(bank) if s != j]
        reduced = bits(rows(p) + rows(q)[1:], n)
        trees = sum(
            abs(det([[ys[t] for t in cut] for ys in reduced]))
            for cut in combinations(range(n), len(reduced))
        )
        assert masses[j] * factorial(target) == trees * factorial(n - 1)


def problem(m):
    n = 2 * m + 1
    z = list(range(0, n, 2)) + list(range(n - 2, 0, -2))
    x, y = [
        tuple(
            i + 1 if i % 2 == r and i + 1 < n else i - 1 if i % 2 != r and i > 0 else i
            for i in range(n)
        )
        for r in (0, 1)
    ]
    e = [dict(enumerate(t)) for t in (x, y)] + [{i: z[j - 1] for j, i in enumerate(z)}]
    u = tuple(e[2][i] for i in range(n))
    assert all(connected(p, q) for p, q in combinations((x, y, inv(u)), 2))
    assert connected(comp(x, y), comp(x, u))
    for i in list(range(1, n - 2, 2)) + [n - 1, n - 3]:
        assert len({p[i] for p in e}) == 3
        for p in e:
            if p[i] != i:
                p[next(j for j in p if p[j] == i)] = p[i]
            del p[i]
    assert len(e[0]) == m and all(i == p[i] for p in e[:2] for i in p)
    P = e[2]
    assert len(cycles(tuple(sorted(P).index(P[i]) for i in sorted(P)))) == 1
    if m <= 7:
        p = inv(tuple(sorted(P).index(P[i]) for i in sorted(P)))
        hits = Counter()
        for g in permutations(range(m)):
            if len(cycles(comp(p, g))) == 1:
                hits[len(cycles(g))] += 1
        assert hits[m] == 1 and sum(hits.values()) == factorial(m - 1)


if __name__ == "__main__":
    summary = Counter()
    for n in range(1, 5):
        for a, b in product(permutations(range(n)), repeat=2):
            check(a, b, summary)
    for m in range(3, 101):
        problem(m)
    print(dict(summary))
