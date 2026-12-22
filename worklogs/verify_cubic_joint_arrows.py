"""Checks of compressed common orbits and active transition constraints."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import prod

from verify_residue_complements import inv, mul


def components(n, edges):
    x = list(range(n))
    for i, j in edges:
        a, b = sorted([x[i], x[j]])
        if a != b:
            x = [a if t == b else t for t in x]
    return tuple(x)


def joint(*gens):
    return components(len(gens[0]), ((i, j) for g in gens for i, j in enumerate(g)))


def shape(lengths):
    p = []
    for a in lengths:
        k = len(p)
        p.extend(k + (j + 1) % a for j in range(a))
    return tuple(p)


def triples(n):
    def rec(x, s):
        if not s:
            yield x
            return
        i = min(s)
        for j in s - {i}:
            for k in s - {i, j}:
                y = list(x)
                y[i], y[j], y[k] = j, k, i
                yield from rec(tuple(y), s - {i, j, k})

    return rec((0,) * n, set(range(n)))


def rank(rows, n):
    basis = {}
    for row in rows:
        a = [0] * n
        for i in row:
            a[i] = (a[i] + 1) % 3
        while any(a):
            j = next(i for i, x in enumerate(a) if x)
            if j not in basis:
                basis[j] = [(t * a[j]) % 3 for t in a]
                break
            a = [(t - a[j] * u) % 3 for t, u in zip(a, basis[j], strict=True)]
    return len(basis)


def check(k, v, x, y):
    n = len(k)
    t = mul(inv(x), y)
    assert mul(k, t) == mul(t, k)
    g = joint(x, t)
    r = joint(k, t)
    a = joint(k)
    assert len(set(g)) <= len(set(r)) - int(
        any(len({a[i] for i in range(n) if r[i] == j}) % 3 for j in set(r))
    )
    cols = [[i for i in range(n) if a[i] == j] for j in sorted(set(a))[1:]]
    assert (
        rank([[h[i] for i in c] for c in cols for h in [tuple(range(n)), x, inv(x)]], n)
        == n
    )
    if any(g.count(i) == 3 and x[i] != y[i] for i in set(g)):
        return False
    s = {i for i in range(n) if t[i] != i}
    w = {x[i] for i in s}
    u = s | w
    assert u == {i for i in range(n) if g.count(g[i]) > 3}
    h = Counter((g[i], g[k[i]]) for i in s)
    assert h == Counter((g[i], g[v[i]]) for i in w)
    q = Counter(g[i] for i in s)
    c = joint(t)
    a0 = Counter(c[i] for i in s)
    assert len(h) <= len(a0)
    val = lambda table: prod(j**j for j in table.values())
    ratio = Fraction(val(q), val(h))
    assert 1 <= ratio <= Fraction(val(q), val(a0))
    base = [(i, k[i]) for i in s]
    graph = base + [(i, v[i]) for i in w]
    old = components(n, graph)
    new = components(n, graph + [(i, x[i]) for i in u - s])
    for z in x, y:
        assert new == components(n, base + [(i, z[i]) for i in u])
    roots = sorted({old[i] for i in u})
    assert len(h) + len(roots) >= len(q)
    todo = list(roots)
    seen = set(todo)
    probability = Fraction(1)
    for i in todo:
        for b, d in graph:
            if i not in (b, d):
                continue
            j = b + d - i
            if j in seen:
                continue
            seen.add(j)
            todo.append(j)
            probability *= Fraction(h[g[b], g[d]], q[g[i]])
    assert seen == u and probability * ratio**4 >= 1
    return True


def check_pair(lengths):
    k = shape(lengths)
    a = joint(k)
    n = len(k)
    m = n // 3
    group = defaultdict(list)
    for x in triples(n):
        v = mul(x, k, inv(x))
        rows = [
            (a[i], a[x[i]], a[x[x[i]]]) for i in range(n) if i == min(i, x[i], x[x[i]])
        ]
        if rank(rows, n) == m and len(set(joint(k, v))) == 1:
            group[v].append(x)
    pairs = usable = 0
    for v, items in group.items():
        for x, y in combinations(items, 2):
            pairs += 1
            usable += check(k, v, x, y)
    return pairs, usable


def elimination():
    n = 9
    groups = defaultdict(list)
    for x in triples(n):
        groups[tuple(x[i] < x[x[i]] for i in range(n))].append(x)
    family = max(groups.values(), key=len)[:12]
    assert len(family) > 1
    rec = defaultdict(list)
    for x, y in combinations(family, 2):
        g = joint(x, y)
        z = tuple(i if g.count(i) > 3 else -1 for i in g)
        rec[z].append((x, y))
    entries = dict.fromkeys(rec, Fraction(1))
    key = lambda z: (z.count(-1) * (-1), len(set(z) - {-1}))
    for z in sorted(rec, key=key):
        u = {i for i, t in enumerate(z) if t >= 0}
        scale = prod(2 + (-2) ** (z.count(i) // 3) for i in set(z) - {-1})
        coeff = entries[z] / scale
        for r, pairs in rec.items():
            values = set()
            for x, y in pairs:
                if not all(z[i] == z[x[i]] == z[y[i]] for i in range(n)):
                    values.add(0)
                    continue
                g = joint(x, y)
                expected = prod(2 + (-2) ** (g.count(i) // 3) for i in set(g) if i in u)
                t = joint(x)
                selectors = sorted({t[i] for i in u})
                count = 0
                for a in product(range(3), repeat=len(selectors)):
                    f = dict(zip(selectors, a, strict=True))
                    if all(f[t[i]] == f[t[y[i]]] for i in u):
                        count += (-2) ** a.count(2)
                assert count == expected
                values.add(count)
            assert len(values) == 1
            hit = values.pop()
            if hit:
                assert r == z or key(r) > key(z)
                entries[r] -= coeff * hit
    assert not any(entries.values())
    return len(rec)


if __name__ == "__main__":
    print("colour checks", elimination())
    for lengths in [
        (1, 2, 3),
        (2, 2, 2),
        (1, 2, 3, 3),
        (1, 2, 2, 4),
        (2, 2, 2, 3),
        (1, 1, 3, 4),
    ]:
        print(lengths, *check_pair(lengths))
