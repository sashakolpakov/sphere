"""Check the ladder correspondence, two ranks and affine bridge inequality."""

from collections import Counter
from itertools import combinations
from random import Random

from verify_hexagon_strips import flags
from verify_ordering_the_faces import a, action, rings
from verify_residue_complements import cycles

ONE = (1, 0)


def mul(g, h):
    x, y = g
    return x * h[0] % 7, (y + x * h[1]) % 7


def inv(g):
    x, y = g
    return pow(x, -1, 7), -y * pow(x, -1, 7) % 7


def rank(rows, p):
    pivots = {}
    for row in rows:
        d = {i: x % p for i, x in row.items() if x % p}
        while d:
            i = min(d)
            if i not in pivots:
                pivots[i] = {j: x * pow(d[i], -1, p) % p for j, x in d.items()}
                break
            k = d[i]
            for j, x in pivots[i].items():
                d[j] = (d.get(j, 0) - k * x) % p
                if not d[j]:
                    del d[j]
    return len(pivots)


class Forest:
    def __init__(self):
        self.parent = {}

    def root(self, x):
        if self.parent.setdefault(x, x) != x:
            self.parent[x] = self.root(self.parent[x])
        return self.parent[x]

    def join(self, x, y):
        x, y = self.root(x), self.root(y)
        self.parent[x] = y
        return x != y


def small(n):
    packets = (
        [((-1) ** i, tuple(j for j in range(5) if i != j), 0, 0) for i in range(5)]
        if n == 5
        else [(s, tuple(range(4)), 0, 0) for s in (1, -1)]
    )
    mates = {}
    for i, (_, t, _, _) in enumerate(packets):
        for h in combinations(t, 3):
            j = next(
                j
                for j, (_, t2, _, _) in enumerate(packets)
                if i != j and set(h) <= set(t2)
            )
            mates[i, frozenset(h)] = j, frozenset(h)
    u, v = flags(packets, mates)
    ids = {x: i for i, x in enumerate(u)}
    return tuple(ids[y] for y in u.values()), tuple(ids[y] for y in v.values())


def prepare(u, v):
    sites = range(len(u))
    sigma = tuple(u[x] for x in v)
    B = tuple(v[a(x)] for x in sites)
    corners = cycles(tuple(u[a(i)] for i in sites))
    C = {i: j for j, w in enumerate(corners) for i in w}
    owners = {x: j for j, row in enumerate(rings(u, v)) for i in row for x in (i, u[i])}
    ids = Forest()
    for i in sites:
        ids.join(C[i], C[B[i]])
    vertex = {i: -1 - ids.root(C[i]) for i in sites}
    E = len(set(owners.values()))
    assert E == len(sites) // 12 + len(set(vertex.values()))
    R, labels, fixed, mates = {}, {}, {}, {}
    for i in sites:
        j = B[i]
        assert B[j] == i and sigma[j] == u[a(i)]
        f = len(corners) + min(i // 3, j // 3)
        s = 1 if i // 3 < j // 3 else -1
        ends = (i // 12, j // 12)[::s]
        assert R.setdefault(f, ends) == ends
        t = i // 12, vertex[i]
        assert R.setdefault(C[i], t) == t
        labels[3 * i], labels[3 * i + 1], labels[3 * i + 2] = (
            (f, s),
            (C[j], 1),
            (C[i], -1),
        )
        fixed[3 * i] = 3 * v[i]
        fixed[3 * i + 1], fixed[3 * sigma[i] + 2] = 3 * sigma[i] + 2, 3 * i + 1
        for k in range(3):
            mates[3 * i + k] = 3 * j + (-k) % 3
    assert set(Counter(x for x, s in labels.values()).values()) == {6}
    for p, (x, s) in labels.items():
        assert labels[fixed[p]] == labels[mates[p]] == (x, -s)
    return R, owners, vertex, fixed, mates, labels


def k4_free(fixed, sites):
    adj = {i: set() for i in sites}
    for p, q in fixed.items():
        i, j = p // 3, q // 3
        if i in adj and i != j:
            adj[i].add(j)
    while adj:
        i = next((i for i, w in adj.items() if len(w) < 3), None)
        if i is None:
            return False
        w = adj.pop(i)
        for j in w:
            adj[j].discard(i)
            adj[j].update(w - {j})
    return True


def columns(fixed, mates):
    symbol = {}
    for p in fixed:
        if p in symbol:
            continue
        q = p
        while q not in symbol:
            symbol[q], symbol[mates[q]] = p + 1, -p - 1
            q = fixed[mates[q]]
        assert q == p
    return symbol


def row(word, symbols, keep):
    ans = Counter()
    for p in word:
        x = symbols[p]
        if abs(x) in keep:
            ans[abs(x)] += 1 if x > 0 else -1
    return ans


def cost(rot, fixed, mates, owners, val, omitted):
    # Recompute from physical circuits, splitting histories on bridges.
    ids = Forest()
    sy = columns(fixed, mates)
    allvars = set(map(abs, sy.values()))
    active = {abs(sy[p]) for p in fixed if val[p] != ONE}
    rows = []
    valid = []
    beta = 0
    for i, w in rot.items():
        j = mates[w[0]] // 3
        assert i != j and all(mates[p] // 3 == j for p in w)
        other = rot[j]
        start = other.index(mates[w[0]])
        assert all(mates[p] == other[(start - t) % len(w)] for t, p in enumerate(w))
        if i < j:
            beta += not ids.join(owners[i], owners[j])
            rows.append(row(w, sy, allvars))
            if i not in omitted:
                valid.append(row(w, sy, active))
        h = ONE
        for p in w:
            assert val[fixed[p]] == val[mates[p]] == inv(val[p])
            h = mul(h, val[p])
        assert h == ONE or i in omitted
    for p in (2, 3):
        assert rank(rows, p) == beta
    nu = len(active) - rank(valid, 2)
    groups = {}
    for p in fixed:
        x, y = val[p]
        groups.setdefault(ids.root(owners[p // 3]), []).append({0: 1 - x, 1: y})
    return sum(rank(w, 7) for w in groups.values()) - nu


def simplify(fixed, mates, owners, val, omitted, protected, stats):
    rot = {i: [3 * i + k for k in range(3) if 3 * i + k in fixed] for i in owners}

    def drop(dead, wires):
        nonlocal rot, fixed, mates
        bypass = {a: b for x, y in wires for a, b in ((x, y), (y, x))}
        nxt = {}
        for p, q in fixed.items():
            if p not in dead:
                while q in bypass:
                    q = fixed[bypass[q]]
                assert q not in dead
                nxt[p] = q
        fixed = nxt
        mates = {p: mates[p] for p in fixed}
        rot = {i: list(filter(fixed.__contains__, w)) for i, w in rot.items()}

    def trim():
        nonlocal rot
        rot = {i: w for i, w in rot.items() if w}

    trim()
    initial = cost(rot, fixed, mates, owners, val, omitted)
    before = initial
    while todo := [i for i in rot if owners[i] not in protected]:
        i = min(
            todo, key=lambda i: (len(rot[i]), all(fixed[p] // 3 != i for p in rot[i]))
        )
        w = rot[i]
        j = mates[w[0]] // 3
        assert i not in omitted and j not in omitted
        stops = [p for p in w if fixed[p] // 3 != i]
        sy = columns(fixed, mates)
        if len(stops) == 1:
            stats["single or loop"] += 1
            t = abs(sy[stops[0]])
            assert val[stops[0]] == ONE
            drop({p for p, x in sy.items() if abs(x) == t}, [])
        elif len(w) == 2:
            stats["bridge" if sy[w[0]] == -sy[w[1]] else "merge"] += 1
            drop(set(w + rot[j]), [w, rot[j]])
        else:
            digon = None
            for i in todo:
                for k in range(3):
                    a0, a1, a2 = rot[i][k:] + rot[i][:k]
                    b1, b2 = fixed[a1], fixed[a2]
                    j = b1 // 3
                    if j != b2 // 3 or j == i:
                        continue
                    l = rot[j].index(b1)
                    if rot[j][l - 1] == b2:
                        digon = (a0, a1, a2, rot[j][(l + 1) % 3], b1, b2)
                        break
                if digon:
                    break
            assert digon
            a0, a1, a2, b0, b1, b2 = digon
            if mates[a0] // 3 == b0 // 3:
                assert mates[a0] == b0 and mates[a1] == b1 and mates[a2] == b2
                stats["private"] += 1
            else:
                stats["splice bridge" if sy[a0] == -sy[b0] else "splice merge"] += 1
                for x, y in ((a0, b0), (a1, b1), (a2, b2)):
                    u, v = mates[x], mates[y]
                    mates[u], mates[v] = v, u
            drop(set(digon), [(a0, b0)])
        trim()
        after = cost(rot, fixed, mates, owners, val, omitted)
        assert before <= after
        before = after
    assert 2 * initial <= 3 * len(rot)


def check(action, rng, stats, static=False):
    R, owners, vertex, A, B, labels = prepare(*action)
    order = list(R)
    rng.shuffle(order)
    forest = Forest()
    tree = {i for i in order if forest.join(*R[i])}
    assert len(tree) == len(set(owners.values())) - 1
    for H in (tree, set(order[: len(tree) + 2])):
        ids = Forest()
        beta = sum(not ids.join(*R[i]) for i in H)
        kept = set(R) - H
        signed = {p: (x + 1) * s for p, (x, s) in labels.items()}
        allowed = {x + 1 for x in kept}
        rows = [
            row(list(range(3 * i, 3 * i + 3)), signed, allowed)
            for i in owners
            if 3 * i < B[3 * i]
        ]
        for q in (2, 3):
            assert len(rows) - rank(rows, q) == len(tree) + beta
    if static:
        return
    fixed = {p: q for p, q in A.items() if labels[p][0] not in tree}
    mates = {p: B[p] for p in fixed}
    bad = {
        e
        for e in set(owners.values())
        if not k4_free(fixed, [i for i in owners if owners[i] == e])
    }
    for x in (None, min(vertex.values())):
        omitted = {i for i in owners if vertex[i] == x}
        protected = bad | {owners[i] for i in omitted}
        values = {
            i: (rng.randrange(1, 7), rng.randrange(7)) if t == x else ONE
            for i, (s, t) in R.items()
        }
        gauge = {0: ONE}
        while len(gauge) <= len(tree):
            for i in tree:
                t, u = R[i]
                if t in gauge:
                    gauge[u] = mul(inv(values[i]), gauge[t])
                elif u in gauge:
                    gauge[t] = mul(values[i], gauge[u])
        chosen = {
            i: mul(inv(gauge[t]), mul(values[i], gauge[u])) for i, (t, u) in R.items()
        }
        assert all(chosen[i] == ONE for i in tree)
        val = {
            p: chosen[i] if s == 1 else inv(chosen[i]) for p, (i, s) in labels.items()
        }
        simplify(fixed, mates, owners, val, omitted, protected, stats)


def doubled(pairs, stats):
    # Two plane copies of a cycle with every other link doubled.
    # Index the links at alternate sites in opposite cyclic orders.
    size = 2 * pairs
    owners = {i: i // size for i in range(2 * size)}
    fixed, mates, val = {}, {}, {}

    def port(i, j):
        return 3 * i + (-j if (i % 2) ^ owners[i] else j) % 3

    def link(i, j, k, v):
        p, q = port(i, k), port(j, k)
        fixed[p], fixed[q] = q, p
        val[p], val[q] = v, inv(v)

    for i, owner in owners.items():
        for k in range(3):
            mates[port(i, k)] = port((i + size) % (2 * size), k)
        if i % 2:
            continue
        u, v = (3, 1), (2, 3)
        a, b, c = inv(mul(u, v)), u, v
        values = (a, b, c) if not owner else tuple(map(inv, (a, b, c)))
        link(i, owner * size + (i - 1) % size, 0, values[0])
        link(i, i + 1, 1, values[1])
        link(i, i + 1, 2, values[2])
    simplify(fixed, mates, owners, val, set(), set(), stats)


if __name__ == "__main__":
    alpha = 3
    assert (1 + alpha * alpha) % 7 == alpha
    a0, b0 = (alpha, 0), (alpha, 1)
    assert mul(a0, mul(b0, a0)) == mul(b0, mul(a0, b0))
    rng = Random(131)
    stats = Counter()
    for n in (2, 5):
        for _ in range(3):
            check(small(n), rng, stats)
    check(action(0), rng, stats, True)
    for pairs in (1, 2, 5):
        doubled(pairs, stats)
    assert all(
        stats[step]
        for step in ("bridge", "merge", "private", "splice bridge", "splice merge")
    )
    print(stats)
