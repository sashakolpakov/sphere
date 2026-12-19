"""Transport, alternating words, square cuts and recovery of the four colours.

Run python3 -B worklogs/verify_common_cube_colours.py.
"""

from collections import Counter
from itertools import combinations
from random import Random

from verify_paired_cube_returns import auxiliary, components, elimination, packets, perm

E, F = packets(1)
COLOURS = set(range(12))
TURNS = [(i, r[i]) for r in (E, F) for i in sorted(COLOURS)]


def pieces(vertices, pairs):
    adj = {v: [] for v in vertices}
    for a, b in pairs:
        adj[a].append(b)
        adj[b].append(a)
    unseen = set(adj)
    result = []
    while unseen:
        todo = [min(unseen)]
        unseen.remove(todo[0])
        for v in todo:
            for u in adj[v]:
                if u in unseen:
                    unseen.remove(u)
                    todo.append(u)
        result.append(set(todo))
    return result


def directions():
    for candidate in combinations(range(12), 4):
        i = set(candidate)
        if any(x in i and y in i for x, y in TURNS):
            continue
        parts = pieces(
            COLOURS - i, [(x, y) for x, y in TURNS if x not in i and y not in i]
        )
        if len(parts) == 2:
            a, b = parts
            assert len(a) == len(b) == 4
            return i, a, b
    raise AssertionError


I, P, Q = directions()


def transport(x, y):
    names = {x: y}
    todo = [x]
    for i in todo:
        for r in (E, F):
            if r[i] not in names:
                names[r[i]] = r[names[i]]
                todo.append(r[i])
            assert names[r[i]] == r[names[i]]
    return tuple(names[i] for i in range(12))


def normalize(sigma, doubled):
    """Traverse the labelled graph from packet zero using the regular action."""
    k = len(sigma) // 12
    names = {0: perm(12)}
    todo = [0]
    edges = []
    for a in todo:
        for i in range(12):
            site = 12 * (a % k) + i
            if sigma[site] == site:
                continue
            b, j = divmod(sigma[site], 12)
            if doubled and a < k:
                b += k
            expected = transport(j, names[a][i])
            if b not in names:
                todo.append(b)
                names[b] = expected
            assert names[b] == expected
            if a < b:
                edges.append((a, b, names[a][i]))
    assert len(todo) == k * (1 + doubled)
    return edges


def words(n, edges):
    # The edge index is the letter, independent of any tree choice.
    rels = []
    for c, d in TURNS:
        selected = [a for a, (_, _, t) in enumerate(edges) if t in (c, d)]
        adj = [[] for _ in range(n)]
        for a in selected:
            v, w, _ = edges[a]
            adj[v].append((a, w))
            adj[w].append((a, v))
        for part in pieces(range(n), [edges[a][:2] for a in selected]):
            if all(len(adj[v]) == 2 for v in part):
                rels.append(sorted({a for v in part for a, _ in adj[v]}))
    return rels


def planar_part(part, selected, order, edges, rels):
    if not selected:
        return True
    # Vertex parity is the bipartition in the generated examples.
    darts = {}
    for v in part:
        around = sorted(
            (a for a in selected if v in edges[a][:2]),
            key=lambda a: order.index(edges[a][2]),
            reverse=bool(v % 2),
        )
        for a, b in zip(around, around[1:] + around[:1]):
            x, y, _ = edges[a]
            darts[x + y - v, a] = (v, b)
    faces = []
    while darts:
        key = next(iter(darts))
        face = []
        while key in darts:
            face.append(key[1])
            key = darts.pop(key)
        faces.append(sorted(face))
    imposed = [w for w in rels if w[0] in selected]
    assert all(w in faces for w in imposed)
    return (
        len(faces) == len(selected) - len(part) + 2 and len(faces) - len(imposed) <= 1
    )


def tree_criterion(n, edges, rels, stats):
    deleted = {a for a, (_, _, t) in enumerate(edges) if t in I}
    surviving = pieces(
        range(n), [edge[:2] for a, edge in enumerate(edges) if a not in deleted]
    )
    owner = {v: i for i, h in enumerate(surviving) for v in h}
    links = []
    ports = {}
    for w in rels:
        if deleted.intersection(w):
            assert len(w) == 4
            x, y = sorted(deleted.intersection(w))
            links.append((x, y))
            for a in set(w) - deleted:
                v, u, c = edges[a]
                ports[v, edges[x][2], c] = u
                ports[u, edges[x][2], c] = v
    carriers = pieces(deleted, links)
    if len(carriers) + 1 != len(surviving):
        return False
    recovered = []
    for h in carriers:
        # Use only one matched seed and the local marks.
        a, b, c = edges[min(h)]
        assert owner[a] != owner[b]
        paired = {a: b}
        todo = [a]
        for v in todo:
            w = paired[v]
            recovered.append((min(v, w), max(v, w), c))
            for j in P | Q:
                if (v, c, j) in ports:
                    x, y = ports[v, c, j], ports[w, c, j]
                    if x not in paired:
                        paired[x] = y
                        todo.append(x)
                    assert paired[x] == y
        assert len(paired) == len(h)
    assert sorted(recovered) == sorted(edges[a] for a in deleted)
    stats["matched edges recovered"] += len(deleted)
    for block in surviving:
        count = 0
        for family in (P, Q):
            order = [min(family)]
            while len(order) < 4:
                order.append(
                    next(
                        x
                        for x in family - set(order)
                        if (x, order[-1]) in TURNS or (order[-1], x) in TURNS
                    )
                )
            sub = [a for a, (v, _, c) in enumerate(edges) if v in block and c in family]
            for part in pieces(block, [edges[a][:2] for a in sub]):
                count += 1
                selected = {a for a in sub if edges[a][0] in part}
                if not planar_part(part, selected, order, edges, rels):
                    return False
        if count != len(block) + 1:
            return False
    return True


def check(n, edges, rng, stats):
    assert components(range(n), [e[:2] for e in edges]) == (1, 1)
    assert all(a < b and a % 2 != b % 2 for a, b, _ in edges)
    gauge = [transport(0, rng.randrange(12)) if v else perm(12) for v in range(n)]
    pairs = [(12 * a + gauge[a][c], 12 * b + gauge[b][c]) for a, b, c in edges]
    sigma = perm(12 * n, *pairs)
    assert sorted(normalize(sigma, False)) == sorted(edges)
    label = {v: z for i, (x, y) in enumerate(pairs, 1) for v, z in ((x, i), (y, -i))}
    raw = [
        sorted(abs(x) - 1 for x in w)
        for r in packets(n)
        for w in auxiliary(r, sigma, label)[1]
    ]
    rels = words(n, edges)
    assert sorted(raw) == sorted(rels)
    stats["common names"] += 1
    if any(len(w) != 4 and any(edges[a][2] in I for a in w) for w in rels):
        return
    rank, _ = elimination([[1 + i for i in w] for w in rels])
    passing = rank == len(edges) - n + 1
    assert passing == tree_criterion(n, edges, rels, stats)
    stats["square criterion"] += 1
    stats["binary passes on projection"] += passing


def main():
    stats = Counter()
    rng = Random(844)
    # A free parity action with nontrivial transport downstairs.
    s = perm(12, (0, 4), (1, 6), (2, 8), (3, 10), (5, 11), (7, 9))
    assert len(normalize(s, True)) == 12
    i = min(I)
    x, y = sorted(j for j in P if (i, j) in TURNS or (j, i) in TURNS)
    z = next(j for j in Q if (i, j) in TURNS or (j, i) in TURNS)
    for n in (2, 4, 6, 8):
        # Two copies of a long polygon joined by one whole cycle of squares.
        edges = [(v, v + n + 1, i) for v in range(n)]
        for v in range(n):
            for offset in (0, n + 1):
                a, b = sorted((v + offset, (v + 1) % n + offset))
                edges.append((a, b, x if v % 2 else y))

        # Exchange the final two site names to remove the unused middle site.
        def cut(v, n=n):
            return n if v == 2 * n else v

        check(
            2 * n,
            [(min(cut(a), cut(b)), max(cut(a), cut(b)), c) for a, b, c in edges],
            rng,
            stats,
        )
    # A link path alternating between the two surviving families.
    check(
        6,
        [(0, 1, i), (2, 3, i), (4, 5, i), (0, 3, x), (1, 2, x), (2, 5, z), (3, 4, z)],
        rng,
        stats,
    )
    for n in (2, 4, 6, 8):
        for _ in range(140):
            occupied = [set() for _ in range(n)]
            edges = []
            for a in range(n - 1):
                c = rng.choice(sorted(COLOURS - occupied[a]))
                occupied[a].add(c)
                occupied[a + 1].add(c)
                edges.append((a, a + 1, c))
            for _ in range(rng.randrange(10)):
                u, v = sorted((rng.randrange(0, n, 2), rng.randrange(1, n, 2)))
                if candidates := sorted(COLOURS - occupied[u] - occupied[v]):
                    c = rng.choice(candidates)
                    occupied[u].add(c)
                    occupied[v].add(c)
                    edges.append((u, v, c))
            check(n, edges, rng, stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
