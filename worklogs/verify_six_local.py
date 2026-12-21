"""Verify the two bounded local tables and the three global returns."""

from collections import Counter
from random import Random

from verify_positive_six_cycles import (
    components,
    coxeter,
    cycles,
    inv,
    mul,
    rotations,
    transitive,
    tree,
)


def blocks(*gens):
    todo = set(range(len(gens[0])))
    while todo:
        part = [todo.pop()]
        for i in part:
            for g in gens:
                if g[i] in todo:
                    part.append(g[i])
                    todo.remove(g[i])
        yield part


def verify(rows, rng):
    a, b, c, d = rows
    m = len(a)
    ac = cycles(mul(inv(c), a))
    bd = cycles(mul(inv(d), b))
    atree = tree(components(a, b, c), components(a, c, d), ac, rng)
    btree = tree(components(a, b, d), components(b, c, d), bd, rng)
    selected = atree + [rng.choice(orb) for orb in ac if set(orb).isdisjoint(atree)]
    ai, ci, di = map(inv, (a, c, d))
    r = []
    for i in range(m):
        o = 12 * i
        r.extend(
            [
                12 * a[i] + 6,
                o + 5,
                o + 4,
                o + 3,
                12 * c[i] + 8,
                12 * b[i] + 7,
                12 * ai[i],
                o + 11,
                o + 10,
                o + 9,
                12 * di[i] + 2,
                12 * ci[i] + 1,
            ]
        )
    wires = {}

    def splice(i, inverse):
        old = r[i]
        start = len(r)
        r[i] = start
        row = [5, 1, 4, 2, None, 3] if inverse else [1, None, 4, 5, 3, 2]
        r.extend(start + j if j is not None else old for j in row)
        wires[i] = (start, old, inverse)

    for i in selected:
        splice(12 * i, False)
        splice(12 * a[i] + 6, i not in atree)
    for i in btree:
        splice(12 * i + 5, False)
    r = tuple(r)
    n = len(r)
    assert n == 18 * m + 6 * len(btree)
    k = tuple(6 * (i // 6) + (i + 1) % 6 for i in range(n))
    q = mul(r, inv(k))
    tr = mul(inv(k), inv(k))
    j = mul(k, k, k)
    w = mul(r, r, j)
    assert mul(j, tr) == mul(tr, j) == k
    assert transitive(k, q) and rotations(k, q)[2] == 2
    assert mul(q, inv(k)) == mul(r, tr)
    assert mul(q, k, q, inv(k), inv(k)) == w
    assert set(map(len, cycles(r))) <= {1, 2, 4, 6, 8, 9, 10, 12}
    assert set(map(len, cycles(mul(r, tr)))) <= {1, 2, 4, 5, 6, 8}
    assert set(map(len, cycles(w))) <= {1, 2, 6, 8, 10, 18}
    for i, (start, target, inverse) in wires.items():
        offsets = [3, 5, 1, 4, 2, None] if inverse else [2, 1, None, 4, 5, 3]
        assert q[k[i]] == start
        assert list(q[start : start + 6]) == [
            target if z is None else z + start for z in offsets
        ]
    labels = {}
    exceptions = 0
    for h, limit in [(tr, 72), (j, 120)]:
        parts = list(blocks(r, h))
        index = {i: v for v, part in enumerate(parts) for i in part}
        counts = Counter(index[row[0]] for g in (r, h, mul(r, h)) for row in cycles(g))
        if h is tr:
            labels = index
        for v, part in enumerate(parts):
            assert len(part) <= limit
            if counts[v] != len(part) + 2:
                assert h is j and counts[v] == len(part) == 16
                exceptions += 1
                main = Counter(labels[i] for i in part).most_common(1)[0]
                assert main[1] == 14
                assert all(labels[i] == main[0] or r[i] == i for i in part)
    assert exceptions == len(selected) - len(atree)
    # Project to J-periodic vectors on the (R,J) orbits, using one bit per orbit.
    idx = {i: v for v, part in enumerate(blocks(r, j)) for i in part}
    span = {}
    for row in cycles(k):
        t = 0
        for i in row[:3]:
            t ^= 1 << idx[i]
        while t:
            pivot = t.bit_length()
            if pivot not in span:
                span[pivot] = t
                break
            t ^= span[pivot]
    assert len(span) == len(set(idx.values()))
    return n, exceptions, len(span)


def main():
    rows = coxeter(5)
    rows = tuple(rows[i] for i in (2, 3, 0, 1))
    rng = Random(635)
    values = Counter(verify(rows, rng) for _ in range(6))
    print("Size, nonplane local orbits and projected rank", dict(values))


if __name__ == "__main__":
    main()
