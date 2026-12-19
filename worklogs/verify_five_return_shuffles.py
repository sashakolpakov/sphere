"""Build the shuffle actions, check both rotations and recover after relabelling."""

from collections import Counter
from itertools import combinations
from math import comb
from random import Random

from verify_five_directed_returns import (
    inv,
    mul,
    orbits,
    parts,
    perm,
    plane,
    transitive,
)


def shuffles(d):
    # 0,...,d-1 are v, d,...,2d-1 are w, and the remaining labels are u.
    for positions in combinations(range(1, 2 * d - 1), d - 1):
        v = iter(range(1, d))
        w = iter(range(2 * d - 1, d, -1))
        yield (
            [0]
            + [next(v) if i in positions else next(w) for i in range(1, 2 * d - 1)]
            + [d]
        )


def action(seq):
    d = len(seq) // 2
    successor = perm(2 * d, seq)
    events = {}
    words = []

    def word(*ids):
        row = []
        for token in ids:
            assert token not in events
            row.append(len(events))
            events[token] = row[-1]
        words.append(row)

    for i in range(d):
        u, v, w = 2 * d + i, i, d + i
        word(("a", u), ("a", v), ("a", w))
        extra = [("p", 0)] if i == 0 else []
        word(("b", u), ("b", v), *extra, ("e", successor[w]))
        word(("c", u), ("e", successor[v]), ("c", w))
    blocks = []
    for t in range(3 * d):
        order = "abpe" if t == 0 else "abe" if t < d else "aec" if t < 2 * d else "abc"
        blocks.append([events[k, t] for k in order])
    n = 9 * d + 1
    assert len(events) == n
    return perm(n, *blocks), perm(n, *words)


def marked(words):
    # Solve the sum-one equations over F2, which also suffices for the readback.
    rows = {}
    for word in words:
        r = 1
        for x in word:
            r ^= 2 << x
        while r.bit_length() > 1:
            pivot = r.bit_length() - 2
            if pivot not in rows:
                rows[pivot] = r
                break
            r ^= rows[pivot]
        else:
            raise AssertionError("dependent binary row")
    values = 1
    for k in sorted(rows):
        if (rows[k] & values).bit_count() % 2:
            values |= 2 << k
    return {k for k in rows if values & (2 << k)}


def recover(m, j):
    right = mul(j, m, inv(j))
    assert plane(m, m) and plane(right, m) and transitive(right, m)
    label = orbits(m)
    words = [[label[i] for i in orbit] for orbit in parts(j)]
    u = marked(words)
    bundles = {x: [] for x in u}
    for row in words:
        (k,) = [i for i, x in enumerate(row) if x in u]
        bundles[row[k]].append(row[k + 1 :] + row[:k])

    successor = {}
    indices = {}
    first = None
    for rows in bundles.values():
        (v,) = [x for x, t in Counter(row[0] for row in rows).items() if t == 2]
        (w,) = [x for x, t in Counter(row[-1] for row in rows).items() if t == 2]
        indices[v] = w
        assert [v, w] in rows
        # Cancel the common u v prefix or the common w suffix.
        (b,) = [r for r in rows if r[-1] != w]
        (c,) = [r for r in rows if r[0] != v]
        assert c == [c[0], w] and b[0] == v
        successor[v] = c[0]
        successor[w] = b[-1]
        if len(b) == 3:
            assert first is None and b == [v, v, v]
            first = v
        else:
            assert len(b) == 2
    seq = []
    x = first
    while x not in seq:
        seq.append(x)
        x = successor[x]
    # The ordinary cancellations identify all these letters in one path.
    # At the omitted edge the equation is w=v^2, which kills their common value.
    assert (
        x == first and set(seq) == set(label.values()) - u and seq[-1] == indices[first]
    )
    vs = [x for x in seq if x in indices]
    names = {x: i for i, x in enumerate(vs + [indices[z] for z in vs])}
    return [names[x] for x in seq]


if __name__ == "__main__":
    rng = Random(247)
    for d in range(2, 8):
        examples = 0
        for seq in shuffles(d):
            m, j = action(seq)
            t = rng.sample(range(len(m)), len(m))
            back = inv(t)
            assert recover(mul(t, m, back), mul(t, j, back)) == seq
            examples += 1
        assert examples == comb(2 * d - 2, d - 1)
    print("Both rotations, path cancellations and anonymous shuffle readback passed.")
