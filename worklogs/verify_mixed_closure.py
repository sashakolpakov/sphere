"""Verify tight square layers, virtual splits and anonymous component charges."""

from collections import Counter, defaultdict
from itertools import product
from random import Random

from verify_simultaneous_forest import rank
from verify_tight_chains import cycles, describe, path, recover, swap


def joins(ids, edges):
    out = list(ids)
    for i, j in edges:
        a, b = out[i], out[j]
        if a != b:
            out = [a if k == b else k for k in out]
    return tuple(out)


def bank(q, r):
    return ((q[0], q[1 + r]), (q[2 - r], q[3]))


def slots(i):
    return tuple(range(4 * i, 4 * i + 4))


def advance(ids, q):
    a, b, g = ids
    one, two = bank(q, 0), bank(q, 1)
    return joins(a, one), joins(b, two), joins(g, one + two)


def dimensions(ids, other):
    return tuple(len(set(a)) - len(set(b)) for a, b in zip(ids, other, strict=True))


def legal(ids, q):
    d, e, h = dimensions(ids, advance(ids, q))
    return d + e == h + 1 and any(
        any(sum(a[x] == v for x in q) % 2 for v in {a[x] for x in q}) for a in ids[:2]
    )


def chain(n, rng):
    ids = (tuple(range(n)),) * 3
    squares = []
    for _ in range(n - 1):
        for _ in range(32):
            q = tuple(rng.randrange(n) for _ in range(4))
            if legal(ids, q):
                break
        else:
            candidates = [
                (i, j, i, i)
                for i in range(n)
                for j in range(n)
                if i != j and legal(ids, (i, j, i, i))
            ]
            q = rng.choice(candidates)
        squares.append(q)
        ids = advance(ids, q)
    assert all(len(set(a)) == 1 for a in ids)
    assert (
        rank([sum(1 << i for i in set(q) if q.count(i) % 2) for q in squares]) == n - 1
    )
    return squares


def rotate(squares, r, rng):
    # Insert each edge at arbitrary corners retaining plane equality.
    n = len(squares) + 1
    labels = sum(squares, ())
    ids = tuple(range(n))
    p = []
    m = []
    used = [[] for _ in range(n)]
    for i in range(n - 1):
        for x, y in bank(slots(i), r):
            u, v = labels[x], labels[y]
            a, b = len(p), len(p) + 1
            oldfaces = len(cycles(tuple(p[z] for z in m))) if m else 0
            oldfaces += int(not used[u]) + int(not used[v] and u != v)
            target = oldfaces + (1 if ids[u] == ids[v] else -1)
            choices = list(
                product(used[u] or [a], (used[v] + [a] if v == u else used[v] or [b]))
            )
            rng.shuffle(choices)
            for h, k in choices:
                q = p + [a, b]
                # p represents the current vertex rotation, so swap an
                # outgoing arrow of a vertex when inserting each new site.
                q[a], q[h] = q[h], q[a]
                q[b], q[k] = q[k], q[b]
                mates = m + [b, a]
                face = tuple(q[z] for z in mates)
                if len(cycles(face)) == target:
                    p, m = q, mates
                    break
            else:
                return None
            used[u].append(a)
            used[v].append(b)
            ids = joins(ids, [(u, v)])
    order = [z for i in range(n - 1) for e in bank(slots(i), r) for z in e]
    out = [None] * len(order)
    for i, v in enumerate(p):
        out[order[i]] = order[v]
    return tuple(out)


def collect(squares, stats):
    n = len(squares) + 1
    ids = (tuple(range(n)),) * 3
    labels = sum(squares, ())
    forests = [[], []]
    layers = defaultdict(list)
    for i, q in enumerate(squares):
        others = advance(ids, q)
        d, e, h = dimensions(ids, others)
        assert d + e == h + 1
        stats["q", h] += 1
        names = slots(i)
        groups = {(j, j) for j in names}
        arcs = []
        edges = []
        for r in range(2):
            block = lambda j, row=ids[r]: row[labels[j]]
            raw = bank(names, r)
            internal = [(x, y) for x, y in raw if block(x) == block(y)]
            cross = [(x, y) for x, y in raw if block(x) != block(y)]
            virtual = len(cross) == 2 and len({block(j) for j in names}) == 2
            if virtual:
                stats["parallel"] += 1
                for x in raw[0]:
                    y = next(j for j in raw[1] if block(x) == block(j))
                    internal.append((x, y))
                cross.pop()
            for x, y in internal:
                marks = path(forests[r], labels[x], labels[y])
                assert marks is not None
                arcs.append((r, x, y, max(marks, default=0)))
                groups.add((x, y))
            edges.append((raw, cross, virtual))
        level = max((p[3] for p in arcs), default=0) + 1
        g = joins(range(4), [(x % 4, y % 4) for x, y in groups])
        assert all(
            (g[x] == g[y]) == (ids[2][q[x]] == ids[2][q[y]])
            for x, y in product(range(4), repeat=2)
        )
        for r in range(2):
            for x, y in edges[r][1]:
                forests[r].append((labels[x], labels[y], level))
        layers[level].append((names, arcs, edges, g))
        ids = others
    return layers


def check(squares, rot, stats):
    n = len(squares) + 1
    labels = sum(squares, ())
    layers = collect(squares, stats)
    old = tuple(range(n))
    prev = set(range(len(labels)))
    stats["depth"] = max(stats["depth"], max(layers))
    for t in range(1, max(layers) + 1):
        target = rot.copy()
        inc = defaultdict(list)
        active = set()
        packed = {}
        todo = []
        now = set()
        for names, arcs, edges, g in layers[t]:
            assert all(
                (old[labels[x]] == old[labels[y]]) == (g[x % 4] == g[y % 4])
                for x, y in product(names, repeat=2)
            )
            now.update(names)
            touched = {old[labels[x]] for x in names}
            packed[names] = touched
            for u in touched:
                inc[u].append(names)
            for r, x, y, z in arcs:
                if z == t - 1:
                    active.add((names, old[labels[x]]))
                todo.append((r, x, y, z == t - 1))
        # Root at the largest input. Each child attachment is unique.
        done = set()
        paid = set()
        sizes = Counter(old[i] for i in labels)
        for root in sorted(inc, key=lambda u, sizes=sizes: -sizes[u]):
            if root in done:
                continue
            done.add(root)
            pending = [(root, None)]
            while pending:
                u, up = pending.pop()
                for edge in inc[u]:
                    if edge == up:
                        continue
                    children = packed[edge] - {u}
                    assert not children.intersection(done)
                    for w in children:
                        assert sizes[w] <= sizes[root]
                        pending.append((w, edge))
                        done.add(w)
                    if (edge, u) not in active and t > 1:
                        stats["paid_parent"] += 1
                        debtor = next(w for w in children if (edge, w) in active)
                        assert sizes[debtor] >= 4 * (t - 1)
                    for w in packed[edge]:
                        if (edge, w) not in active:
                            paid.add(next(x for x in edge if old[labels[x]] == w))
        reached = paid.copy()
        marks = prev.copy()
        for step in range(5):
            batch = (
                [e for e in todo if e[3]]
                if not step
                else [e for e in todo if reached.intersection(e[1:3])]
            )
            for r in range(2):
                decoded = []
                for z in cycles(rot[r]):
                    chords = [(i, j) for h, i, j, _ in batch if h == r and i in z]
                    if not chords:
                        continue
                    assert all(j in z for _, j in chords)
                    decoded.extend(recover(z, describe(z, chords, marks, stats)))
                assert sorted(map(sorted, decoded)) == sorted(
                    sorted((i, j)) for h, i, j, _ in batch if h == r
                )
                for e in decoded:
                    rot[r] = swap(rot[r], e)
            for e in batch:
                reached.update(e[1:3])
                todo.remove(e)
            marks = reached.copy()
        assert not todo and reached == now
        for names, arcs, edges, _ in layers[t]:
            for r, (raw, cross, virtual) in enumerate(edges):
                for edge in raw:
                    target[r] = swap(target[r], edge)
                if virtual:
                    i, j = raw[0]
                    a, b = raw[1]
                    if any(i in z and a in z for z in cycles(rot[r])):
                        raise AssertionError("virtual pair joined prematurely")
                    identify = next(y for h, x, y, _ in arcs if h == r and x == i)
                    merges = [(i, b), (a, j)] if identify == a else [(i, a), (b, j)]
                else:
                    merges = cross
                for e in merges:
                    before = len(cycles(rot[r]))
                    rot[r] = swap(rot[r], e)
                    assert len(cycles(rot[r])) == before - 1
            old = joins(old, [(labels[names[0]], labels[x]) for x in names[1:]])
        assert target == rot
        prev = now
    assert len(set(old)) == 1


if __name__ == "__main__":
    rng = Random(26)
    stats = Counter()
    for n in range(3, 15):
        for _ in range(12):
            while True:
                sq = chain(n, rng)
                rotations = [rotate(sq, r, rng) for r in range(2)]
                if all(rotations):
                    break
            check(sq, rotations, stats)
    assert all(stats["q", j] for j in range(4))
    assert stats["parallel"] and stats["paid_parent"]
    print(stats)
