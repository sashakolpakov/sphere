"""Check tree contraction, noncrossing recovery, and the local K4 inequality.

python3 -B worklogs/verify_face_edge_contractions.py
"""

from collections import Counter
from itertools import combinations, product

from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_six_crossing_equations import cycle_ids, rank
from verify_square_parallel_duals import decode, encode

stats = Counter()


class Forest:
    def __init__(self, n):
        self.ids = list(range(n))

    def add(self, i, j):
        x, y = self.ids[i], self.ids[j]
        if x == y:
            return False
        self.ids = [x if v == y else v for v in self.ids]
        return True


def count(p):
    return len(cycles(p))


def orbits(p, q):
    d = Forest(len(p))
    for s in (p, q):
        for i, j in enumerate(s):
            d.add(i, j)
    return d.ids


def swaps(p, sites):
    return tuple(p[i] if i in sites else i for i in range(len(p)))


def read_noncrossing(order, step):
    # Store blocks in contour order, then read the arrows from that order.
    labels = cycle_ids(step)
    seq = []
    for row in cycles(order):
        for a, b, c, d in combinations([labels[i] for i in row], 4):
            assert a != c or b != d or a == b
        for z in {labels[i] for i in row}:
            seq.append([i for i in row if labels[i] == z])
    return from_cycles(seq)


def local_test():
    # Six original links, each with its two half-selection bits.
    edges = [(i, 4 + k, j) for k, (i, j) in enumerate(combinations(range(4), 2))]
    for states in product(range(4), repeat=6):
        selected = []
        for (i, m, j), state in zip(edges, states, strict=True):
            if state & 1:
                selected.append((i, m))
            if state & 2:
                selected.append((j, m))
        tree = Forest(10)
        if not all(tree.add(i, j) for i, j in selected):
            continue
        h = tree.ids
        k = len(set(h[:4]))
        s = sum(t in (1, 2) for t in states)
        simple = {
            tuple(sorted((h[u], h[m])))
            for i, m, j in edges
            for u in (i, j)
            if h[u] != h[m]
        }
        e = len(simple) - len(set(h)) + 1
        assert len(selected) == 2 * (4 - k) + s
        assert 3 * (k - 1) <= s + 3 * e
        stats["local forests"] += 1


def restricted(p, live):
    ids = {x: j for j, x in enumerate(sorted(live))}
    return from_cycles(
        [[ids[i] for i in c if i in ids] for c in cycles(p) if live.intersection(c)]
    )


def check(a, d, c, flags=False):
    n = len(a)
    assert mul(c, c) == tuple(range(n)) and 2 * count(c) == n
    for x, y in combinations((a, d, c), 2):
        assert count(x) + count(y) + count(mul(x, inv(y))) == n + 2 * len(
            set(orbits(x, y))
        )
    u, w, packets = orbits(a, c), orbits(d, c), orbits(a, d)
    edges = [(i, j) for i, j in enumerate(c) if i < j]
    red = Forest(2 * n)
    selected = set()
    for i, j in edges:
        assert u[i] == u[j] and w[i] == w[j]
        if red.add(u[i], n + w[i]):
            selected.update([i, j])
    f = len(selected) // 2
    assert f + 1 == len(set(u)) + len(set(w))
    h = len(set(packets))
    p = tuple(a) + tuple(n + i for i in inv(d))
    r = tuple(c) + tuple(n + i for i in c)
    b = tuple((i + n) % (2 * n) for i in range(2 * n))
    orig = cycle_ids(p)
    old = Forest(count(p))
    keep = set()
    for i in sorted(selected):
        if old.add(orig[i], orig[i + n]):
            keep.update([i, i + n])
    m = 2 * f - len(keep) // 2
    if m:
        stats["nonzero m"] += 1
    gone = selected | {i + n for i in selected}
    live = set(range(2 * n)) - gone

    # The rank calculation here is independent of the cycle count identities.
    def bit(i):
        return 1 << orig[i]

    eq = [bit(i) ^ bit(i + n) for i in selected]
    eq.extend(
        bit(i) ^ bit(j) ^ bit(i + n) ^ bit(j + n) for i, j in edges if i not in selected
    )
    assert rank(eq) == count(p) - h
    bl = swaps(b, keep)
    k = mul(swaps(r, gone), bl)
    pp = mul(p, bl)
    rr, bb = swaps(r, live), swaps(b, live)
    q = mul(pp, rr)
    assert q == mul(p, r, k)
    assert len(set(orbits(pp, rr))) == 1 and len(set(orbits(pp, bb))) == h
    assert count(pp) + count(rr) + count(q) == 2 * n + 2
    assert count(pp) + count(bb) + count(mul(pp, bb)) == 2 * n + 2 * h
    assert count(mul(p, r)) - count(q) == 2 * f + m == 2 * n - count(k)
    # Reconstruct using only the two noncrossing records and live matchings.
    l0 = read_noncrossing(pp, bl)
    k0 = read_noncrossing(q, k)
    rf = mul(k0, l0)
    bf = list(l0)
    for i in keep:
        bf[rf[i]] = rf[l0[i]]
    assert mul(pp, l0) == p and mul(rr, rf) == r and mul(bb, tuple(bf)) == b
    lab = cycle_ids(pp)
    simple = {
        tuple(sorted((lab[i], lab[i + n])))
        for i in range(n)
        if i not in selected and lab[i] != lab[i + n]
    }
    e = len(simple) - count(pp) + h
    if live:
        pr, rs, bs = (restricted(t, live) for t in (pp, rr, bb))
        slots, loops, seeds, amount = encode(pr, rs, bs)
        assert decode(rs, slots, loops, seeds) == bs and amount <= e
    if flags:
        assert n == 12 * h and not m
        deg = Counter(w[i] for i, _ in edges)
        singles = sum(
            (i in selected) != (j in selected) for i, j in enumerate(d) if i < j
        )
        assert len(deg) == h + 1 and 6 * e >= singles
        assert e * (max(deg.values()) - 1) >= h
    stats["recoveries"] += 1


if __name__ == "__main__":
    local_test()
    # A nonforest with one discarded blue contact in each selected square.
    check((1, 0, 3, 2), (1, 2, 3, 0), (1, 0, 3, 2))
    assert stats["nonzero m"]
    # Explicit one- and two-packet black-flag permutations.
    a0 = (6, 9, 3, 10, 0, 7, 4, 11, 1, 8, 2, 5)
    d0 = (3, 6, 9, 0, 7, 10, 1, 4, 11, 2, 5, 8)
    check(a0, d0, (3, 5, 6, 0, 10, 1, 2, 8, 7, 11, 4, 9), True)
    check(
        a0 + (21, 15, 18, 19, 22, 12, 23, 13, 16, 17, 20, 14),
        d0 + tuple(j + 12 for j in d0),
        (
            10,
            13,
            4,
            6,
            2,
            17,
            3,
            21,
            15,
            19,
            0,
            12,
            11,
            1,
            20,
            8,
            23,
            5,
            22,
            9,
            14,
            7,
            18,
            16,
        ),
        True,
    )
    print(dict(stats))
