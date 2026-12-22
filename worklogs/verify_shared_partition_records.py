"""Checks of canonical colouring elimination and cube conditional counts."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod

from verify_residue_complements import inv, mul


def orbit_names(*gens):
    names = [-1] * len(gens[0])
    count = 0
    for i, value in enumerate(names):
        if value >= 0:
            continue
        todo = [i]
        names[i] = count
        for j in todo:
            for g in gens:
                if names[g[j]] < 0:
                    todo.append(g[j])
                    names[g[j]] = count
        count += 1
    pools = Counter(names)
    key = {i: j for j, i in enumerate((i for i in sorted(pools) if pools[i] > 1), 1)}
    return tuple(key.get(i, 0) for i in names)


def transport(x, u):
    return (x,) + tuple(tuple(x[j] for j in inv(g)) for g in u)


def record(u, v):
    x = orbit_names(*(mul(inv(g), h) for g, h in zip(u, v, strict=True)))
    r = transport(x, u)
    assert r == transport(x, v)
    return r


def shared(r, u, v):
    x = r[0]
    if transport(x, u) != r or transport(x, v) != r:
        return 0
    z = record(u, v)[0]
    sizes = Counter(z[i] for i, a in enumerate(x) if a)
    value = 0 if 0 in sizes else prod(2 + (-2) ** a for a in sizes.values())
    weights = (0, 1, 1, -2)
    total = 0
    for c in product(*[(1, 2, 3) if a else (0,) for a in x]):
        if transport(c, u) == transport(c, v):
            total += prod(weights[a] for a in c if a)
    assert value == total
    return value


def key(r):
    return sum(bool(a) for a in r[0]), max(r[0])


def eliminate(family):
    pairs = list(combinations(family, 2))
    records = defaultdict(list)
    for u, v in pairs:
        records[record(u, v)].append((u, v))
    entries = dict.fromkeys(pairs, 1)
    for r in sorted(records, key=key):
        values = {entries[key] for key in records[r]}
        assert len(values) == 1
        coeff = Fraction(values.pop(), shared(r, *records[r][0]))
        for s, block in records.items():
            hits = {shared(r, u, v) for u, v in block}
            assert len(hits) == 1
            if hit := hits.pop():
                assert s == r or key(s) > key(r)
                for pair in block:
                    entries[pair] -= coeff * hit
            else:
                assert s != r
        assert all(not shared(r, u, u) for u in family)
    assert not any(entries.values())
    return len(records)


def probability_bound(c, d, x, y, z, w, t):
    n = len(x)
    ci, di = inv(c), inv(d)
    left = [(x[i], y[ci[i]], z[i]) for i in range(n)]
    right = [(y[i], z[i], x[di[i]]) for i in range(n)]
    assert all(left[t[i]] == left[i] == right[w[i]] for i in range(n))
    h = Counter(left)
    q = Counter(x)
    assert h == Counter(right) and q == Counter(y) == Counter(z)
    size = lambda tab: prod(a**a for a in tab.values())
    ratio = Fraction(size(q), size(h))
    tc = Counter(orbit_names(t))
    del tc[0]
    b = h[(0, 0, 0)]
    assert ratio >= 1 and ratio <= Fraction(size(q), size(tc) * b**b)
    indices = [(n + d[i], n + ci[i], n + i) for i in range(n)] + [
        (c[i], i, di[i]) for i in range(n)
    ]
    triples = left + right
    todo = [0]
    coord = {0: 0}
    probability = Fraction(1, len(q))
    for j in todo:
        u = triples[j]
        probability *= Fraction(h[u], q[u[coord[j]]])
        for a, k in enumerate(indices[j]):
            b = (a + 2) % 3 if j < n else (a + 1) % 3
            assert indices[k][b] == j and u[a] == triples[k][b]
            if k not in coord:
                coord[k] = b
                todo.append(k)
    assert len(todo) == 2 * n
    assert probability * n * ratio**6 >= 1
    return tuple(sorted(h.items())), probability


def cubes(c):
    by = defaultdict(list)
    for w in permutations(range(len(c))):
        q = mul(w, c, w)
        d = mul(w, q)
        if set(orbit_names(c, d)) == {1}:
            by[d].append((w, q))
    total = 0
    for d, fam in by.items():
        if len(fam) < 2:
            continue
        lookup = defaultdict(dict)
        for u, v in combinations(fam, 2):
            t = mul(inv(u[0]), v[0])
            r = record(u, v)
            key, probability = probability_bound(c, d, *r, u[0], t)
            lookup[key][r] = probability
            total += 1
        assert all(sum(probs.values()) <= 1 for probs in lookup.values())
    return total


if __name__ == "__main__":
    count = eliminate(list(product(permutations(range(3)), repeat=2)))
    count += eliminate([(w, inv(w)) for w in permutations(range(4))])
    print(f"triangular elimination passed for {count} records")
    cases = [
        (1, 2, 3, 0),
        (1, 2, 0, 3),
        (1, 2, 3, 4, 0),
        (1, 2, 3, 4, 5, 6, 0),
        (6, 4, 5, 2, 3, 1, 0),
    ]
    print(f"conditional probabilities passed for {sum(map(cubes, cases))} comparisons")
