"""Asynchronous two-bank words, local face products and paired determinants."""

from itertools import pairwise
from random import Random

from verify_letter_choices import Symmetric, chart, valid
from verify_paired_activations import components, compose, cycles, det


def permutation(n, rows):
    p = [-1] * n
    for row in rows:
        for i, j in zip(row, row[1:] + row[:1]):
            p[i] = j
    assert sorted(p) == list(range(n))
    return p


def gradient(a, b, o, incoming, s, reverse, rng):
    n, m = len(o), len(a)
    rotation = permutation(
        2 * m,
        [
            [2 * j for j in x] + [2 * j + 1 for j in y[::-1]]
            for x, y in zip(o, incoming)
        ],
    )
    edges = [[2 * (s[i] if reverse else i), 2 * i + 1] for i in range(m)]
    flip = permutation(2 * m, edges)
    assert len(components(rotation, flip)) == 1
    faces = cycles(compose(rotation, flip))
    assert len(faces) == 2 + m - n
    group = Symmetric(4)
    g = [rng.randrange(24) for _ in range(n)]
    f = {}
    for face in faces:
        v = rng.randrange(24)
        for i in face:
            f[i] = v
    x, y = {}, {}
    for i in range(m):
        for side, r in ((0, a[i]), (1, b[i])):
            j = 2 * i + side
            corners = [f[j], f[rotation[j]]]
            if side:
                corners.reverse()
            values = [group(g[r], t) for t in corners]
            if bool(side) ^ reverse:
                values = [group.back[z] for z in values]
            x[j], y[j] = values
    for row in range(n):
        out = [2 * i for i in o[row]]
        ins = [2 * i + 1 for i in incoming[row]]
        for seq in (out, ins):
            for i, j in pairwise(seq):
                assert y[i] == x[j]
        if out and ins:
            assert group(x[out[0]], x[ins[0]]) == group(y[out[-1]], y[ins[-1]]) == 0
        else:
            seq = out or ins
            assert x[seq[0]] == y[seq[-1]]
    for pos, neg in edges:
        expected = group(g[a[pos // 2]], group.back[g[b[neg // 2]]])
        if reverse:
            assert (
                group(x[neg], x[pos]) == group(y[neg], y[pos]) == group.back[expected]
            )
        else:
            assert group(x[pos], x[neg]) == group(y[pos], y[neg]) == expected


def check(a, b, o, incoming, s, rng):
    n, m = len(o), len(a)
    assert len(cycles(s)) == n - 1
    for reverse in (False, True):
        gradient(a, b, o, incoming, s, reverse, rng)
    rows, pairs = [], []
    size = 2 * (m + n)
    for z in range(n):
        rows.append([2 * (m + z)] + [2 * i for i in o[z]])
        rows.append([2 * (m + z) + 1] + [2 * i + 1 for i in incoming[z][::-1]])
        if z == n - 1:
            pairs.extend([[size - 2], [size - 1]])
        else:
            pairs.append([2 * (m + z), 2 * (m + z) + 1])
    for block in cycles(s):
        pairs.append([i for j in block for i in (2 * j, 2 * j + 1)])
    r, p = permutation(size, rows), permutation(size, pairs)
    assert chart(r, p) == (1, 2)
    small = [
        [sum(int(a[i] == z) - int(b[i] == z) for i in block) for z in range(n - 1)]
        for block in cycles(s)
    ]
    literal = []
    for orbit in cycles(p):
        for i in orbit[1:]:
            row = [0] * size
            row[i] += 1
            row[r[p[i]]] += 1
            row[r[i]] -= 1
            row[p[i]] -= 1
            literal.append(row)
        k = len(orbit) // 2 if len(orbit) > 1 else int(orbit[0] == size - 2)
        row = [int(i in orbit) for i in range(size)]
        row[r[orbit[0]]] += k
        row[orbit[0]] -= k
        literal.append(row)
    assert abs(det(literal)) == det(small) ** 2
    if det(small) % 2:
        check_corner_products(a, b, o, incoming, s, r, p)


def check_corner_products(a, b, o, incoming, s, r, p):
    """Two independent C_q assignments, including noncommuting images."""
    n, m = len(o), len(a)
    q = len(cycles(s)[0])
    size = len(r)
    rotation = permutation(
        2 * m,
        [
            [2 * j for j in x] + [2 * j + 1 for j in y[::-1]]
            for x, y in zip(o, incoming)
        ],
    )
    maps = []
    for reverse in (False, True):
        flip = permutation(
            2 * m, [[2 * (s[i] if reverse else i), 2 * i + 1] for i in range(m)]
        )
        mapping = {}
        for j, face in enumerate(cycles(compose(rotation, flip))):
            for dart in face:
                mapping[dart] = (reverse, j)
        maps.append(mapping)

    walks = []
    for block in cycles(s):
        for side in (0, 1):
            seq = []
            for j in block:
                for i in (2 * j, 2 * j + 1):
                    seq.append(rotation[i] if i % 2 != side else i)
            for index, (i, j) in enumerate(zip(seq, seq[1:] + seq[:1])):
                assert maps[index % 2][i] == maps[index % 2][j]
            walks.append(seq)
    seen = set(walks[0])
    for _ in walks:
        for walk in walks:
            if seen.intersection(walk):
                seen.update(walk)
    assert seen == set(range(2 * m))
    assert all(sum(w.count(i) for w in walks) == 2 for i in seen)

    group = Symmetric(5)
    allowed = [j for j in range(120) if group.power(j, q) == 0]
    choices = [(0, 0)]
    if q in (3, 5):
        e, f = next(
            (i, j) for i in allowed for j in allowed if group(i, j) != group(j, i)
        )
        choices.extend([(e, 0), (0, f), (e, f)])
    for first, second in choices:
        g = [first] + [0] * (n - 1)
        k = [second] + [0] * (n - 1)
        root = 2 * o[-1][0]
        start = maps[0][root]
        face = {start: (0, 0)}
        for _ in range(2 * m):
            for i in range(2 * m):
                left, right = [d[i] for d in maps]
                z = a[i // 2] if i % 2 == 0 else b[i // 2]
                if left in face:
                    x, y = face[left]
                    new = group(g[z], x), group(y, group.back[k[z]])
                    assert face.setdefault(right, new) == new
                if right in face:
                    x, y = face[right]
                    new = group(group.back[g[z]], x), group(y, k[z])
                    assert face.setdefault(left, new) == new
        assert len(face) == 2 * (m - n + 2)
        corner = [group(face[maps[1][i]][0], face[maps[0][i]][1]) for i in range(2 * m)]
        values = [None] * size
        for i in range(2 * m):
            values[i] = corner[i] if i % 2 == 0 else group.back[corner[i]]
        for z in range(n):
            final = rotation[2 * o[z][-1]] if o[z] else 2 * incoming[z][-1] + 1
            initial = 2 * o[z][0] if o[z] else rotation[2 * incoming[z][0] + 1]
            values[2 * (m + z)] = corner[final]
            values[2 * (m + z) + 1] = group.back[corner[initial]]
        powers = [0] * size
        for block in cycles(p):
            powers[block[0]] = len(block) // 2
        powers[-2] = 1
        assert valid(group, r, p, values, powers)
        for i in range(m):
            assert group(values[2 * i], values[r[2 * i + 1]]) == group(
                g[a[i]], group.back[g[b[i]]]
            )
            assert group(values[2 * i + 1], values[r[2 * s[i]]]) == group(
                group.back[k[b[i]]], k[a[s[i]]]
            )


def build(q, depth):
    # The first word is (g_0 g_1^{-1})^q. Every extra symbol comes
    # with a redundant root-loop insertion on a two-letter pin.
    a = [0] * q
    b = [1] * q
    row = [list(range(q))]
    out = [list(range(q)), []]
    incoming = [[], list(range(q))]
    for j in range(2, 2 + depth):
        v = len(a)
        a.extend([j, j])
        b.extend([j - 1, j])
        out.append([v, v + 1])
        incoming[j - 1].append(v)
        incoming.append([v + 1])
        row.append([v, v + 1])
    return a, b, out, incoming, permutation(len(a), row)


def main():
    rng = Random(312)
    for q in range(1, 8):
        for depth in (1, 2, 4):
            check(*build(q, depth), rng)
    print(
        "Checked both gradient orientations, root insertion and literal determinants."
    )


if __name__ == "__main__":
    main()
