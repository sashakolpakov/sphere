"""Finite checks for probability-levels-in-the-cubic-mother.md."""

from collections import Counter
from itertools import combinations, product
from random import Random

from verify_relative_involutions import binary_rank, compose, inverse

rng = Random(9073)
count = Counter()


def parts(vertices, edges):
    parts_by_vertex = {v: frozenset([v]) for v in vertices}
    for a, b in edges:
        if a not in parts_by_vertex or b not in parts_by_vertex:
            continue
        merged = parts_by_vertex[a] | parts_by_vertex[b]
        for v in merged:
            parts_by_vertex[v] = merged
    return parts_by_vertex


def connected(vertices, edges):
    return len(set(parts(vertices, edges).values())) == 1


def patches(k, z, paired):
    """Test all eligible sets of a fixed passing binary matrix."""
    n = len(k)
    assert binary_rank(k, z) == n
    y = compose(k, k, inverse(z), inverse(k))
    m = compose(inverse(z), k)
    if paired:
        assert y == inverse(y) and m == inverse(m)
    # Sites 0,...,n-1 are O; sites n,...,2n-1 are I.
    rows = [(i, k[i], z[i]) for i in range(n)]
    by_row = [[(i, z[i]), (n + u, u), (n + k[u], n + k[j])] for i, u, j in rows]
    links = [edge for group in by_row for edge in group]
    adj = [edge for row in rows for edge in combinations(row, 2)]
    if paired:
        links.extend((i, n + z[i]) for i in range(n))
        adj.extend(enumerate(m))
    for mask in range(1, 1 << n):
        s = {i for i in range(n) if mask >> i & 1}
        if paired and any(m[i] == i or m[i] not in s for i in s):
            continue
        sizes = [sum(i in s for i in row) for row in rows]
        if 1 in sizes or not connected(s, adj):
            continue
        a, h = sizes.count(3), sizes.count(2)
        assert 3 * len(s) == 3 * a + 2 * h and a > 0
        sites = s | {n + k[i] for i in s}
        p = parts(sites, links)
        v = set(p.values())
        g = [(p[i], p[n + k[i]]) for i in s]
        e = []
        for size, triple in zip(sizes, by_row):
            if size == 2:
                x, y = [
                    p[u if u in p else w] for u, w in triple if (u in p) != (w in p)
                ]
                e.append((x, y))
        assert connected(v, e) and connected(v, g)
        assert len(v) <= 1 + 2 * h // 3
        if paired:
            assert h % 3 == 0 and a % 2 == 0 and len(v) <= 1 + h // 3
            if h % 6:
                assert any(i == j for i, j in enumerate(m))
                count["unpaired fixed row"] += 1
            if h == 9:
                count["nine outgoing"] += 1
                assert any(i == j for i, j in g) or any(
                    (i, j) in g or (j, i) in g for i, j in e if i != j
                )
        if h <= (6 if paired else 3) and all(i != j for i, j in g):
            assert all(i == j or (i, j) in g or (j, i) in g for i, j in e)
        count["paired" if paired else "unpaired"] += 1
        count["outgoing sets"] += h > 0


def six_boundary_shapes():
    """Exhaust only the abstract simple patch graphs on at most five patches."""
    for v in range(3, 6):
        vertices = list(range(v))
        pairs = list(combinations(vertices, 2))
        for bits in product((0, 1), repeat=len(pairs)):
            g = {edge for bit, edge in zip(bits, pairs) if bit}
            if not connected(vertices, g):
                continue
            neighbours = [
                {y for x, y in g if x == i} | {x for x, y in g if y == i}
                for i in vertices
            ]
            triangles = [
                tri
                for tri in combinations(vertices, 3)
                if set(combinations(tri, 2)) <= g
            ]
            if not triangles:
                continue
            e = {
                (i, j)
                for i, j in pairs
                if (i, j) not in g and neighbours[i] & neighbours[j]
            }
            if not connected(vertices, e):
                continue
            # At v=5 all cycles must be spanned by internal triangles.
            assert v == 5
            if len(triangles) < len(g) - v + 1:
                continue
            assert len(triangles) == 1 and len(g) == 5 and len(e) == 4
            assert sorted(map(len, neighbours)) == [1, 1, 2, 3, 3]
            assert sorted(Counter(i for edge in e for i in edge).values()) == [
                1,
                1,
                2,
                2,
                2,
            ]
            count["tree shapes"] += 1

    # Check the fixed site obstruction for one and two internal rows.
    # The ab mates are p and, if needed, q. The others are ac,bc,ad,be.
    for t in (1, 2):
        ab = ["p", "q"][:t]
        mates = ab + ["ac", "bc", "ad", "be"]
        for sides in product((0, 1), repeat=len(mates)):
            side = dict(zip(mates, sides))
            at_a = {x: side[x] for x in ab + ["ac", "ad"]}
            at_b = {x: 1 - side[x] for x in ab}
            at_b.update({x: side[x] for x in ("bc", "be")})
            at_c = {x: 1 - side[x] for x in ("ac", "bc")}

            def feasible(types, links):
                rung = Counter()
                same = Counter()
                for a, b in links:
                    (same if types[a] == types[b] else rung).update([a, b])
                return (
                    max(rung.values(), default=0) <= 1
                    and max(same.values(), default=0) <= 2
                )

            if not feasible(at_c, [("ac", "bc")] * t):
                continue
            # Each of ad and be has t links to ab, allowing repeats.
            for left, right in product(product(ab, repeat=t), repeat=2):
                a = [(x, "ac") for x in ab] + [(x, "ad") for x in left]
                b = [(x, "bc") for x in ab] + [(x, "be") for x in right]
                a += [("ac", "ad")] * (3 - t)
                b += [("bc", "be")] * (3 - t)
                assert not (feasible(at_a, a) and feasible(at_b, b))
                count["site exclusions"] += 1


def reroot():
    """Weighted graph test independent of realizability by a cubic action."""
    n = rng.randrange(8, 30)
    vertices = list(range(n))
    w = [rng.randrange(1, 11) for _ in vertices]
    graph = {(rng.randrange(j), j) for j in range(1, n)}
    graph.update(edge for edge in combinations(vertices, 2) if rng.random() < 0.08)
    tree = []
    for a, b in sorted(graph, key=lambda e: -min(w[e[0]], w[e[1]])):
        if b not in parts(vertices, tree)[a]:
            tree.append((a, b))
    levels = {}
    for u in range(1, 11):
        high = [i for i in vertices if w[i] >= u]
        levels[u] = parts(high, graph)
        assert levels[u] == parts(high, tree)
    assert sum(w) - sum(min(w[i], w[j]) for i, j in tree) == sum(
        len(set(p.values())) for p in levels.values()
    )
    # Randomly mark whole level components as offering free activation.
    blocks = {block for p in levels.values() for block in p.values()}
    free = {block for block in blocks if rng.random() < 0.42}
    visited = set()
    charged = set()

    def visit(branch, r):
        assert r not in visited
        visited.add(r)
        sub = parts(branch - {r}, tree)
        for a, b in tree:
            if r not in (a, b):
                continue
            v = a if b == r else b
            if v in sub:
                enter(sub[v], r, v)

    def enter(branch, p, v):
        assert not branch & visited
        for a, b in tree:
            if (a in branch) == (b in branch):
                continue
            f, z = (a, b) if b in branch else (b, a)
            if (f, z) != (p, v):
                assert w[f] <= w[p]
                high = [z for z in branch if w[z] >= w[f]]
                assert v in parts(high, tree)[z]
                count["inherited boundaries"] += 1
        cuts = [(u, levels[u][v]) for u in range(w[p] + 1, w[v] + 1)]
        assert all(block <= branch for _, block in cuts)
        choices = [block for _, block in cuts if block in free]
        if choices:
            r = rng.choice(sorted(rng.choice(choices)))
            count["changed roots"] += r != v
        else:
            r = v
            assert charged.isdisjoint(cuts)
            charged.update(cuts)
        visit(branch, r)

    visit(frozenset(vertices), rng.choice(vertices))
    assert len(visited) == n and not any(block in free for _, block in charged)
    count["paid levels"] += len(charged)


if __name__ == "__main__":
    six_boundary_shapes()
    # Four transpositions and three fixed rows. The eight moved names give h=9.
    z = [2, 4, 0, 8, 1, 9, 5, 10, 3, 6, 7]
    m = [1, 0, 3, 2, 5, 4, 7, 6, 8, 9, 10]
    patches(compose(z, m), z, True)
    assert count["nine outgoing"]
    for _ in range(160):
        n = rng.randrange(4, 10)
        z = rng.sample(range(n), n)
        m = rng.sample(range(n), n)
        if rng.randrange(2):
            m = list(range(n))
            order = rng.sample(range(n), n)
            for a, b in zip(order[::2], order[1::2]):
                m[a], m[b] = b, a
        k = compose(z, m)
        if binary_rank(k, z) == n:
            patches(k, z, False)
            if m == inverse(m):
                patches(k, z, True)
    for _ in range(400):
        reroot()
    assert all(
        count[k] > 0
        for k in (
            "changed roots",
            "inherited boundaries",
            "site exclusions",
            "paid levels",
            "tree shapes",
            "outgoing sets",
            "unpaired",
            "paired",
            "unpaired fixed row",
        )
    )
    print(dict(count))
