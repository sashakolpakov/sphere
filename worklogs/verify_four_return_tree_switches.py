"""Check the four records and recover alignments after independent relabellings."""

from collections import Counter
from itertools import pairwise, product
from random import Random


def mul(a, *others):
    for b in others:
        a = tuple(a[i] for i in b)
    return a


def owners(*perms):
    out = {}
    for i in range(len(perms[0])):
        if i in out:
            continue
        out[i] = i
        queue = [i]
        for x in queue:
            for p in perms:
                y = p[x]
                if y not in out:
                    queue.append(y)
                    out[y] = i
    return out


def count(*perms):
    return len(set(owners(*perms).values()))


def rank(b, y):
    basis = {}
    for i, j in enumerate(y):
        if i > j:
            continue
        z = 0
        for s in (i, b[i], j, b[j]):
            z ^= 1 << (s // 2)
        while z:
            k = z.bit_length()
            if k not in basis:
                basis[k] = z
                break
            z ^= basis[k]
    return len(basis)


def partial(p, mask):
    return tuple(
        j if mask >> ((i if i % 2 else j) // 2) & 1 else i for i, j in enumerate(p)
    )


def faces(b, x, y):
    # Explicit alternating slot rotation, retaining empty slots.
    n = len(b)
    turn = tuple(range(n, 2 * n)) + b
    edge = x + tuple(n + i for i in y)
    return count(mul(turn, edge))


def delete_leaves(b, side, start, rng):
    # Use sites on opposite sides of the four-cycle to name tree vertices.
    owner = {i: owners(b, side[i]) for i in (start, start + 2)}
    sites = list(set(owners(b).values()))
    rng.shuffle(sites)
    tree = {}
    for i, table in owner.items():
        tree.update({(i, a): set() for a in table.values()})
    seen = set()
    root = next(iter(tree))
    queue = [root]
    seen.add(root)
    for v in queue:
        i, a = v
        j = i ^ 2
        for s in sites:
            if owner[i][s] != a:
                continue
            w = (j, owner[j][s])
            if w not in seen:
                seen.add(w)
                queue.append(w)
                tree[v].add(w)
                tree[w].add(v)
    assert seen == set(tree)
    excess = len(sites) + 1 - len(tree)
    removed = []
    while len(tree) > 1:
        v = next(x for x in tree if len(tree[x]) == 1)
        tree[tree.pop(v).pop()].remove(v)
        removed.append(v)
    return excess, removed


def square_rank(b, sides):
    # A square sends one bit to each of its four edges of L.
    basis = {}
    tab = [owners(b, p) for p in sides]
    for i in set(owners(b).values()):
        z = sum(1 << (j * len(b) + t[i]) for j, t in enumerate(tab))
        while z:
            k = z.bit_length()
            if k not in basis:
                basis[k] = z
                break
            z ^= basis[k]
    return len(basis)


def rename(p, labels):
    out = [None] * len(p)
    for i, j in enumerate(p):
        out[labels[i]] = labels[j]
    return tuple(out)


def restore(charts, seeds):
    # Only local permutations and one image per surviving port enter here.
    maps = [{} for _ in range(4)]

    def install(i, s, t):
        j = (i + 1) % 4
        todo = [(s, t)]
        for a, b in todo:
            if a in maps[i]:
                assert maps[i][a] == b
                continue
            maps[i][a] = b
            for f, g in ((charts[i][0], charts[j][0]), (charts[i][2], charts[j][1])):
                todo.append((f[a], g[b]))

    for seed in seeds:
        install(*seed)
    changed = True
    while changed:
        changed = False
        for i in range(4):
            for s in list(maps[i]):
                t = s
                for j in (i, (i + 1) % 4, (i + 2) % 4):
                    if t not in maps[j]:
                        break
                    t = maps[j][t]
                else:
                    k = (i + 3) % 4
                    if t not in maps[k]:
                        install(k, t, s)
                        changed = True
    return maps


def check(a, x, y, e, f, rng, stats):
    n = len(a)
    m = n // 2
    b = mul(partial(x, e), a, partial(y, f))
    v = count(b)
    r = m + 1 - v
    assert r >= 0 and rank(b, y) == m - 1
    assert count(b, x) == count(b, y) == 1
    sides = [partial(x, e), partial(y, ~f), partial(x, ~e), partial(y, f)]
    labels = [rng.sample(range(n), n) for _ in range(4)]
    charts = []
    genus = 0
    total = 0
    nodes = []
    for i, lab in enumerate(labels):
        p, q = sides[i - 1], sides[i]
        charts.append(tuple(rename(t, lab) for t in (b, p, q)))
        u, w = (p, q) if i % 2 else (q, p)
        c = faces(b, u, w)
        circuit = mul(u, b, w)
        assert c == count(circuit)
        assert owners(circuit, u, w) == owners(b, p, q)
        beta = c - count(circuit, u) - count(circuit, w) + count(b, p, q)
        assert beta >= 0
        assert 2 * beta == (
            2 * count(b, p, q)
            + 2 * n
            - count(p)
            - count(q)
            - count(mul(u, b))
            - count(mul(b, w))
        )
        total += c
        k = count(b, u, w)
        edges = 2 * n - count(u) - count(w)
        delta = 2 * k - v + edges - c
        assert delta >= 0 and delta % 2 == 0
        genus += delta // 2
        nodes.append(owners(b, p, q))
    assert total == 2 * m + 4
    assert sum(len(set(t.values())) for t in nodes) == v + 3 - r + genus
    options = [delete_leaves(b, sides, j, rng) for j in (0, 1)]
    ex, ey = (t[0] for t in options)
    removed = set(min(options, key=lambda t: t[0])[1])
    extra = r - genus - max(ex, ey)
    assert extra >= 0
    common = v - square_rank(b, sides)
    assert r - genus == ex + ey - common
    assert extra == min(ex, ey) - common
    seeds = []
    graph = {}
    for i in range(4):
        j = (i + 1) % 4
        for s in set(owners(b, sides[i]).values()):
            if (i, s) in removed:
                continue
            u, w = (i, nodes[i][s]), (j, nodes[j][s])
            graph.setdefault(u, set()).add(w)
            graph.setdefault(w, set()).add(u)
            seeds.append((i, labels[i][s], labels[j][s]))
    assert len(graph) == v + 3 - r + genus
    queue = [next(iter(graph))]
    seen = set(queue)
    for u in queue:
        queue.extend(graph[u] - seen)
        seen.update(graph[u])
    assert len(seen) == len(graph) == len(seeds) + 1 - extra
    rng.shuffle(seeds)
    recovered = restore(charts, seeds)
    for i in range(4):
        assert recovered[i] == dict(zip(labels[i], labels[(i + 1) % 4]))
    stats["states"] += 1
    stats["two trees"] += r == 0
    stats["positive genus"] += genus > 0
    stats["extra alignments"] += extra > 0
    stats["forced alignments"] += len(removed)


def positive_deficit():
    a = (2, 3, 8, 1, 6, 11, 9, 7, 10, 4, 0, 5)
    x = tuple(i ^ 1 for i in range(12))
    y = tuple((i + (1 if i % 2 else -1)) % 12 for i in range(12))
    assert [count(t) for t in (a, mul(a, x), mul(a, y), mul(a, y, x))] == [5, 3, 3, 5]
    rows = [
        (i, a[2 * i + 1] // 2, (i + 1) % 6, a[(2 * i + 2) % 12] // 2) for i in range(6)
    ]
    cycle = [1, 4, 5, 3, 0, 2, 1]
    assert {frozenset((p, q)) for _, p, _, q in rows} == {
        frozenset((i, j)) for i, j in pairwise(cycle)
    }
    killed = {0}
    for row, letter in zip((0, 3, 4, 5, 1), (4, 5, 2, 1, 3)):
        word = []
        for j, z in enumerate(rows[row]):
            if z in killed:
                continue
            w = z if j % 2 == 0 else -z
            if word and word[-1] == -w:
                word.pop()
            else:
                word.append(w)
        assert len(word) == 1 and abs(word[0]) == letter
        killed.add(letter)
    assert (
        max(
            count(mul(partial(x, e), a, partial(y, f)))
            for e, f in product(range(64), repeat=2)
        )
        == 6
    )


def main():
    positive_deficit()
    rng = Random(5107)
    stats = Counter()
    for m in (1, 3, 5, 9, 17, 41):
        n = 2 * m
        x = tuple(i ^ 1 for i in range(n))
        y = tuple((i + (1 if i % 2 else -1)) % n for i in range(n))
        for reflection in (False, True):
            if reflection:
                a = tuple((2 * (-(i % 2) - i // 2) + i % 2) % n for i in range(n))
            else:
                a = tuple((i + 2) % n if i % 2 else i for i in range(n))
            masks = (
                product(range(1 << m), repeat=2)
                if m <= 3
                else ((rng.getrandbits(m), rng.getrandbits(m)) for _ in range(64))
            )
            check(a, x, y, 0, 0, rng, stats)
            for e, f in masks:
                check(a, x, y, e, f, rng, stats)
    # A switch requiring both incidence forests to omit a cycle.
    a = (6, 0, 4, 5, 7, 3, 1, 2)
    x = tuple(i ^ 1 for i in range(8))
    y = tuple((i + (1 if i % 2 else -1)) % 8 for i in range(8))
    check(a, x, y, 3, 3, rng, stats)
    assert all(stats.values())
    print("Four-record reconstruction checked", dict(stats))


if __name__ == "__main__":
    main()
