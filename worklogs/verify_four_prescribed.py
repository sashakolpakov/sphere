"""Check the small support cases, then the forced three-cycles locally."""

from collections import Counter
from itertools import combinations, permutations


def mul(p, *more):
    if not more:
        return p
    q = mul(*more)
    return tuple(p[i] for i in q)


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def support(p):
    return {i for i, j in enumerate(p) if i != j}


def cycles(p):
    remaining = set(range(len(p)))
    while remaining:
        i = min(remaining)
        orbit = []
        while i in remaining:
            remaining.remove(i)
            orbit.append(i)
            i = p[i]
        yield orbit


def shapes(m, after=(0, 0)):
    # A cycle of length two or three with r marked sites is unique up to
    # rotation for each r. Ignore cycles entirely outside the support.
    if m == 0:
        yield ()
    for total in (2, 3):
        for marked in range(1, min(m, total) + 1):
            if (total, marked) >= after:
                for rest in shapes(m - marked, (total, marked)):
                    yield ((total, marked),) + rest


def layouts(m):
    for shape in shapes(m):
        n = sum(d for d, _ in shape)
        c = [None] * n
        lo, hi = 0, m
        for d, r in shape:
            cycle = list(range(lo, lo + r)) + list(range(hi, hi + d - r))
            for i, v in enumerate(cycle):
                c[cycle[i - 1]] = v
            lo += r
            hi += d - r
        assert sorted(c) == list(range(n))
        yield tuple(c)


def row_sum(c, v, rows):
    # Used only if the displayed v-images miss the prescribed set.
    vector = 0
    for i in rows:
        vector ^= (1 << c.index(i)) ^ (1 << i) ^ (1 << v[i])
    return vector


def forced_triples(c, p, v, common, other, stats):
    # Choose the solution fixing the second pair. This updates the solution
    # on the known sites of the conjugation and leaves v(CF) unchanged.
    if any(v[x] != x for x in other):
        v = {i: v[p[i]] for i in v}
    assert all(v[f] == f for f in other)
    assert {v[c[f]] for f in other} == common
    extra = common | {c.index(f) for f in other}
    extra -= set(v)
    # Complete only on I and C^-1 F. Images may involve previously unseen
    # names. Equality patterns are covered by the fresh placeholders.
    pool = set(range(len(c) + len(extra))) - set(v.values())
    survived = 0
    for values in permutations(sorted(pool), len(extra)):
        w = v | dict(zip(sorted(extra), values))
        # M(v i) = v C i on the known sites. Hence A(v i) = t(v C i).
        m = {w[i]: w[c[i]] for i in w if c[i] in w}
        constraints = {}
        for f in other:
            a = w[c[f]]
            g = c.index(f)
            assert {a, c[a]} == common
            assert g not in common | other
            assert m[w[g]] == f and m[f] == a
            assert len({w[g], f, w[a]}) == 3
            # The chain vg -> f -> va forces A(va) = vg. Since vg is then
            # in a triple, g is not prescribed and t(g) = vg.
            for site in (f, a, g):
                constraints[site] = w[site]
        for f in other:
            a = w[c[f]]
            g = c.index(f)
            constraints.setdefault(m[w[a]], w[g])
            if constraints[m[w[a]]] != w[g]:
                break
        else:
            if len(set(constraints.values())) != len(constraints):
                continue
            survived += 1
            assert {w[i] for i in common} == {c.index(f) for f in other}
            assert not row_sum(c, w, common | other)
    assert survived > 0
    stats["forced binary dependencies"] += survived


def verify(m, stats):
    for c in layouts(m):
        n = len(c)
        for raw in permutations(range(m)):
            p = raw + tuple(range(m, n))
            s = support(p)
            if len(s) != m:
                continue
            q = mul(c, p, inv(c), inv(p))
            t = support(q)
            # The prescribed subset on S must be a union of cycles of p.
            parts = [set(row) for row in cycles(p) if len(row) > 1]
            for length in range(len(parts) + 1):
                for chosen in combinations(parts, length):
                    j = set().union(*chosen)
                    if any(set(row) <= j for row in cycles(c)):
                        continue
                    if len(t) != len(s - j):
                        continue
                    for targets in permutations(sorted(s - j)):
                        v = dict(zip(sorted(t), targets))
                        if any(v[q[i]] != p[v[i]] for i in t):
                            continue
                        assert not j and m == 4
                        assert len(parts) == 2 and all(len(row) == 2 for row in parts)
                        common = s & {c[i] for i in s}
                        other = s - common
                        assert common in parts and other in parts
                        if {c[i] for i in other} == common:
                            assert not row_sum(c, v, t)
                            stats["first binary dependencies"] += 1
                            continue
                        assert {c[i] for i in common} == common
                        assert {c[i] for i in other}.isdisjoint(s)
                        if {v[i] for i in other} == common:
                            im = {v[c[i]] for i in other}
                            assert im == other
                            assert {v[i] for i in im} == common
                            stats["isolated coefficient pairs"] += 1
                        else:
                            forced_triples(c, p, v, common, other, stats)


if __name__ == "__main__":
    result = Counter()
    for width in (2, 3, 4):
        verify(width, result)
    assert len(result) == 3
    print(dict(result))
