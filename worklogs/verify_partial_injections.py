"""Independent permutation, free-word and cut checks for partial injections."""

from itertools import permutations, product
from random import Random


def after(p, q):
    return tuple(p[i] for i in q)


def inverse(p):
    q = [None] * len(p)
    for i, x in enumerate(p):
        q[x] = i
    return tuple(q)


def put(p, c):
    assert c
    for i, j in zip(c, c[1:] + c[:1]):
        p[i] = j


def cycles(p):
    # Return just closed cycles, even when the map is a partial injection.
    assert len(set(p) - {None}) == sum(i is not None for i in p)
    seen = set()
    cs = []
    for i in range(len(p)):
        if i in seen:
            continue
        c = []
        j = i
        while j is not None and j not in seen:
            c.append(j)
            seen.add(j)
            j = p[j]
        if j == i:
            cs.append(tuple(c))
    return cs


def components(p, q):
    labels = {}
    for i in range(len(p)):
        if i in labels:
            continue
        todo = [i]
        while todo:
            x = todo.pop()
            if x not in labels:
                labels[x] = i
                todo.extend([p[x], q[x]])
    return labels


def plane(p, q):
    return len(cycles(p)) + len(cycles(q)) + len(cycles(after(q, inverse(p)))) == len(
        p
    ) + 2 * len(set(components(p, q).values()))


def as_word(values):
    w = []
    for v in values:
        if w and w[-1] == -v:
            w.pop()
        else:
            w.append(v)
    while w and w[0] == -w[-1]:
        w = w[1:-1]
    if not w:
        return ()
    return min(tuple(w[i:] + w[:i]) for i in range(len(w)))


def decode(pi, maps, f):
    k, d = len(pi), len(maps)
    assert len(cycles(pi)) == 1
    n = 2 * k * (d + 1)
    U = range(k)
    V = range(k, 2 * k)
    T = [range(2 * k * (j + 1), (2 * j + 3) * k) for j in range(d)]
    L = [range((2 * j + 3) * k, (2 * j + 4) * k) for j in range(d)]
    a, b, t = (list(range(n)) for _ in range(3))
    for i in U:
        left = [V[i]] + [l[i] for l in L]
        right = [h[i] for h in reversed(T)] + [i]
        if i == f:
            put(b, left)
            put(b, right)
        else:
            put(b, left + right)
        put(t, [i, V[pi[i]]])
        for j, G in enumerate(maps):
            put(t, [T[j][i], L[j][pi[i]]])
            if G[i] is not None:
                put(a, [L[j][i], T[j][G[i]]])

    # Solve t and bt from their actual cycles without declaring the T,L labels.
    at, bt = after(a, t), after(b, t)
    labels = {i: i + 1 for i in U}
    pending = cycles(t) + cycles(bt)
    while len(labels) < n:
        count = len(labels)
        for c in pending:
            if len(c) != 2:
                continue
            x, y = c
            if x not in labels:
                x, y = y, x
            if x in labels:
                labels.setdefault(y, -labels[x])
        assert len(labels) > count
    assert all(not as_word(labels[x] for x in c) for c in pending)
    for j in range(d):
        for i in U:
            assert labels[T[j][i]] == i + 1 and labels[L[j][pi[i]]] == -i - 1

    rows = []
    edges = []
    orbit = components(at, bt)
    expected = []
    for j, G in enumerate(maps):
        for c in cycles(after(G, pi)):
            rows.append(c)
            expected.append(as_word(i + 1 for i in c))
            expected.append(as_word(-i - 1 for i in reversed(c)))
            u, v = T[j][c[0]], L[j][pi[c[0]]]
            edges.append((orbit[u], orbit[v], j, pi[c[0]]))
    actual = [as_word(labels[i] for i in c) for c in cycles(at)]
    assert sorted(w for w in actual if w) == sorted(expected)
    q = len(rows)
    e = sum(x is not None for g in maps for x in g)
    assert len(cycles(a)) + len(cycles(b)) == n - e + k + 1
    assert len(cycles(at)) == (d + 1) * k - e + 2 * q
    assert len(cycles(bt)) == 1 + d * k
    assert after(bt, inverse(at)) == after(b, inverse(a))
    # Select a spanning tree of connected components on the uncut rotations.
    roots = {i: i for i in set(orbit.values())}
    cuts = []
    for u, v, j, x in edges:
        if roots[u] != roots[v]:
            drop, keep = roots[u], roots[v]
            roots = {i: (keep if r == drop else r) for i, r in roots.items()}
            cuts.append((j, x))
    assert len(cuts) == len(set(orbit.values())) - 1
    return rows, cuts, plane(a, b), plane(at, bt), len(set(components(a, b).values()))


def check_cuts(pi, maps, f, *, compare=False):
    rows, cuts, p, q, c = decode(pi, maps, f)
    assert p and q and c == 1
    assert len(rows) == len(pi) + len(cuts)
    residual = [list(g) for g in maps]
    for j, x in cuts:
        residual[j][x] = None
    kept, extra, p, q, c = decode(pi, residual, f)
    assert p and q and c == 1 and not extra and len(kept) == len(pi)
    if compare:
        S3 = list(permutations(range(3)))

        def ok(values, words):
            for word in words:
                z = S3[0]
                for i in word:
                    z = after(values[i], z)
                if z != S3[0]:
                    return False
            return True

        for values in product(S3, repeat=len(pi)):
            assert ok(values, rows) == ok(values, kept)
    return len(cuts)


def check():
    rng = Random(85937)
    for k in (1, 2, 3, 5, 9, 13):
        for d in (1, 2, 4):
            pi = tuple(range(1, k)) + (0,)
            maps = []
            for _ in range(d):
                image = rng.sample(range(k), k)
                maps.append(tuple(x if rng.randrange(4) else None for x in image))
            decode(pi, maps, k // 2)
    count = 0
    for k in (1, 3, 5, 9):
        pi = tuple(range(1, k)) + (0,)
        # Repeated directed layers give many cuts and singleton relators.
        maps = [inverse(pi)] * 3
        count += check_cuts(pi, maps, 0, compare=k <= 5)
        # W(K) and the singleton layer, with redundant words removed.
        K = tuple(i ^ 1 if i + 1 < k or i % 2 else i for i in range(k))
        sigma = after(pi, K)
        maps = [inverse(sigma), inverse(pi)]
        count += check_cuts(pi, maps, 0, compare=k <= 5)
    print("18 sparse rotation tests, 8 planar cut tests,", count, "cuts")


if __name__ == "__main__":
    check()
