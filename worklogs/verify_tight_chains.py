"""Check the layer ordering, ordered chord trees and decoding from marks."""

from collections import Counter
from itertools import combinations, permutations
from math import log2
from random import Random

from verify_all_parallel_classes import generated
from verify_residue_complements import cycles, inv
from verify_simultaneous_forest import orbits, rows


def swap(a, e):
    i, j = e
    u = list(a)
    u[i], u[j] = u[j], u[i]
    return tuple(u)


def path(forest, i, j):
    todo = [(i, [])]
    seen = set()
    while todo:
        k, edges = todo.pop()
        if k == j:
            return edges
        if k in seen:
            continue
        seen.add(k)
        for x, y, h in forest:
            if x == k:
                todo.append((y, edges + [h]))
            if y == k:
                todo.append((x, edges + [h]))
    return None


def layers(a, b, steps):
    order = Counter()
    forest = ([], [])
    ids = (orbits(a), orbits(b))
    u = [a, b]
    out = {}
    for e in steps:
        i, j = e
        split = tuple(orbits(p)[i] == orbits(p)[j] for p in u)
        paths = [path(forest[r], ids[r][i], ids[r][j]) for r in range(2)]
        assert sum(split) == 1
        assert [p is not None for p in paths] == list(split)
        h, r = max(
            (max([order[i], order[j], *p]) + 1, r)
            for r, p in enumerate(paths)
            if p is not None
        )
        order[i] = order[j] = h
        for k, p in enumerate(paths):
            if p is None:
                forest[k].append((ids[k][i], ids[k][j], h))
        out.setdefault(h, ([], []))[r].append(e)
        u = [swap(p, e) for p in u]
    return [out[i + 1] for i in range(len(out))]


def describe(z, edges, marks, stats):
    idx = {i: j for j, i in enumerate(z)}
    assert set(z) & marks
    if not edges:
        return ()
    # The root corner lies on an original boundary arrow.
    q = {i: j for i, j in zip(z, z[1:] + z[:1], strict=True)}
    for i, j in edges:
        q[i], q[j] = q[j], q[i]
    length = {}
    for i in z:
        j = q[i]
        t = 1
        while j != i:
            j = q[j]
            t += 1
        length[i] = t
    root = max(z, key=lambda i: length[i])
    i = idx[root]
    z = z[i:] + z[:i]
    idx = {i: j for j, i in enumerate(z)}
    chords = sorted(tuple(sorted(e, key=idx.get)) for e in edges)
    chords.sort(key=lambda e: idx[e[0]])
    links = {None: []}
    stack = []
    for e in chords:
        i, j = e
        x, y = idx[i], idx[j]
        assert x < y
        assert set(z[x : y + 1]) & marks
        assert set(z[: x + 1] + z[y:]) & marks
        while stack and x > idx[stack[-1][1]]:
            stack.pop()
        assert not stack or y < idx[stack[-1][1]]
        links[stack[-1] if stack else None].append(e)
        links[e] = []
        stack.append(e)
    left = list(z)
    leaves = []

    def emit(e):
        i, j = e
        kids = [emit(t) for t in links[e]]
        if kids:
            anchor = links[e][0][0]
        else:
            anchor = next(x for x in z[idx[i] : idx[j] + 1] if x in marks)
            leaves.append(anchor)
        a, b, p = map(left.index, (i, j, anchor))
        assert a <= p <= b and b - a == length[j]
        del left[a + 1 : b + 1]
        return kids, p - a, b - p

    shape = [emit(e) for e in links[None]]
    assert len(left) == length[root]
    stats["chords"] += len(edges)
    stats["internal"] += len(edges) - len(leaves)
    return shape, set(leaves), leaves[0]


def recover(z, record):
    if not record:
        return []
    shape, mask, first = record
    leaves = [i for i in z if i in mask]
    j = leaves.index(first)
    stream = iter(leaves[j:] + leaves[:j])
    live = list(z)
    edges = []

    def take(t):
        kids, back, forward = t
        sites = [take(child) for child in kids]
        anchor = sites[0] if sites else next(stream)
        k = live.index(anchor)
        i, j = live[k - back], live[(k + forward) % len(live)]
        edges.append((i, j))
        k = live.index(i)
        live[:] = live[k:] + live[:k]
        del live[1 : live.index(j) + 1]
        return i

    for t in shape:
        take(t)
    assert next(stream, None) is None
    return edges


def potential(a):
    return sum(log2(len(z)) for z in cycles(a))


def check(a, b, steps, stats):
    n = len(a)
    marks = set(range(n))
    u = [a, b]
    split_cost = [0, 0]
    blocks = [orbits(a), orbits(b)]
    chain = layers(a, b, steps)
    stats["chains"] += 1
    stats["max_layers"] = max(stats["max_layers"], len(chain))
    for layer in chain:
        nxt = set()
        for r, ts in enumerate(layer):
            v = u[r]
            seen = []
            for z in cycles(v):
                es = [e for e in ts if e[0] in z]
                assert all(e[1] in z for e in es)
                if not marks.intersection(z):
                    assert not es
                    continue
                rec = describe(z, es, marks, stats)
                seen += recover(z, rec)
            assert sorted(map(sorted, seen)) == sorted(map(sorted, ts))
            for e in seen:
                assert not nxt.intersection(e)
                nxt.update(e)
                v = swap(v, e)
            split_cost[r] += potential(v) - potential(u[r])
            for i, j in layer[1 - r]:
                p = blocks[r]
                x, y = p[i], p[j]
                assert x != y
                blocks[r] = [x if t == y else t for t in p]
                v = swap(v, (i, j))
            u[r] = v
        marks = nxt
    assert max(split_cost) <= n + 1e-9
    for p, v in zip((a, b), u, strict=True):
        for e in steps:
            p = swap(p, e)
        assert p == v


def examples(a, b, c, rng):
    s = []
    d = inv(c)
    while True:
        x, y = orbits(a), orbits(b)
        options = [
            (i, j)
            for z in cycles(d)
            for i, j in combinations(z, 2)
            if (x[i] == x[j]) != (y[i] == y[j])
        ]
        if not options:
            return s
        e = rng.choice(options)
        s.append(e)
        a, b, d = swap(a, e), swap(b, e), inv(swap(inv(d), e))


def abstract(a, b, g, h, steps, stats):
    check(a, b, steps, stats)
    u, v = a, b
    for e in steps:
        u, v = swap(u, e), swap(v, e)
    x, y = orbits(u), orbits(v)
    for i, j in combinations(range(len(a)), 2):
        if (x[i] == x[j] and h[i] != h[j]) or (y[i] == y[j] and g[i] != g[j]):
            gg = [g[i] if t == g[j] else t for t in g]
            hh = [h[i] if t == h[j] else t for t in h]
            abstract(a, b, gg, hh, steps + [(i, j)], stats)


if __name__ == "__main__":
    stats = Counter()
    for n in range(1, 5):
        for a in permutations(range(n)):
            for b in permutations(range(n)):
                abstract(a, b, orbits(a), orbits(b), [], stats)
    rng = Random(9192)
    for n in (8, 16, 32, 64):
        for _ in range(100):
            a, b, c = generated(n, rng)
            steps = examples(a, b, c, rng)
            assert len(steps) <= n - len(rows(c))
            check(a, b, steps, stats)
    print(dict(stats))
