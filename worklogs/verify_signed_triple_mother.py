"""Four signed triple returns, their 32 triangle lifts and the square inverse."""

from collections import defaultdict
from itertools import combinations, pairwise, product
from random import Random

from verify_dihedral_hamilton_tables import cycles, rank

BASE = range(8)
POSITIVES = (1, 2, 7)
NAMES = (0, 3, 5, 6, 15, 12, 10, 9)
ROT = ((1, 2, 3), (0, 3, 2), (3, 0, 1), (2, 1, 0))
TYPES = range(4)
PAIRS = list(combinations(TYPES, 2))


def mul(a, b):
    i, j = a % 4, b % 4
    minus = i * j != 0 and j != i % 3 + 1
    return a ^ b ^ (4 if minus else 0)


def inv(p):
    q = [0] * len(p)
    for i, t in enumerate(p):
        q[t] = i
    return tuple(q)


def edge(x, y):
    return tuple(sorted([x, y]))


def base_check():
    assert all(
        mul(mul(a, b), c) == mul(a, mul(b, c)) for a, b, c in product(BASE, repeat=3)
    )
    out = {}
    for s, t, x in product((1, -1), (1, -1), BASE):
        path = [x]
        for a, e in zip(POSITIVES, (s, t, s * t), strict=True):
            path.append(mul(path[-1], a ^ (4 if e < 0 else 0)))
        assert path[-1] == x
        key = tuple(sorted(path[:3]))
        assert key not in out
        out[key] = path
    assert len(out) == 32
    assert set(out) == {
        x for x in combinations(BASE, 3) if len({v % 4 for v in x}) == 3
    }
    return out


TRI = base_check()
EDGES = sorted({edge(u, mul(u, s)) for u, s in product(BASE, POSITIVES)})
assert len(EDGES) == 24


def transport(assignment, x, y):
    p = assignment[edge(x, y)]
    return p if x < y else inv(p)


def triangle_rows(assignment, ids, d):
    rows = []
    by_name = defaultdict(list)
    for key, path in TRI.items():
        moves = [transport(assignment, x, y) for x, y in pairwise(path)]
        a, b, c = moves
        p = {i: c[b[a[i]]] for i in range(d)}
        for orbit in cycles(p):
            row = 0
            for i in orbit:
                for (x, y), m in zip(pairwise(path), moves, strict=True):
                    j = m[i]
                    row ^= 1 << ids[edge((x, i), (y, j))]
                    i = j
            by_name[key].append(len(rows))
            rows.append(row)
    return rows, by_name


def components(sites, links):
    unseen = set(sites)
    while unseen:
        start = unseen.pop()
        part = {start}
        queue = [start]
        while queue:
            for v in links[queue.pop()]:
                if v in unseen:
                    unseen.remove(v)
                    queue.append(v)
                    part.add(v)
        yield part


def native(perms, d):
    rows = []
    names = (tuple(range(d)),) + perms
    for a, b in combinations(range(4), 2):
        p, q = names[a], inv(names[b])
        for L in cycles({i: q[p[i]] for i in range(d)}):
            w = 0
            for i in L:
                if a:
                    w ^= 1 << (a * d + i)
                if b:
                    w ^= 1 << (b * d + q[p[i]])
            rows.append(w)
    return 2 * d + 1 - rank(rows)


def check(assignment, d, expected=None):
    sites = list(product(BASE, range(d)))
    ids = {}
    graph = {t: {} for t in sites}
    for (x, y), p in assignment.items():
        label = tuple(i for i in TYPES if not (NAMES[x] ^ NAMES[y]) & (1 << i))
        for j, k in enumerate(p):
            u, v = (x, j), (y, k)
            graph[u][label] = v
            graph[v][label] = u
            ids[u, v] = len(ids)
    if len(list(components(sites, {v: g.values() for v, g in graph.items()}))) != 1:
        return None
    assert all(sorted(t) == PAIRS for t in graph.values())
    rows, by_name = triangle_rows(assignment, ids, d)
    defect = 16 * d + 1 - rank(rows)
    if expected is not None:
        assert defect == expected
    dep = []
    slack = 0
    for clique in product(*[(i, i + 4) for i in TYPES]):
        links = {
            v: [u for u in g.values() if u[0] in clique]
            for v, g in graph.items()
            if v[0] in clique
        }
        names = [r for t in combinations(sorted(clique), 3) for r in by_name[t]]
        for part in components(links, links):
            mask = sum(1 << ids[edge(u, v)] for u in part for v in links[u] if u < v)
            incident = [i for i in names if rows[i] & mask]
            test = 0
            for i in incident:
                test ^= rows[i]
            assert test == 0
            dep.append(sum(1 << i for i in incident))
            diff = len(part) // 2 + 2 - len(incident)
            assert diff >= 0
            slack += diff
    assert rank(dep) == len(dep) - 1
    assert slack == 2 * (16 * d + len(dep) - len(rows)) <= 2 * defect

    # Reconstruct the type assignment and binary names along squares.
    known = {sites[0]: NAMES[sites[0][0]]}
    queue = [sites[0]]
    while queue:
        u = queue.pop()
        for (i, j), v in graph[u].items():
            o = ROT[i]
            k = o[(o.index(j) + 1) % 3]
            assert k != j and j == ROT[k][(ROT[k].index(i) + 1) % 3]
            val = known[u] ^ 15 ^ (1 << i) ^ (1 << j)
            assert val == NAMES[v[0]]
            if v not in known:
                known[v] = val
                queue.append(v)
            assert known[v] == val
    assert len(known) == 8 * d
    h = 0
    planar = True
    for i, o in enumerate(ROT):
        g = {u: [t[edge(i, j)] for j in o] for u, t in graph.items()}
        for part in components(sites, g):
            nxt = {(u, j): (g[u][j], (j + 1) % 3) for u in part for j in range(3)}
            f = len(list(cycles(nxt)))
            h += 1
            planar &= f == len(part) // 2 + 2
    if not defect:
        assert planar
    sq = []
    for v in sites:
        for (i, j), u in graph[v].items():
            if u < v:
                continue
            sq.append(
                sum(1 << (4 * (x * d + t) + s) for (x, t), s in product((u, v), (i, j)))
            )
    assert len(sq) == 24 * d
    sd = 24 * d + 1 - h - rank(sq)
    assert 0 <= sd <= defect
    if planar:
        assert sd == defect
    return defect


if __name__ == "__main__":
    rng = Random(1934)
    count = passes = 0
    for d in range(1, 9):
        identity = tuple(range(d))
        long = identity[1:] + identity[:1]

        def perm(d=d):
            return tuple(rng.sample(range(d), d))

        for i in range(12):
            perms = (long, identity, identity) if i == 0 else (long, perm(), perm())
            assignment = dict.fromkeys(EDGES, identity)
            for j, p in enumerate(perms):
                assignment[0, j + 1] = p
            for a, expected in [
                (assignment, native(perms, d)),
                ({e: perm() for e in EDGES}, None),
            ]:
                result = check(a, d, expected)
                if result is not None:
                    count += 1
                    passes += int(not result)
    assert passes >= 8
    print(
        f"{count} connected lifts, {passes} binary passes. Four words and 32 triangles checked."
    )
