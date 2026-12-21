"""Support, exterior references and the prescribed-reference defect."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations

from verify_short_commutator import inv, mul, orbit, parts, read


def dot(v, w):
    return sum(a * b for a, b in zip(v, w, strict=True))


def det(a):
    if not a:
        return 1
    return sum(
        (-1) ** j * x * det([row[:j] + row[j + 1 :] for row in a[1:]])
        for j, x in enumerate(a[0])
        if x
    )


def pivots(rows):
    basis = {}
    for i, row in enumerate(rows):
        v = list(map(Fraction, row))
        for j, (_, old) in basis.items():
            if v[j]:
                v = [x - v[j] * y for x, y in zip(v, old, strict=True)]
        for j, x in enumerate(v):
            if x:
                basis[j] = i, [y / x for y in v]
                break
    return [i for i, _ in basis.values()]


def space(y, d):
    x = mul(y, d)
    basis = []
    for i in parts([x]):
        p = orbit(x, i)
        q = orbit(x, y[i])
        if min(q) <= i:
            continue
        v = tuple(int(j in p) - int(j in q) for j in range(len(y)))
        assert all(v[y[j]] == v[d[j]] == -v[j] for j in x)
        basis.append(v)
    return basis


def minor(a, b):
    return [[dot(v, w) for v in a] for w in b]


def coordinates(a, b, n):
    rows = minor(a, b)
    piv = pivots(rows)
    matrix = [rows[i] for i in piv] + [[v[i] for v in a] for i in range(n)]
    chosen = pivots(matrix)
    assert len(chosen) == len(a)
    return tuple(i - len(piv) for i in chosen[len(piv) :])


def check_fibre(y, z, d, spaces, fibre, good):
    e = fibre[0]
    n = len(y)
    records = set()
    probes = set()
    for b in fibre:
        positions = coordinates(spaces[d], spaces[b], n)
        m = mul(b, e)
        v_b = mul(inv(m), y, m)
        j = tuple(sorted(inv(m)[i] for i in positions))
        record = j, tuple(v_b[i] for i in j), None if j else b[0]
        assert record not in records
        records.add(record)
        if b in good:
            assert not positions
            assert b[0] not in probes
            probes.add(b[0])
        for c in fibre:
            change = mul(c, b)
            s = tuple(int(change[i] != i) for i in y)
            v = tuple(s[i] - s[y[i]] for i in y)
            assert all(v[i] == v[y[d[i]]] and v[i] == -v[y[i]] for i in y)
            assert all(dot(v, w) == 0 for w in spaces[b])
            if not any(v[i] for i in positions):
                assert not any(v)
                assert b == c or all(s)
            mc = mul(c, e)
            v_c = mul(inv(mc), y, mc)
            u = mul(inv(change), y, change, y)
            assert u == mul(m, v_c, v_b, inv(m)) == mul(b, z, change, inv(z), b)
            if j and all(v_b[i] == v_c[i] for i in j):
                assert b == c


def check_family(y, z, family, references):
    n = len(y)
    m = sum(i < y[i] for i in y)
    spaces = {b: space(y, b) for b in references}
    gram = [
        [
            det(minor(spaces[d], spaces[b])) if len(spaces[d]) == len(spaces[b]) else 0
            for b in family
        ]
        for d in family
    ]
    # Independently check the exterior coordinates in the ordinary basis.
    exterior = [
        [
            det([[v[i] for i in subs] for v in spaces[b]]) if len(spaces[b]) == r else 0
            for r in range(m + 1)
            for subs in combinations(range(n), r)
        ]
        for b in family
    ]
    assert gram == [[dot(v, w) for w in exterior] for v in exterior]
    rows = pivots(gram)
    assert len(rows) <= 2**m
    assert all(any(gram[r][i] for r in rows) for i in range(len(family)))
    collisions = 0
    for d in references:
        table = defaultdict(list)
        for b in family:
            table[read(y, d, b)].append(b)
        good = {
            b
            for b in family
            if len(pivots(minor(spaces[d], spaces[b]))) == len(spaces[d])
        }
        for fibre in table.values():
            collisions += len(fibre) > 1
            check_fibre(y, z, d, spaces, fibre, good)
    return collisions


def check(n):
    involutions = [b for b in permutations(range(n)) if b == inv(b)]
    cases = collisions = 0
    for z in permutations(range(n)):
        table = defaultdict(list)
        for b in involutions:
            y = mul(b, z, b, inv(z), b)
            table[y].append(b)
        for y, family in table.items():
            if len(family) < 2 or len(parts([y, z])) != 1:
                continue
            collisions += check_family(y, z, family, involutions)
            cases += 1
    print(f"n={n} charts={cases} nonsingleton fibres={collisions}")
    return cases


if __name__ == "__main__":
    assert sum(check(n) for n in range(3, 6))
