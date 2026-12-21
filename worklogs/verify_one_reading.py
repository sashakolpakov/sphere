"""Test one mixed-square reading on arbitrary references in the matching chart."""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import comb, prod

from verify_short_commutator import commutes, inv, mul, orbit, parts, read


def supp(p):
    return {i for i, j in enumerate(p) if i != j}


def defect(y, m):
    return mul(inv(m), y, m, y)


def paired_record(y, z, x, anchor, fibre, cycles):

    c = Counter(map(len, cycles))
    t = Counter(
        len(o) for o in cycles if y[o[0]] not in o and o[0] < min(orbit(x, y[o[0]]))
    )
    choices = prod(
        comb(c[j], 2 * n) * prod(range(1, 2 * n, 2)) * j**n for j, n in t.items()
    )
    assert 0 < len(fibre) <= choices
    records = set()
    for b in fibre:
        m = mul(b, anchor)
        v = mul(inv(m), y, m)
        assert mul(v, x, v) == inv(x)
        assert v == mul(anchor, z, m, inv(z), anchor, y)
        record = []
        for o in cycles:
            if v[o[0]] in o:
                continue
            target = orbit(x, v[o[0]])
            if min(target) < o[0]:
                continue
            record.append((o[0], v[o[0]]))
            for k, i in enumerate(o):
                assert v[i] == target[-k] and v[target[-k]] == i
        assert len(record) == sum(t.values())
        records.add(tuple(record))
    assert len(records) == len(fibre)


def verify(y, z, d, family):
    n = len(z)
    x = mul(y, d)
    cycles = [orbit(x, i) for i in parts([x])]
    remainder = [o for o in cycles if y[o[0]] not in o]
    assert len(remainder) % 2 == 0
    table = defaultdict(list)
    for b in family:
        table[read(y, d, b)].append(b)
    collisions = 0
    for fibre in table.values():
        images = {tuple(b[o[0]] for o in remainder) + (b[0],) for b in fibre}
        assert len(images) == len(fibre)
        if remainder:
            paired_record(y, z, x, fibre[0], fibre, cycles)
            images = {tuple(b[o[0]] for o in remainder) for b in fibre}
            assert len(images) == len(fibre)
            continue
        assert len(fibre) <= min(map(len, cycles))
        collisions += len(fibre) > 1
        for j in range(n):
            assert len({b[j] for b in fibre}) == len(fibre)
        anchor = fibre[0]
        changes = [mul(b, anchor) for b in fibre]
        rotations = [defect(y, m) for m in changes]
        for o in cycles:
            starts = [u[o[0]] for u in rotations]
            assert len(set(starts)) == len(starts)
            for u in rotations:
                k = o.index(u[o[0]])
                assert [u[i] for i in o] == o[k:] + o[:k]
        for a, b in product(changes, repeat=2):
            assert commutes(a, b)
            m = mul(a, inv(b))
            assert commutes(x, m)
            assert supp(m) == (set(range(n)) if a != b else set())
            u = defect(y, m)
            assert u == mul(b, defect(y, a), inv(defect(y, b)), inv(b))
            actual = mul(b, anchor)
            assert u == mul(actual, z, m, inv(z), actual)
    return collisions


def check(n):
    invs = [p for p in permutations(range(n)) if inv(p) == p]
    cases = collisions = 0
    for z in permutations(range(n)):
        families = defaultdict(list)
        for b in invs:
            families[mul(b, z, b, inv(z), b)].append(b)
        for y, family in families.items():
            if len(family) < 2 or len(parts([y, z])) != 1:
                continue
            for d in invs:
                collisions += verify(y, z, d, family)
                cases += 1
    print(f"n={n} references={cases} non-singleton path fibres={collisions}")


if __name__ == "__main__":
    for n in range(3, 6):
        check(n)
