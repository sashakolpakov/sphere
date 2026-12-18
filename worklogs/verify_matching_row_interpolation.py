"""Check geodesic completion, word selection and ordered matching chains."""

from random import Random

from verify_matching_word_insertions import (
    comm,
    count,
    cut,
    cycles,
    direct,
    group,
    inverse,
    perm,
    positive_group,
    predicted,
    product,
)


def partition(*args):
    a = list(range(len(args[0])))
    for x in args:
        for i, j in enumerate(x):
            r, s = a[i], a[j]
            if r != s:
                a = [r if k == s else k for k in a]
    return a


def complete(t, v, lam):
    c = comm(t, v)
    vi = inverse(v)
    tv = product(v, inverse(t))
    r = {}
    for block in cycles(c):
        order = [(j, z) for j in block for z in (0, 1)]

        def visit(seq):
            for h, (i, z) in enumerate(seq):
                if z == 0 and vi[i] in lam:
                    j = tv[lam[vi[i]]]
                    assert (j, 1) in seq
                    r[i] = j
                    y = seq[h + 1 :] + seq[:h]
                    k = y.index((j, 1))
                    visit(y[:k])
                    visit(y[k + 1 :])
                    return
            assert len(seq) % 2 == 0
            for i in range(0, len(seq), 2):
                (a, x), (b, y) = seq[i : i + 2]
                assert x != y
                if x:
                    b, a = a, b
                r[a] = b

        visit(order)
    u = product(v, product(t, vi))
    w = product(u, tuple(r[i] for i in range(len(t))))
    a = product(vi, product(w, v))
    assert all(a[i] == j for i, j in lam.items())
    return w


def verify(b, tr, w, rng):
    n = len(tr)
    t, v, words = cut(b, tr)
    u = product(v, product(t, inverse(v)))
    c = comm(t, v)
    d = product(inverse(t), w)
    p = product(inverse(w), u)
    assert count(d) + count(p) == len(t) + count(c)
    left = partition(t, d)
    right = partition(w, p)
    assert count(w) == len(set(left)) + len(set(right)) - 1 + n

    def kill(cs):
        g = group(n, [[x for j in block for x in words[j]] for block in cs])
        assert not g.countGenerators()

    rows = list(cycles(w))
    kill(rows)
    rng.shuffle(rows)
    # Reserve one spanning tree, then retain only the cotree words.
    component = list(range(2 * len(t)))
    keep = []
    for block in rows:
        i = block[0]
        a = component[left[i]]
        z = component[len(t) + right[i]]
        if a == z:
            keep.append(block)
        else:
            component = [a if h == z else h for h in component]
    assert len(keep) == n
    kill(keep)
    vi = inverse(v)
    ids = {vi[x]: i for i, x in enumerate(x for row in keep for x in row)}
    lists = {i: [j] for i, j in ids.items()}
    lam = perm([[ids[vi[x]] for x in row] for row in keep])
    tt, vv = direct(t, v, lists, lam)
    done = comm(tt, vv)
    assert count(done) == len(tt) + 2 - 2 * count(tt)
    assert done == predicted(t, v, lists, lam)
    assert not positive_group(tt, vv).countGenerators()


def main():
    rng = Random(126)
    for n in range(1, 11):
        b = tuple(range(n, 2 * n)) + tuple(range(n))
        tr = list(range(n))
        t, v, words = cut(b, tr)
        slots = [4 * n + 1] + [20 * n + 2 * b[i] for i in range(n - 1)]
        assert [words[i] for i in slots] == [[1]] + [
            [i + 2, -i - 1] for i in range(n - 1)
        ]

        w = complete(t, v, {i: i for i in slots})
        verify(b, tr, w, rng)
    # A second interpolation with non-singleton words for the three crossings.
    b = (3, 4, 5, 0, 1, 2)
    tr = [0, 1, 2]
    t, _, _ = cut(b, tr)
    blocks = [
        [0, 30, 80, 75, 67, 55, 47, 46],
        [6, 19, 24, 74, 81, 54, 108, 49, 41, 40],
        [8, 44, 10, 23, 28, 78, 50, 9, 29, 64, 52, 11, 31, 66, 68, 56, 109, 51, 43, 42],
        [12, 22, 20],
        [15, 57],
        [21, 26, 76, 53, 45],
        [38, 39],
        [58, 110, 83, 70],
        [87, 107],
        [90, 91],
    ]
    used = {x for row in blocks for x in row}
    d = perm(blocks + [[x] for x in range(len(t)) if x not in used])
    verify(b, tr, product(t, d), rng)
    print("Verified crossing chains, full interval completions and cotree selections.")


if __name__ == "__main__":
    main()
