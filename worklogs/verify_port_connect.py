"""Check the edge coordinates, cuts at dependencies, and site connectivity."""

from collections import Counter
from itertools import combinations, pairwise
from random import Random

from verify_residue_complements import cycles, from_cycles, inv, mul


def rank(rows):
    pivots = {}
    for v in rows:
        while v:
            i = v.bit_length()
            if i not in pivots:
                pivots[i] = v
                break
            v ^= pivots[i]
    return len(pivots)


def coord(perm):
    return {v: j for j, row in enumerate(cycles(perm)) for v in row}


def tree(coords, edges, own):
    # From each root store the ordered list of (pair, departure, arrival).
    n = len(set(coords.values()))
    assert n == len(own) + 1
    adj = [[] for _ in range(n)]
    for e in own:
        i, j = edges[e]
        adj[coords[i]].append((e, i, j))
        adj[coords[j]].append((e, j, i))
    paths = {}
    for r in range(n):
        todo = [r]
        paths[r, r] = []
        for i in todo:
            for edge in adj[i]:
                j = coords[edge[2]]
                if (r, j) not in paths:
                    todo.append(j)
                    paths[r, j] = paths[r, i] + [edge]
        if len(todo) != n:
            return None
    return paths


def components(deps):
    reach = [set(row) | {e} for e, row in enumerate(deps)]
    for i, row in enumerate(reach):
        for s in reach:
            if i in s:
                s.update(row)
    pending = set(range(len(reach)))
    while pending:
        i = min(pending, key=lambda e: len(reach[e]))
        comp = {j for j in pending if i in reach[j] and j in reach[i]}
        assert comp == pending & reach[i]
        pending -= comp
        yield comp


def check(a, b, c, counts):
    edges = cycles(c)
    q = len(edges)
    assert all(len(e) == 2 for e in edges)
    assert len(cycles(a)) + len(cycles(b)) == q + 2
    assert len(cycles(mul(a, inv(b)))) == q
    for p in (a, b):
        assert len(cycles(p)) + len(cycles(mul(p, c))) == q + 2
    banks = [coord(a), coord(b)]
    # Matrix in vertex coordinates pinned at vertex 0 on each bank.
    t = len(cycles(a)) - 1

    def col(x):
        return 0 if x == 0 else 1 << (x - 1)

    raw = [
        col(l[i]) ^ col(l[j]) ^ ((col(r[i]) ^ col(r[j])) << t)
        for i, j in edges
        for l, r in [banks]
    ]
    assert rank(raw) == q
    good = 0
    for sel in combinations(range(q), t):
        own = [set(sel), set(range(q)) - set(sel)]
        paths = [tree(bank, edges, s) for bank, s in zip(banks, own)]
        if None in paths:
            continue
        good += 1
        counts["tree pairs"] += 1
        routes = []
        sides = []
        for e, (i, j) in enumerate(edges):
            k = int(e in own[0])
            sides.append(k)
            routes.append(paths[k][banks[k][i], banks[k][j]])
        deps = [{f for f, _, _ in route} for route in routes]
        matrix = [sum(1 << f for f in row | {e}) for e, row in enumerate(deps)]
        # Invert the tree-gradient maps by summing on paths from vertex 0.
        transform = [
            sum(1 << f for f, _, _ in rows[0, v])
            for k, rows in enumerate(paths)
            for v in range(1, len(own[k]) + 1)
        ]
        assert rank(transform) == q
        for i, row in enumerate(raw):
            new = 0
            for j, values in enumerate(transform):
                if row & (1 << j):
                    new ^= values
            assert new == matrix[i]
        earlier = set()
        for comp in components(deps):
            m = len(comp)
            counts["components"] += 1
            counts["largest"] = max(m, counts["largest"])
            mask = sum(1 << f for f in comp)
            assert rank([matrix[f] & mask for f in comp]) == m
            sites = {v for f in comp for v in edges[f]}
            labels = {v: v for v in sites}
            witnesses = []
            for e in comp:
                k = sides[e]
                bank = banks[k]
                i, j = edges[e]
                assert deps[e] <= earlier | comp
                # Consecutive terminals in this list alternate between
                # the ends of a stretch and the two sides of a cut.
                cuts = (
                    [(e, j, i)] + [w for w in routes[e] if w[0] in comp] + [(e, j, i)]
                )
                parity = 0
                for (_, _, u), (_, v, _) in pairwise(cuts):
                    assert u in sites and v in sites
                    stretch = paths[k][bank[u], bank[v]]
                    assert all(f in earlier for f, _, _ in stretch)
                    counts["nonempty stretches"] += bool(stretch)
                    parity ^= 1 << u ^ 1 << v
                    x, y = labels[u], labels[v]
                    if x != y:
                        labels = {h: x if t == y else t for h, t in labels.items()}
                        witnesses.append((u, v, stretch))
                # Site coboundary of each link sum equals the projected row
                # with each pair column repeated at both of its sites.
                assert parity == sum(
                    1 << u for f in comp if matrix[e] & (1 << f) for u in edges[f]
                )
            assert len(set(labels.values())) == 1
            assert len(witnesses) == 2 * m - 1
            counts["tree links"] += len(witnesses)
            earlier.update(comp)
        assert len(earlier) == q
    assert good % 2


def split(a, b, c, i):
    # Split the vertex at the single site i, inserting one pair forced
    # by equality on the opposite bank. The new pair is an earlier block.
    u, v = len(c), len(c) + 1
    x = list(a) + [i, a[i]]
    x[a.index(i)] = v
    x[i] = u
    y = list(b) + [v, b[i]]
    y[i] = u
    return tuple(x), tuple(y), c + (v, u)


def main():
    counts = Counter()
    a = from_cycles([(0, 1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11)])
    b = from_cycles([(0, 6), (1, 7, 11, 5), (2, 9), (3, 4, 10, 8)])
    c = from_cycles([(0, 4), (1, 9), (2, 10), (3, 11), (5, 8), (6, 7)])
    check(a, b, c, counts)
    rng = Random(427)
    for _ in range(12):
        a1, b1, c1 = a, b, c
        for _ in range(6):
            a1, b1, c1 = split(a1, b1, c1, rng.randrange(len(c1)))
            if rng.getrandbits(1):
                a1, b1 = b1, a1
        check(a1, b1, c1, counts)
    assert counts["nonempty stretches"] and counts["largest"] > 1
    print(dict(counts))


if __name__ == "__main__":
    main()
