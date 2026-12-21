"""Check both hidden forests and the final mixed joins without a merge schedule.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_separate_crossing_closure.py
"""

from collections import Counter, defaultdict
from random import Random

from verify_cross_label_components import Forest
from verify_independent_crossing_forests import (
    chart,
    check_map,
    inputs,
    internal_pairs,
    matching,
    transports,
    trees,
)
from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_second_crossing_joins import rows

RNG = Random(475)
STATS = Counter()


def closure(n, w, initial, hexes, color):
    uf = Forest(range(n))
    for i, j in enumerate(w):
        uf.join(i, j)
    for x, y in initial:
        assert uf.join(x // 10, y // 10)

    def internal(x, y):
        return uf.root(x // 10) == uf.root(y // 10)

    chosen, rounds = set(), 0
    while True:
        candidates = []
        for h in hexes:
            edges = [(h[j], h[(j + 1) % 6]) for j in range(color, 6, 2)]
            outer = [e for e in edges if not internal(*e)]
            if len(outer) == 1:
                candidates.append(outer[0])
        if not candidates:
            break
        RNG.shuffle(candidates)
        for x, y in candidates:
            if uf.join(x // 10, y // 10):
                chosen.add((x, y))
        rounds += 1
    STATS[f"depth {rounds}"] += 1
    return chosen, internal


def routes(rotation, forest, contacts):
    """Materialize the partial-forest decoder's local paths for checking.

    This expands the compressed lists tested in verify_partly_visible_schreier_forest.
    Tokens have only edge-local numbers. No remote port is supplied by a query.
    """
    verts = {x: v for v, orbit in enumerate(cycles(rotation)) for x in orbit}
    edges = defaultdict(list)
    for x, y in forest:
        edges[verts[x]].append((x, y))
        edges[verts[y]].append((y, x))
    up, depth = {}, {}
    for root in set(verts.values()):
        if root in depth:
            continue
        depth[root] = 0
        todo = [root]
        for v in todo:
            for x, y in edges[v]:
                u = verts[y]
                if u not in depth:
                    depth[u] = depth[v] + 1
                    up[u] = (y, x)
                    todo.append(u)
    turn = {}
    count = Counter()
    for x, y in contacts:
        a, b = (x, 0), (y, 0)
        while verts[a[0]] != verts[b[0]]:
            if depth[verts[a[0]]] < depth[verts[b[0]]]:
                a, b = b, a
            p, q = up[verts[a[0]]]
            count[p] += 1
            turn[a] = (p, count[p])
            turn[p, count[p]] = a
            a = (q, count[p])
        turn[a] = b
        turn[b] = a
    return turn


def query(turn, visible, port):
    x, k = turn[port, 0]
    while k:
        if x not in visible:
            return None
        x, k = turn[visible[x], k]
    return x


def replay(native, initial, starts, turn):
    """Receiver has the other colour's slots, but no partner on a hidden edge."""
    visible = {x: y for p, q in initial for x, y in ((p, q), (q, p))}
    while starts:
        progress = False
        for x in sorted(starts):
            t = native[x]
            for _ in range(2):
                t = query(turn, visible, t)
                if t is None:
                    STATS["blocked"] += 1
                    break
                t = native[t]
            else:
                assert x not in visible and t not in visible
                assert t % 10 == (x % 10 + 1) % 6
                visible[x], visible[t] = t, x
                starts.remove(x)
                STATS["installed"] += 1
                progress = True
        assert progress
    for x, k in turn:
        if k == 0:
            visible[x] = query(turn, visible, x)
            assert visible[x] is not None
    return visible


def check(k, z, c, initial=()):
    n = len(k)
    y = mul(k, inv(c))
    assert mul(k, k) == mul(y, k, z)
    d, w = inv(y), mul(inv(y), z)
    hexes = [[10 * i + j for j, i in enumerate(h)] for h in rows(y, z, k, c)]
    rotation = from_cycles(
        [
            [
                10 * t + j if j != 8 else 10 * w[t] + 8
                for t in orbit
                for j in (6, 1, 4, 3, 2, 5, 9, 8, 0, 7)
            ]
            for orbit in cycles(w)
        ]
    )
    pairs = [
        [(h[j], h[(j + 1) % 6]) for h in hexes for j in range(color, 6, 2)]
        for color in range(2)
    ]
    native = [matching(10 * n, pp) for pp in pairs]
    zinv = inv(z)
    for t in range(n):
        for a, b in ((2, 3), (5, 4), (0, 1)):
            assert native[0][10 * t + a] == 10 * c[t] + b
        assert native[1][10 * t + 3] == 10 * d[t] + 4
        assert native[1][10 * t + 2] == 10 * d[t] + 1
        assert native[1][10 * t + 5] == 10 * zinv[t]

    tables = [{}, {}]
    steps = defaultdict(list)
    for color in range(2):
        check_map(rotation, matching(10 * n, pairs[color] + list(initial)))
        chosen, inside = closure(n, w, initial, hexes, color)
        forest = set(initial) | chosen
        contacts = {e for e in pairs[color] if inside(*e) and e not in chosen}
        contour = mul(rotation, matching(10 * n, forest))
        chords = matching(10 * n, contacts)
        check_map(contour, chords)
        internal_pairs(contour, chords)
        turn = routes(rotation, forest, contacts)
        lookup = replay(native[1 - color], initial, {x for x, _ in chosen}, turn)
        assert all(
            lookup[u] == v for a, b in contacts | forest for u, v in ((a, b), (b, a))
        )
        tables[color] = lookup
        for x, y0 in forest:
            steps[x // 10].append((x % 10, y0 // 10))
            steps[y0 // 10].append((y0 % 10, x // 10))

    def half(start, delta, color):
        x = native[color][start]
        assert x % 10 == (start % 10 + delta) % 6
        x = tables[1 - color][x]
        return native[color][x]

    for h in hexes:
        for s in range(3):
            # From s to s+3 the middle turns are at s+1 and s-2.
            if h[s + 1] not in tables[1 - s % 2] or h[s - 1] not in tables[s % 2]:
                continue
            for j in (s, s + 3):
                for col in range(2):
                    got = half(h[j], 1 if col == j % 2 else -1, col)
                    assert got == h[(j + 3) % 6]
                steps[h[j] // 10].append((10 + j, h[(j + 3) % 6] // 10))
            STATS["mixed joins tested"] += 1
    for i, t in enumerate(w):
        steps[i].append((16, t))
    # Rename the directed port tables independently and give one root per component.
    p = RNG.sample(range(n), n)
    left = {p[i]: {j: p[b] for j, b in row} for i, row in steps.items()}
    right = {i: dict(row) for i, row in steps.items()}
    found = {}
    for i in range(n):
        if p[i] in found:
            continue
        STATS[
            "roots with initial forest" if initial else "roots without initial forest"
        ] += 1
        queue = [(p[i], i)]
        for x, y0 in queue:
            if x in found:
                assert found[x] == y0
                continue
            found[x] = y0
            queue.extend((u, right[y0][j]) for j, u in left[x].items())
    assert tuple(found[j] for j in range(n)) == inv(p)
    STATS["systems"] += 1


if __name__ == "__main__":
    check((1, 3, 4, 0, 2, 5), (0, 2, 1, 4, 5, 3), (2, 1, 5, 4, 3, 0))
    for d0 in (4, 5):
        b, c0 = transports(inputs(d0))
        k0, z0, u, g, o = chart(b, c0)
        check(k0, z0, c0)
        for _ in range(3):
            letters, relators = trees(k0, u, g)
            initial = {(10 * i + 7, 10 * c0[i] + 6) for i in letters}
            initial.update((10 * k0[i] + 9, 10 * c0[i] + 8) for i in relators)
            check(k0, z0, c0, initial)
    assert STATS["blocked"] and STATS["depth 5"]
    assert STATS["roots with initial forest"] == 6
    print(dict(sorted(STATS.items())))
