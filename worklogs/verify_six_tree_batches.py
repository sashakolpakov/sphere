"""Test the six monotone runs and four-run decoder on permutation charts."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_batched_rotation_faces import UnionFind, cyclic_reduce, invert_word
from verify_cross_cycle_label_exchanges import owners, reduced_group, s3_homs, smith
from verify_one_cheap_chord_order import relative_words
from verify_residue_complements import clock, cycles, inv, mul


def switch(p, *arms):
    out = list(p)
    for arm in arms:
        for i, j in arm:
            out[i], out[j] = out[j], out[i]
    return tuple(out)


def cc(p):
    return len(cycles(p))


def transitive(p, q):
    u = UnionFind(len(p))
    return sum(u.join(i, a) for t in (p, q) for i, a in enumerate(t)) == len(p) - 1


def compatible(p, q):
    return cc(p) + cc(q) + cc(mul(inv(p), q)) == len(p) + 2 and transitive(p, q)


def add_before(p, targets):
    q = list(p)
    for i in targets:
        j = q.index(i)
        q[j] = len(q)
        q.append(i)
    return tuple(q)


def trace(p, n):
    return tuple(from_row(p, i, n) for i in range(n))


def from_row(p, i, n):
    j = p[i]
    while j >= n:
        j = p[j]
    return j


def tree(p, pairs, rng):
    own = owners(cycles(p))
    uf = UnionFind(cc(p))
    yes, no = [], []
    for i, j in rng.sample(pairs, len(pairs)):
        edge = (i, j) if rng.randrange(2) else (j, i)
        (yes if uf.join(own[i], own[j]) else no).append(edge)
    assert len(yes) == cc(p) - 1
    return yes, no


def construct(x, z, a, rng):
    n = len(a)
    m = n // 2
    assert all(compatible(*pair) for pair in combinations((x, z, a), 2))
    assert cc(x) + cc(z) == m + 2
    assert transitive(mul(x, a), mul(z, a))
    red = cycles(a)
    assert all(len(e) == 2 for e in red)

    # The middle batches. Some targets can be previously inserted sites.
    p = x
    blue = []
    for c in cycles(mul(inv(x), z)):
        start = rng.randrange(len(c))
        c = c[start:] + c[:start]
        for b in reversed(c[1:]):
            q = switch(p, blue)
            blue.append((len(p), len(p) + 1))
            p = add_before(p, (q[c[0]], q[b]))
    assert len(blue) == m
    assert trace(p, n) == x and trace(switch(p, blue), n) == z
    b2, b3 = tree(p, blue, rng)
    f = switch(p, red)
    q = switch(f, blue)
    assert all(f[i] == q[i] for i in range(n))
    assert cc(f) == cc(z) and cc(q) == cc(x)
    assert transitive(f, q)

    # The initial blue tree. Preserve the relative insertion order of
    # the two new sites when marked endpoints are consecutive.
    marks = {i for i, _ in tree(x, red, rng)[0]}
    targets = []
    for i in range(len(f)):
        targets.extend([f[i]] * ((i in marks) + (f[i] in marks)))
    p = add_before(p, targets)
    f1 = switch(p, red)
    b1 = [(inv(f1)[i], f1[i]) for i in marks]
    assert all(min(e) >= len(f) for e in b1)
    assert cc(switch(p, b1)) == 1
    assert transitive(switch(p, b1, red), switch(p, blue, red))

    # Fresh final pairs. Each step uses the same two targets at both ends.
    a3 = []
    while cc(q := switch(p, blue, red, a3)) > 1:
        f = switch(p, b1, red, a3)
        assert transitive(f, q)
        qv = owners(cycles(q))
        pair = next((i, f[i]) for i in qv if qv[i] != qv[f[i]])
        a3.append((len(p), len(p) + 1))
        p = add_before(p, pair)
    a1, a2 = tree(z, red, rng)
    assert len(p) == 4 * (m + cc(x) - 1)
    assert trace(p, n) == x and trace(switch(p, b2, b3), n) == z
    assert all(cc(t) == 1 for t in (switch(p, b1), switch(p, blue, red, a3)))
    return switch(p, b1), (b1, b2, b3, a1, a2, a3)


def summary(gens, words):
    mat = []
    for w in words:
        row = [0] * gens
        for i in w:
            row[abs(i) - 1] += 1 if i > 0 else -1
        mat.append(row)
    diag = smith(mat)
    active, reduced = reduced_group(gens, words)
    return gens - len(diag), tuple(d for d in diag if d > 1), s3_homs(active, reduced)


def verify(x, z, a, rng):
    n = len(a)
    p, arms = construct(x, z, a, rng)
    for batch in arms:
        rng.shuffle(batch)
    b1, b2, b3, a1, a2, a3 = arms
    assert sorted(i for batch in arms for pair in batch for i in pair) == list(
        range(len(p))
    )
    assert [len(b) for b in arms] == [
        cc(x) - 1,
        cc(x) - 1,
        cc(z) - 1,
        cc(z) - 1,
        cc(x) - 1,
        cc(x) - 1,
    ]
    blue = b1 + b2 + b3
    red = a1 + a2 + a3
    g = len(red)
    first = rng.sample(red, g) + rng.sample(blue, g)
    second = blue + red
    for runs in ((first[:g], first[g:]), arms):
        cur = p
        for j, batch in enumerate(runs):
            for e in batch:
                new = switch(cur, [e])
                assert cc(new) == cc(cur) + (-1) ** j
                cur = new

    # Actual signed relative words on all symbols, both arms.
    labels = {}
    for j, (u, v) in enumerate(second, 1):
        labels[u], labels[v] = j, -j
    actual = relative_words(p, first, labels) + relative_words(p, second, labels)
    r = switch(p, b1)
    v = switch(r, b2, b3)
    assert trace(r, n) == x and trace(v, n) == z
    assert switch(tuple(range(n)), a1, a2) == a

    # Symbolic noncommuting discrepancy on each site, before reducing
    # by any of the old matching relations. Check both sides of each pair.
    ho, go = owners(cycles(r)), owners(cycles(v))
    h = {i: (j,) if j else () for i, j in ho.items()}
    k = {i: ((cc(x) - 1 + j,) if j else ()) + h[i] for i, j in go.items()}
    words = [k[i] + invert_word(k[j]) for i, j in cycles(a)]
    for sub in ([], a1, a1 + a2):
        curr = switch(v, sub)
        rev = switch(tuple(range(len(v))), sub)
        for i in range(len(v)):
            label = invert_word(h[i]) + h[v[i]]
            assert not cyclic_reduce(
                k[i] + label + invert_word(k[curr[i]]) + k[rev[i]] + invert_word(k[i])
            )
    expected = summary(n // 2, words)
    assert summary(2 * g, actual) == expected
    return expected


def examples(rng):
    # Long run of neighbouring marks, empty batches, and their reversals.
    for m in (1, 2, 4, 7, 12):
        r = tuple(range(2 * m))
        a = tuple(i ^ 1 for i in r)
        z = switch(r, [(2 * i + 1, 2 * i + 2) for i in range(m - 1)])
        yield clock(len(r)), z, a
        yield z, clock(len(r)), a
    # Fixed matching and randomly generated compatible balanced rotations.
    for m in (2, 3, 4, 5):
        r = tuple(range(2 * m))
        a = tuple(i ^ 1 for i in r)
        for _ in range(12):
            while True:
                x = tuple(rng.sample(r, len(r)))
                z = tuple(rng.sample(r, len(r)))
                if (
                    cc(x) + cc(z) == m + 2
                    and all(compatible(*pair) for pair in combinations((x, z, a), 2))
                    and transitive(mul(x, a), mul(z, a))
                ):
                    yield x, z, a
                    break


def verify_four():
    """Both mixed runs have both colours, with b = 1, 2, 4."""
    tests = (
        (
            (9, 3, 15, 5, 10, 12, 14, 0, 13, 11, 4, 7, 1, 2, 6, 8),
            [[7, 4], [1, 5], [3, 6], [0, 2]],
            1,
        ),
        (
            (18, 13, 12, 11, 10, 7, 16, 0, 14, 15, 17, 9, 2, 3, 19, 1, 6, 4, 5, 8),
            [[7, 8, 5], [9, 2], [6, 4], [0, 1, 3]],
            2,
        ),
        (
            (
                15,
                16,
                11,
                1,
                25,
                2,
                17,
                27,
                24,
                21,
                18,
                20,
                26,
                7,
                23,
                13,
                3,
                14,
                10,
                6,
                5,
                19,
                4,
                9,
                8,
                22,
                12,
                0,
            ),
            [[12, 11, 7, 9, 10], [2, 8], [3, 13], [6, 5, 4, 0, 1]],
            4,
        ),
    )
    for mid, groups, b in tests:
        g = len(mid) // 4
        pairs = [(2 * i, 2 * i + 1) for i in range(2 * g)]
        p = switch(mid, pairs[:g])
        labels = {i: (i // 2 + 1) * (1 - 2 * (i % 2)) for i in range(4 * g)}
        rays = [[pairs[i] for i in part] for part in groups]
        order = [edge for batch in rays for edge in batch]
        words = relative_words(p, pairs, labels) + relative_words(p, order, labels)
        assert not reduced_group(2 * g, words)[0]
        cur = p
        assert cc(cur) == 1
        for j, rays_j in enumerate(rays):
            for e in rays_j:
                new = switch(cur, [e])
                assert cc(new) == cc(cur) + (-1) ** j
                cur = new
        assert cc(cur) == 1
        b1, mixed1, mixed2, _ = rays
        x = switch(p, b1, [e for e in mixed1 if e[0] < 2 * g])
        b2 = [e for e in mixed1 if e[0] >= 2 * g]
        a2 = [e for e in mixed2 if e[0] < 2 * g]
        b3 = [e for e in mixed2 if e[0] >= 2 * g]
        assert len(a2) == len(b2)
        assert cc(switch(x, b2)) == cc(switch(x, a2)) == b
        assert cc(switch(x, a2, b2)) == b + len(b2)
        assert cc(switch(x, b2, b3)) == b + len(b3)


def main():
    verify_four()
    rng = Random(32982)
    counts = Counter()
    for x, z, a in examples(rng):
        for _ in range(2):
            counts[verify(x, z, a, rng)] += 1
    print("Six-run constructions by (free rank, Smith factors, S3 maps)", counts)


if __name__ == "__main__":
    main()
