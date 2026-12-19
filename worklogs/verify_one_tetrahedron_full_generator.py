"""Verify the local a,t substitution and recover unmarked inputs after joining."""

from collections import Counter
from random import Random

from verify_doubled_triangle_mother import inv, mul, orbits
from verify_sparse_quartic_return_family import shifted_host, substituted

A = (4, 6, 8, 7, -1, 9, 1, 10, 2, 5, 3)
T = (1, 2, 3, -2, 5, 6, 7, 8, 9, 10, -1)


def traces(a, t):
    n = len(a)
    back = [None] * n
    for i, j in enumerate(t):
        if j >= 0:
            back[j] = i
    start = [i for i in range(n) if back[i] is None]
    for k, i in enumerate(start):
        back[i] = -1 - k
    (head,) = set(range(n)) - set(a)
    moves = (t, a, back, a, t)
    entries = [
        (0, start[0]),
        (0, start[1]),
        (1, start[0]),
        (1, start[1]),
        (3, t.index(-1)),
        (3, t.index(-2)),
        (2, head),
        (4, head),
    ]
    result = []
    seen = set()

    def walk(step, i):
        word = []
        while (step, i) not in seen:
            seen.add((step, i))
            if moves[step] is a and i != 0:
                word.append(i)
            i = moves[step][i]
            if i < 0:
                return (step, i), word
            step = (step + 1) % 5
        return None, word

    for ph, j in entries:
        end, _ = walk(ph, j)
        assert end is not None
        result.append(end)
    inner = {}
    for i in range(n):
        if (0, i) not in seen:
            end, word = walk(0, i)
            assert end is None
            inner[i] = word
    assert len(seen) == 5 * n
    return result, inner


def local():
    old, _ = traces((1, -1), (-1, -2))
    new, inside = traces(A, T)
    assert (
        old
        == new
        == [(0, -1), (0, -2), (2, -2), (1, -1), (4, -2), (3, -1), (2, -1), (4, -1)]
    )
    assert inside == {2: [3, 6], 5: [6], 6: [7, 9], 7: [8, 1], 9: [10, 2]}
    eqs = list(inside.values()) + [[1, 6], [2, 8], [5, 9], [3, 7, 10]]
    assert all(A[i] == j for row in eqs[5:] for i, j in zip(row, row[1:] + row[:1]))
    for i in (6, 1, 3, 8, 2, 10, 7, 9, 5):
        assert [i] in eqs
        eqs = [[j for j in w if j != i] for w in eqs]
    assert not any(eqs)


def insert(a, t, x):
    y = a[x]
    n = len(a)
    label = [x, n, n + 1, n + 2, y, *range(n + 3, n + 9)]
    outs = (t[x], t[y])
    for i, j in enumerate(A):
        if j != -1:
            a[label[i]] = label[j]
    for i, j in enumerate(T):
        t[label[i]] = label[j] if j >= 0 else outs[-1 - j]


def tree(a, t, first, rng):
    components = list(orbits(t))
    name = {i: j for j, c in enumerate(components) for i in c}
    edges = set()
    order = list(range(len(a)))
    rng.shuffle(order)
    for i in first + order:
        left, right = name[i], name[a[i]]
        if left != right:
            edges.add(i)
            name = {j: left if k == right else k for j, k in name.items()}
    assert len(edges) == len(components) - 1 and set(first) <= edges

    starts = list(edges - {a[i] for i in edges})
    rng.shuffle(starts)
    for i in starts:
        while i in edges:
            yield i
            edges.remove(i)
            i = a[i]
    assert not edges


def recover(a, t):
    while True:
        marks = {i for i in a if a[i] != i and a[a[a[i]]] == i}
        if not marks:
            return a, t
        b = {j: i for i, j in t.items()}
        found = []
        for v in marks:
            if t[t[t[v]]] == a[v] and b[b[b[v]]] not in marks:
                found.append(v)
        assert found
        v = min(found)

        def preceding(end, n, b=b):
            l = [end]
            for _ in range(n - 1):
                l.append(b[l[-1]])
            return l[::-1]

        labels = preceding(a[a[v]], 4) + preceding(a[v], 7)
        assert len(set(labels)) == 11 and labels[7] == v
        assert all(a[labels[i]] == labels[j] for i, j in enumerate(A) if j >= 0)
        x, y = labels[0], labels[4]
        t[x], t[y] = t[labels[10]], t[labels[3]]
        for j in set(labels) - {x, y}:
            del t[j], a[j]
        assert sorted(t) == sorted(t.values()) == sorted(a.values())


def check(orig_a, orig_t, first, rng, N=None):
    a, t = (dict(enumerate(p)) for p in (orig_a, orig_t))
    seq = list(tree(orig_a, orig_t, first, rng))
    for i in seq:
        insert(a, t, i)
    n = len(a)
    assert len(list(orbits(t))) == 1
    a, t = (tuple(map(p.get, range(n))) for p in (a, t))
    w = mul(t, a, inv(t), a, t)
    assert sum(x == y for x, y in enumerate(w)) >= 4 * len(seq)

    if N is not None:
        assert n == 306 * N - 9
        assert Counter(map(len, orbits(a))) == {2: 114 * N - 3, 3: 18 * N - 1, 4: 6 * N}
        order = next(orbits(t))
        pos = {x: i for i, x in enumerate(order)}
        for p in range(2, n):
            if n % p == 0:
                assert any(
                    pos[a[x]] % p != pos[a[order[j % p]]] % p
                    for j, x in enumerate(order)
                )
    names = list(range(n))
    rng.shuffle(names)
    old_a, old_t = recover(
        *({names[i]: names[j] for i, j in enumerate(p)} for p in (a, t))
    )
    for src, res in [(orig_a, old_a), (orig_t, old_t)]:
        assert {names[i]: names[j] for i, j in enumerate(src)} == res


def main():
    local()
    rng = Random(111)
    # Each join after the first overlaps its predecessor.
    check((1, 2, 3, 0), (0, 1, 2, 3), [0, 1, 2], rng)
    for k in range(4, 41):
        p = list(range(1, k)) + [0]
        q = list(range(k))
        rng.shuffle(q)
        check(p, q, [], rng)
    h = substituted(shifted_host(1), 1)
    a, t = (tuple(p[i] for i in range(144)) for p in (h[0], h[2]))
    assert Counter(map(len, orbits(t))) == {6: 12, 12: 6}
    assert Counter(map(len, orbits(a))) == {2: 60, 4: 6}
    for i in range(12):
        check(a, t, [i, t[t[i]]], rng, 1)
    print(
        "Boundary words, internal elimination, overlapping joins, inverse and congruence tests passed."
    )


if __name__ == "__main__":
    main()
