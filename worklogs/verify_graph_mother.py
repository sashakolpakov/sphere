"""Check the edge mother using signed first returns and actual triangle rotations."""

from collections import Counter, defaultdict
from random import Random

from verify_all_commuting_registers import based, invariants
from verify_double_coset_paths import clock, perm, rank
from verify_minimal_tour import partition
from verify_single_group_walks import normalize
from verify_two_block_five_returns import relations
from verify_uniform_eight_cycle import transitive

triangle = ((1, -3), (2, -1), (3, -2))
star = ((1, 2, 3), (-1,), (-2,), (-3,))
theta = ((1, 2, 3), (-3, -2, -1))
bridge = ((1, 2), (-2, -1, 3), (-3, 4, 5), (-5, -4))
tetra = ((1, 3, 2), (-1, 4, 5), (-2, 6, -4), (-3, -5, -6))


class Forest:
    def __init__(self):
        self.p = {}

    def find(self, x):
        y = self.p.setdefault(x, x)
        if y != x:
            self.p[x] = self.find(y)
        return self.p[x]

    def join(self, x, y):
        x, y = self.find(x), self.find(y)
        self.p[x] = y
        return x != y


def ends(b):
    return {a: u for u, row in enumerate(b) for a in row}


def graph(b, moves):
    n = len(moves[0])
    e = len(moves)
    end = ends(b)
    assert transitive(*moves) and len(end) == 2 * e
    local = [partition([moves[abs(a) - 1] for a in row]) for row in b]

    def node(u, i):
        return (u, local[u][i])

    pure = relations(moves, [(a + 1,) for a in range(e)])
    mixed = [relations(moves, [row]) for row in b]
    dual = Forest()
    for rows in mixed:
        for w in rows:
            for a in w:
                dual.join(abs(a), abs(w[0]))
    edges = {}
    for w in pure:
        if w[0] < 0:
            w = tuple(-x for x in reversed(w))
        a, i = divmod(w[0] - 1, n)
        edges[(a, min(w))] = (node(end[a + 1], i), node(end[-1 - a], i), w)
    for u, rows in enumerate(mixed):
        for w in rows:
            i = (abs(w[0]) - 1) % n
            edges[(e + u, min(map(abs, w)))] = (
                node(u, i),
                (-1, dual.find(abs(w[0]))),
                w,
            )
    vertices = {x for x, y, w in edges.values()} | {y for x, y, w in edges.values()}
    forest = Forest()
    basis = []
    for x, y, w in edges.values():
        if not forest.join(x, y):
            basis.append(w)
    rows = [w for x, y, w in edges.values()]
    assert len({forest.find(x) for x in vertices}) == 1
    assert rank(rows) == rank(basis) <= len(basis) <= (e - 1) * n + 1
    for z in vertices:
        incidence = Counter()
        for x, y, w in edges.values():
            if z in (x, y):
                incidence.update(map(abs, w))
        assert set(incidence.values()) == {2}
    if len(basis) == (e - 1) * n + 1:
        for u, row in enumerate(b):
            count = sum(x == u for x, j in vertices)
            assert (
                len(mixed[u]) + sum(len(relations(moves, [(a,)])) for a in row)
                == (len(row) - 1) * n + 2 * count
            )
        return edges
    return None


def compare(b, moves, edges):
    n = len(moves[0])
    e = len(moves)
    end = ends(b)
    local = [partition([moves[abs(a) - 1] for a in row]) for row in b]
    names = [("i", i) for i in range(n)]
    arrows = []
    where = {}
    pins = []
    tree = Forest()
    for i in range(n):
        for u in range(len(b)):
            y = (u, local[u][i])
            where[u, i] = len(arrows)
            arrows.append((names[i], y))
            if tree.join(names[i], y):
                pins.append([len(arrows)])
    gradient = pins[:]
    turns = defaultdict(dict)
    orders = {}
    rows = []
    inc = defaultdict(list)
    for (a, _), (x, y, w) in edges.items():
        if a >= e:
            continue
        u, v = end[a + 1], end[-a - 1]
        idx = len(arrows)
        arrows.append((x, y))
        slots = []
        for token in w:
            i = (token - 1) % n
            j = moves[a][i]
            l, r = where[u, i], where[v, i]
            gradient.append([-(l + 1), r + 1, -(where[v, j] + 1), where[u, j] + 1])
            turns[l][a + 1] = len(rows)
            turns[r][-a - 1] = len(rows)
            slots.append(len(rows))
            rows.append([2 * l, 2 * l + 1, 2 * idx, 2 * idx + 1, 2 * r + 1, 2 * r])
        orders[idx] = slots
    assert len(rows) == n * e
    for (u, i), idx in where.items():
        orders[idx] = [turns[idx][a] for a in reversed(b[u])]
    for j, row in enumerate(rows):
        for r, k in enumerate(row):
            inc[k, j] = 6 * j + r
    ords = []
    halves = []
    for k, (x, y) in enumerate(arrows):
        halves.extend([(x, ("sub", k)), (y, ("sub", k))])
        ords.extend(
            [
                [inc[2 * k, j] for j in orders[k]],
                [inc[2 * k + 1, j] for j in reversed(orders[k])],
            ]
        )
    t, p, q = normalize(
        len(arrows) + len({x for a in arrows for x in a}), halves, rows, ords
    )
    expected = invariants(e * n, based(moves, [(a + 1,) for a in range(e)] + list(b)))
    assert invariants(n * len(b), gradient) == expected
    four = based((t, p, q), [(1,), (2,), (3,), (1, 2), (1, 3), (-2, 3)])
    assert invariants(3 * len(t), four) == expected


def lift(base, up, q):
    projection = {}
    above = Counter()
    lengths = Counter()
    copies = {}
    for key, (x, y, w) in up.items():
        proj = [(abs(i) - 1) // q + 1 for i in w]
        a = (key[0], min(proj))
        u, v, row = base[a]
        assert len(w) % len(row) == 0
        assert Counter(proj) == Counter({abs(t): len(w) // len(row) for t in row})
        lengths[a] += len(w) // len(row)
        above[a] += 1
        assert projection.setdefault(x, u) == u
        assert projection.setdefault(y, v) == v
        copies[key] = a
    k = Counter(projection.values())
    weight = {a: q - above[a] for a in base}
    for x in k:
        incident = [weight[a] for a, (u, v, w) in base.items() if x in (u, v)]
        assert sum(incident) == 2 * (q - k[x])
        assert max(incident) <= q - k[x]
    assert set(lengths.values()) == {q} and set(lengths) == set(base)
    for d in (set(base), {a for a in base if weight[a]}):

        def counts(g, subset):
            f = Forest()
            for a in subset:
                x, y, _ = g[a]
                f.join(x, y)
            c = len({f.find(x) for x in f.p})
            return len(subset) - len(f.p) + c, c

        rank0, c = counts(base, d)
        rank1, z = counts(up, {a for a, b in copies.items() if b in d})
        assert rank1 == q * (rank0 - c) + z


if __name__ == "__main__":
    rng = Random(34113)
    for b in (triangle, star, theta, bridge, tetra):
        e = len(ends(b)) // 2
        for n in (1, 2, 3, 4, 5):
            fixed = [clock(n)] + [perm(n)] * (e - 1)
            g = graph(b, fixed)
            assert g
            if n <= 2:
                compare(b, fixed, g)
            for q in (2, 3, 5):
                lift(g, graph(b, [clock(q * n)] + [perm(q * n)] * (e - 1)), q)
            for _ in range(5):
                moves = [tuple(rng.sample(range(n), n)) for _ in range(e)]
                if not transitive(*moves):
                    continue
                h = graph(b, moves)
                if h and n <= 3:
                    compare(b, moves, h)
                lifted = [
                    tuple(2 * y + z for y in p for z in rng.sample(range(2), 2))
                    for p in moves
                ]
                if transitive(*lifted):
                    high = graph(b, lifted)
                    if high:
                        assert h
                        lift(h, high, 2)
    print(
        "Checked the two orbit systems, triangle transfer and imprimitive return budgets."
    )
