"""Check the ordinary-list reduction to ternary turns.

Run from the repository root with
PYTHONPATH=worklogs python3 -B worklogs/verify_ordinary_turns.py
"""

from collections import Counter
from itertools import permutations
from random import Random

from verify_fifth_returns import execute
from verify_registration_blocks import rank
from verify_two_hub_rotations import c, inv, mul, o


def add_turn(edges, a, b):
    assert a != b and a not in edges and b not in edges
    edges[a] = b
    edges[b] = a


def install(mate, a, b):
    assert a != b and a not in mate and b not in mate
    mate[a] = b
    mate[b] = a


def decode(y, z, I, J, fwd, deferred, marks, roots):
    n = len(y)
    edges = {}
    mate = {}
    for i in range(n):
        add_turn(edges, (i, 0), (n + i, 1))
        add_turn(edges, (i, 1), (y[i], 2))
        add_turn(edges, (n + i, 0), (n + z[i], 2))
    for i in I:
        install(mate, n + i, inv(y)[i])
    for i in J:
        install(mate, n + inv(z)[i], i)

    def evaluate(steps):
        todo = list(steps)
        while todo:
            later = []
            for a, j in todo:
                b, h = edges[a, j]
                for _ in range(2):
                    if b not in mate:
                        later.append((a, j))
                        break
                    b, h = edges[mate[b], h]
                else:
                    install(mate, a, b)
            assert len(later) < len(todo)
            todo = later

    evaluate(fwd)
    turns = {}
    for a, j in marks:
        if a in mate:
            continue
        b, h = edges[a, j]
        while b in mate:
            b, h = edges[mate[b], h]
        assert marks[a, j] == marks[b, h]
        turns[a, j] = (b, h)
    forest = {a: [] for a, j in turns}
    for (a, j), (b, h) in sorted(turns.items()):
        if marks[a, j] == 2:
            forest[a].append((j, b))

    def rooted(a):
        seen = {a}
        order = [a]
        for x in order:
            for _, b in forest[x]:
                if b not in seen:
                    seen.add(b)
                    order.append(b)
        return order

    for (a, j), (b, h) in turns.items():
        if marks[a, j] == 1 and a not in mate:
            for x, other in zip(rooted(a), rooted(b), strict=True):
                install(mate, x, other)
    trees = {a: rooted(a) for a in roots}
    order = {
        a: [(b, j) for b in tree for j in range(3) if marks.get((b, j)) == 3]
        for a, tree in trees.items()
    }
    agg = {key: (a, j) for a, lst in order.items() for j, key in enumerate(lst)}
    assert all(order.values())
    projected = {}
    for key, out in agg.items():
        b, h = turns[key]
        while b in mate:
            b, h = turns[mate[b], h]
        projected[out] = agg[b, h]
    truth = yield projected, order
    for a in roots:
        if a in mate:
            continue
        b = truth[a]
        assert b in roots and a != b and truth[b] == a
        for x, other in zip(trees[a], trees[b], strict=True):
            install(mate, x, other)
    evaluate(deferred)
    assert len(mate) == 2 * n
    return tuple(mate[n + i] for i in range(n))


def bound(t, Z):
    if not Z:
        return len(t)
    return sum(i not in Z and j not in Z and t[j] not in Z for i, j in enumerate(t))


def check(t, H, rng, stats):
    n = len(t)
    old = inv(t)
    y = mul(H, old)
    z = mul(old, H, t)
    I = {i for i, j in enumerate(H) if i == j}
    J = {i for i, j in enumerate(H) if t[i] == j}
    raw = [(i, t[i], H[i]) for i in range(n)]
    if rank((1 << a) ^ (1 << b) ^ (1 << d) for a, b, d in raw) != n:
        return
    assert o(y, z) == 1
    stats["ranks"] += 1
    stats["plane"] += c(y) + c(z) + c(mul(y, z)) == n + 2
    variables = set(range(n)) - J - {t[i] for i in I}
    rows = set(range(n)) - I - J
    assert len(rows) == len(variables)
    miss1 = {i: t[i] for i in range(n) if i not in I and t[i] in I}
    miss2 = {i: i for i in range(n) if i not in J and old[i] in J}
    assert miss1.keys().isdisjoint(miss2)
    stats["both"] += bool(miss1 and miss2)
    mate = {a: b for i in range(n) for a, b in [(i, n + old[i]), (n + old[i], i)]}
    fwd = []
    deferred = []

    def remove(k, j, out):
        assert j in variables and k in rows
        assert (out is fwd and set(raw[k]) & variables == {j}) or (
            out is deferred and {a for a in rows if j in raw[a]} == {k}
        )
        variables.remove(j)
        rows.remove(k)
        out.append((rng.choice((j, mate[j])), raw[k].index(j)))

    for k, j in (miss1 | miss2).items():
        remove(k, j, deferred)
    while rng.randrange(6):
        pairs = [
            (k, j, out)
            for k in rows
            for j in raw[k]
            if j in variables
            for out in (fwd, deferred)
            if (
                len(variables.intersection(raw[k])) == 1
                if out is fwd
                else sum(j in raw[a] for a in rows) == 1
            )
        ]
        if not pairs:
            break
        remove(*rng.choice(pairs))
    rng.shuffle(fwd)
    rng.shuffle(deferred)
    assert (
        rank(sum(1 << j for j in raw[k] if j in variables) for k in rows)
        == len(variables)
        == len(rows)
    )
    ground = n
    parent = list(range(n + 1))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    marks = {}
    triples = []
    for k in rows:
        left = [j for j in raw[k] if j in variables]
        for i, j in enumerate(raw[k]):
            marks[j, i] = marks[mate[j], i] = len(left)
        assert left
        if len(left) == 3:
            triples.append(left)
        else:
            a, b = (left + [ground])[:2]
            assert root(a) != root(b)
            parent[root(a)] = root(b)
    r = len(triples)
    stats["forward"] += len(fwd)
    stats["back"] += len(deferred)
    stats["binary"] += sum(a == 2 for a in marks.values()) // 6
    stats["residual"] += bool(r)
    assert r <= min(bound(t, I), bound(t, J))
    reps = sorted({root(i) for i in variables} - {root(ground)})
    keys = {a: i + 1 for i, a in enumerate(reps)}
    words = [[keys[root(i)] for i in row if root(i) in keys] for row in triples]
    assert len(reps) == r
    assert rank(xor_bits(row) for row in words) == r
    if r and rng.randrange(40) == 0:
        execute(words, 2, 40, rng, Counter())
        stats["fifth"] += 1
    roots = {a for b in reps for a in (b, mate[b])}
    decoder = decode(y, z, I, J, fwd, deferred, marks, roots)
    projected, orders = next(decoder)
    assert len(projected) <= 6 * r
    for (a, j), (b, k) in projected.items():
        assert projected[b, k] == (a, j)
        x, h = orders[a][j]
        assert orders[mate[a]][j] == (mate[x], h)
    # Trace the aggregate circuits directly from the supplied turns and the
    # one unresolved datum, the pairing of the marked roots.
    unseen = set(projected)
    traced = []
    while unseen:
        start = now = min(unseen)
        row = []
        while True:
            a, j = now
            row.append(keys[a if a < n else mate[a]])
            unseen.remove(now)
            unseen.remove((mate[a], j))
            now = projected[mate[a], j]
            if now == start:
                break
        assert 1 <= len(row) <= 3
        traced.append(row)
    assert sorted(map(sorted, traced)) == sorted(map(sorted, words))
    try:
        decoder.send({a: mate[a] for a in roots})
    except StopIteration as answer:
        assert answer.value == t
    else:
        raise AssertionError("Unexpected decoder request")


def xor_bits(row):
    a = 0
    for i in row:
        a ^= 1 << i
    return a


def sign_list(z, x, y, stats):
    # The ports are 0=O, 1=N, 2=M. Only Z,Y and the fixed bitmap are
    # used in obtaining the turn graph before the X pairing is revealed.
    n = len(z)
    U = {i for i, j in enumerate(x) if i == j}
    swap = (0, 2, 1)
    edges = {}
    for i in range(n):
        if i not in U:
            add_turn(edges, (i, 0), (z[i], 1))
        if y[i] > i:
            add_turn(edges, (i, 2), (y[i], 2))
    for i in U:
        assert ((i, 1) in edges) == ((i, 2) in edges)
    reduced = {}
    for (a, j), (b, h) in edges.items():
        if a in U:
            continue
        while b in U:
            b, h = edges[b, swap[h]]
        reduced[a, j] = (b, h)
    for (a, j), (b, h) in reduced.items():
        assert (x[a], swap[j]) in reduced
        assert reduced[b, h] == (a, j)
    signed = {
        a: (i + 1) * s
        for i, b in enumerate(j for j in range(n) if j < x[j])
        for a, s in [(b, 1), (x[b], -1)]
    }
    unseen = set(reduced)
    words = []
    for i in range(n):
        if i >= x[i]:
            continue
        row = []
        start = now = (x[i], 0)
        while True:
            a, j = now
            row.append(signed[x[a]])
            unseen.remove(now)
            unseen.remove((x[a], swap[j]))
            now = reduced[x[a], swap[j]]
            if now == start:
                break
        assert row == [
            s * signed[j] for j, s in [(i, 1), (z[i], -1), (z[x[i]], 1)] if j not in U
        ]
        words.append(row)
    assert not unseen
    k = len(words)
    assert k * 2 == n - len(U)
    full = rank(xor_bits(map(abs, row)) for row in words)
    assert (
        n - rank((1 << i) ^ (1 << x[j]) ^ (1 << j) for i, j in enumerate(z)) == k - full
    )
    stats["involutions"] += 1
    stats["involution_full"] += full == k
    stats["some_fixed"] += bool(U) and k > 0
    stats["no_fixed"] += not U


def involutions(names):
    if not names:
        yield {}
        return
    a = names[0]
    for i, b in enumerate(names):
        rest = names[1:] if i == 0 else names[1:i] + names[i + 1 :]
        for p in involutions(rest):
            yield p | {a: b, b: a}


def main():
    rng = Random(234)
    stats = Counter()
    for n in range(3, 9):
        t = tuple((i + 1) % n for i in range(n))
        for H in permutations(range(n)):
            check(t, H, rng, stats)
    for n in (9, 10, 13, 18, 24, 33):
        for _ in range(60):
            u = rng.sample(range(n), n)
            t = mul(tuple(u), tuple((i + 1) % n for i in range(n)), inv(u))
            a = list(range(n))
            m = rng.sample(range(n), rng.randrange(1, n))
            for i, j in zip(sorted(m), m, strict=True):
                a[i] = j
            for H in [tuple(a), mul(t, a), tuple(u)]:
                check(t, H, rng, stats)
    for n in range(1, 10):
        for d in involutions(list(range(n))):
            x = tuple(map(d.get, range(n)))
            for z in (
                tuple(rng.sample(range(n), n)),
                tuple(x[(i + 1) % n] for i in range(n)),
            ):
                q = mul(x, z)
                y = mul(q, x, inv(q))
                sign_list(z, x, y, stats)
    print(stats)


if __name__ == "__main__":
    main()
