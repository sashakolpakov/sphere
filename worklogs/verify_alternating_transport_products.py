"""Compare the alternating rows with the six returns of the mother."""

from itertools import permutations, product
from random import Random

from verify_cross_cycle_label_exchanges import reduced_group
from verify_four_nonfull_layers import first, orbits, raw_table
from verify_residue_complements import cycles, from_cycles, inv, length, mul
from verify_six_tree_batches import summary, switch


def many(seq):
    p = tuple(range(len(seq[0])))
    for a in seq:
        p = mul(a, p)
    return p


def connectivity(seq):
    s = {0}
    for _ in seq[0]:
        s |= {a[i] for i in s for a in seq}
    return len(s) == len(seq[0])


def triples(q, r=2):
    for seq in product(permutations(range(q)), repeat=r):
        t = seq + (inv(many(seq)),)
        if sum(map(length, t)) == 2 * q - 2 and connectivity(t):
            yield t


def action(a, b):
    k = len(a) - 1
    d = len(a[0])
    x = list(range(k))
    y = list(range(k, 2 * k))
    w = (
        [i for p in zip(x, y) for i in p]
        + [2 * k + i for i in reversed(x)]
        + [2 * k + i for i in reversed(y)]
    )
    p0 = switch(from_cycles([w]), [(j, j + 2 * k) for j in x + y])
    assert len(cycles(p0)) == 1
    p = tuple(d * j + s for j in p0 for s in range(d))

    def pairs(pos, seq):
        return [
            (d * j + s, d * (j + 2 * k) + v)
            for j, t in zip(pos, seq[:-1], strict=True)
            for s, v in enumerate(t)
        ]

    return p, pairs(x, a), pairs(y, b)


def comm(x, y):
    return many((x, y, inv(x), inv(y)))


def check_pair(a, b):
    d = len(a[0])
    e = tuple(range(d))
    for t in (a, b):
        assert many(t) == e and connectivity(t) and sum(map(length, t)) == 2 * d - 2
    mix = many([x for pair in zip(a, b, strict=True) for x in pair])
    if len(a) == 3:
        assert (mix == e) == (comm(inv(a[1]), b[0]) == comm(a[2], inv(b[2])))
    rows = []
    for cycle in cycles(mix):
        i = cycle[0]
        w = []
        for s in cycle:
            assert i == s
            for k, l in zip(a, b, strict=True):
                i = k[i]
                j = l[i]
                if i:
                    w.append(-i)
                if j:
                    w.append(j)
                i = j
        assert i == cycle[0]
        rows.append(tuple(w))
    ans = summary(d - 1, rows)
    assert ans[0] >= length(mix)
    p, r, t = action(a, b)
    for u in (r, t):
        n, _, gap = orbits(p, u)
        assert (n, gap) == (1, 0)
    assert first(p, r, t) == ans == raw_table(p, r, t)
    return reduced_group(d - 1, rows)[0]


def main():
    for a, b in [
        (((0, 2, 1), (1, 0, 2), (2, 0, 1)), ((0, 2, 1), (1, 2, 0), (1, 0, 2))),
        (
            ((0, 1, 3, 2), (1, 2, 0, 3), (3, 0, 1, 2)),
            ((0, 2, 1, 3), (3, 0, 2, 1), (2, 3, 1, 0)),
        ),
    ]:
        assert not check_pair(a, b)
    rng = Random(492)
    for d, k in [(2, 1), (3, 2), (4, 2), (3, 3), (4, 3)]:
        vals = list(triples(d, k))
        for _ in range(12):
            check_pair(rng.choice(vals), rng.choice(vals))
    print("Alternating products, commutators, group rows and six-return checks passed.")


if __name__ == "__main__":
    main()
