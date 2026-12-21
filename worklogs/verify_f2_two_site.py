"""Symbolic four-return checks.  Run with Python 3.10+ and assertions on."""

from itertools import permutations, product
from random import Random


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def rot(w):
    w = tuple(w)
    return min((w[i:] + w[:i] for i in range(len(w))), default=())


def cycles(p):
    left, out = set(range(len(p))), []
    while left:
        i, c = min(left), []
        while i in left:
            left.remove(i)
            c.append(i)
            i = p[i]
        out.append(tuple(c))
    return out


# bank 0 = A, bank 1 = B. (0,i) is P_i and (1,j) is Y_j.
def faces(p, y, bank):
    q = inv(p) if bank else p
    return cycles(tuple(q[k] for k in y))


def corners(p, y, bank):
    q = inv(p) if bank else None
    return [
        tuple(s for j in c for s in ((1, j), (0, q[y[j]] if bank else y[j])))
        for c in faces(p, y, bank)
    ]


def extend(p, i, reverse=False, count=2):
    r = list(p) + [None] * count
    a = list(range(len(p), len(r)))
    if reverse:
        a.reverse()
    for x, y in zip([i] + a, a + [p[i]]):
        r[x] = y
    return tuple(r)


def change(p, y, bank, i, j):
    return extend(p, i, not bank), extend(y, j)


def slots(bank, i, j, e):
    """Outputs in the acting bank, its fresh cycle, then in the opposite bank."""
    u, v, a, b = (0, i), (1, j), (0, e), (0, e + 1)
    c, d = (1, e), (1, e + 1)
    if bank:
        return {u: (b, u), v: (v, d)}, (a, c), {u: (u, c, b), v: (v, a, d)}
    return {u: (u, a), v: (v, d)}, (b, c), {u: (a, c, u), v: (v, b, d)}


def reduce_cycle(w):
    r = []
    for i in w:
        if r and r[-1] == -i:
            r.pop()
        else:
            r.append(i)
    while r and r[0] == -r[-1]:
        r = r[1:-1]
    return rot(r)


def words(p, y, bank, e=None):
    def letter(i):
        return 1 + (e if e is not None and i == e + 1 else i)

    return [
        tuple(x for i in c for x in (letter(i), -letter(y[i])))
        for c in faces(p, y, bank)
    ]


def check_step(p, y, bank, i, j):
    e = len(p)
    pp, yy = change(p, y, bank, i, j)
    a, center, b = slots(bank, i, j, e)
    slots0 = corners(p, y, bank)
    split = any(all(k in c for k in a) for c in slots0)
    # Compare all corner successors, including adjacent cuts.
    for t, rules in ((bank, a), (1 - bank, b)):
        adj = {}
        for c in corners(p, y, t):
            w = tuple(z for s in c for z in rules.get(s, (s,)))
            adj.update(zip(w, w[1:] + w[:1]))
        if t == bank:
            u, v = (piece[0] for piece in a.values())
            adj[u], adj[v] = adj[v], adj[u]
            adj[center[0]], adj[center[1]] = center[1], center[0]
        actual = corners(pp, yy, t)
        assert sorted(map(rot, actual)) == sorted(map(rot, cycles_of_map(adj)))
    assert len(faces(pp, yy, bank)) == len(slots0) + 2 * split
    assert (e + 1, -e - 2) in words(pp, yy, bank)
    # Set f=e, cyclically eliminate e in the split case. For a join,
    # check that imposing the old words kills the joined relator for free e.
    for t in (bank, 1 - bank):
        new = words(pp, yy, t, e)
        if t == bank:
            new.remove((e + 1, -e - 1))
            touched = [w for w in new if e + 1 in map(abs, w)]
            assert len(touched) == 1 + split
            new = [w for w in new if w not in touched]
            if split:
                u, v = sorted(touched, key=lambda w: e + 1 not in w)
                w = u[u.index(e + 1) + 1 :] + u[: u.index(e + 1)]
                l = v.index(-e - 1)
                new.append(w + v[l + 1 :] + v[:l])
            else:
                w = touched[0]
                k = w.index(e + 1)
                w = w[k + 1 :] + w[:k]
                l = w.index(-e - 1)
                new.extend((w[:l], w[l + 1 :]))
        assert sorted(map(reduce_cycle, new)) == sorted(
            map(reduce_cycle, words(p, y, t))
        )
    return split


def cycles_of_map(p):
    todo = set(p)
    while todo:
        i, c = min(todo), []
        while i in todo:
            todo.remove(i)
            c.append(i)
            i = p[i]
        yield tuple(c)


def balance():
    p, y = (2, 0, 1), (1, 2, 0)
    p, y = change(p, y, 0, 0, 0)
    assert faces(p, y, 0) == [(0, 2, 4), (1,), (3,)]
    for k, (i, j) in enumerate(((0, 4), (1, 2))):
        p, y = extend(p, i, count=1), extend(y, j, count=1)
        assert [len(faces(p, y, t)) for t in (0, 1)] == [4 + k, 2 + k]
    rows = list(map(set, [*cycles(y), *faces(p, y, 0), *faces(p, y, 1)]))
    assert len(cycles(p)) == 1
    assert (0, 2) in faces(p, y, 0)
    # Raw sites 0,1,2,3,4,5,6 renamed 5,1,2,6,0,3,4.
    a, b = (2, 0, 1), (1, 2, 0)
    assert check_step(a, b, 1, 1, 2)
    a, b = change(a, b, 1, 1, 2)
    assert check_step(a, b, 0, 0, 4)
    a, b = change(a, b, 0, 0, 4)
    ren = (5, 1, 2, 6, 0, 3, 4)
    assert all(ren[a[i]] == p[k] and ren[b[i]] == y[k] for i, k in enumerate(ren))
    for i in (1, 3, 4, 0, 2, 5, 6):
        assert {i} in rows
        for r in rows:
            r.discard(i)


def check_forest(rng, n, r):
    # Test whether the chronological pairs are decoded by parentheses.
    p, y = tuple(range(n)), tuple(range(1, n)) + (0,)
    events, roots, live = {}, [], []
    for t in (0, 1):
        live.append({s: [] for w in corners(p, y, t) for s in w})
        roots.append([[live[t][s] for s in w] for w in corners(p, y, t)])
    for e in range(n, n + 2 * r, 2):
        t = rng.randrange(2)
        c = rng.choice(corners(p, y, t))
        i, j = (rng.choice([k for d, k in c if d == b]) for b in (0, 1))
        a, center, b = slots(t, i, j, e)
        nodes = []
        for side, rule in ((t, a), (1 - t, b)):
            child = {q: [] for row in rule.values() for q in row}
            for s, row in rule.items():
                v = live[side][s]
                nodes.append(v)
                v.extend(child[q] for q in row)
            live[side].update(child)
        roots[t].append([live[t].setdefault(q, []) for q in center])
        events[e] = nodes
        p, y = change(p, y, t, i, j)
    ids = {id(v): e for e, nodes in events.items() for v in nodes[:2]}

    def bars(v):
        for h, w in enumerate(v):
            yield from bars(w)
            if h == 0 and len(v) == 2:
                yield ids[id(v)]

    for forest in roots:
        for cycle in forest:
            seen, stack = set(), []
            for v in cycle:
                for e in bars(v):
                    if e in seen:
                        assert stack.pop() == e
                    else:
                        seen.add(e)
                        stack.append(e)
            assert not stack


if __name__ == "__main__":
    counts = [0, 0]
    for n in range(1, 5):
        for p, y in product(permutations(range(n)), repeat=2):
            for t, i, j in product(range(2), range(n), range(n)):
                counts[check_step(p, y, t, i, j)] += 1
    print("symbolic joins, splits:", counts)
    balance()
    print("balanced example passed")

    rng = Random(19)
    for n in range(1, 11):
        for _ in range(10):
            check_forest(rng, n, 64)
    print("100 mixed forest records passed")
