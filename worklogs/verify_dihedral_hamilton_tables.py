"""Exact finite checks for dihedral-tables-with-six-hamilton-families.md."""

from collections import defaultdict
from itertools import combinations, product
from random import Random


def cycles(p):
    unseen = set(p)
    assert unseen == set(p.values())
    while unseen:
        start = v = next(iter(unseen))
        orbit = []
        while v in unseen:
            orbit.append(v)
            unseen.remove(v)
            v = p[v]
        assert v == start
        yield orbit


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length()
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return len(pivots)


def add(x, y, mod=3):
    return tuple(
        (a + b) % (mod if i == 0 else 3)
        for i, (a, b) in enumerate(zip(x, y, strict=True))
    )


def neg(x, mod=3):
    return tuple(-a % (mod if i == 0 else 3) for i, a in enumerate(x))


def seed(base, depth):
    """Use the two original coordinates u,v for the recursion."""
    H = [(i,) for i in range(base)]
    f = {t: (1,) for t in product(H, repeat=2)}
    for step in range(depth + 1):
        m = {u: neg(add(u, f[u, u], base), base) for u in H}
        assert all(m[m[u]] == u for u in H)
        assert {add(u, neg(m[u], base), base) for u in H} == set(H)
        row, diagonal = {}, {}
        for (u, v), h in f.items():
            U, V = add(u, h, base), add(v, h, base)
            assert h == f[neg(U, base), v] == f[u, neg(V, base)] == f[v, u]
            assert h[0] == 1
            if v[0] not in (u[0], (-u[0] - 1) % base):
                assert not any(h[1:])
            row[u, v] = (u, V)
            diagonal[u, v] = (U, V)
        for p in row, diagonal:
            assert [len(c) for c in cycles(p)] == [len(H)] * len(H)
        if step == depth:
            return H, {(u, neg(v, base)): h for (u, v), h in f.items()}
        signs = {u: 2 if len(H) % 3 == 0 and m[u] == u else 1 for u in H}
        assert sum(signs.values()) % 3
        f = {
            (u + (a,), v + (b,)): h + (signs[u] if v in (u, m[u]) else 0,)
            for (u, v), h in f.items()
            for a, b in product(range(3), repeat=2)
        }
        H = [u + (a,) for u in H for a in range(3)]


def check_packets():
    """Check scheduling independently of all fibre sizes."""
    shifts = [(0, 1), (5, 0), (25, 25), (125, -125)]
    positions = {}
    for mask in product(range(2), repeat=4):
        x, y = 1000, 500
        for bit, (a, b) in zip(mask, shifts, strict=True):
            x, y = x + bit * a, y + bit * b
        for swap, i, j in product(range(2), (-1, 1), (-1, 1)):
            a, b = (y, x) if swap else (x, y)
            p = a * i, b * j
            assert p not in positions and abs(p[0]) != abs(p[1])
            positions[p] = (swap, i, j, (-1) ** sum(mask))
    assert len(positions) == 128
    for dx, dy in ((1, 0), (0, 1), (1, 1), (1, -1)):
        lines = defaultdict(list)
        for a, b in positions:
            lines[(a * dy - b * dx) % 4099].append((a, b))
        for line in lines.values():
            line.sort(key=lambda p: p[0] if dx else p[1])
            assert len(line) % 2 == 0
            for p, q in zip(line[::2], line[1::2], strict=True):
                swap, i, j, sign = positions[p]
                assert positions[q] == (swap, i, j, -sign)
                length = max(abs(q[0] - p[0]), abs(q[1] - p[1]))
                assert 0 < length <= 125
                assert (p[0] + dx * length, p[1] + dy * length) == q
                assert all(
                    abs(p[0] + dx * s) != abs(p[1] + dy * s) for s in range(length + 1)
                )

    # A nonconstant example, checked on all arguments and all signed copies.
    E = list(product(range(3), repeat=3))
    zero = (0, 0, 0)
    rng = Random(217)
    g = {}
    for _ in range(300):
        x, y = rng.choice(E), rng.choice(E)
        d = rng.choice(E[1:])
        cell = set(
            product((x, add(x, d), add(x, neg(d))), (y, add(y, d), add(y, neg(d))))
        )
        if cell.isdisjoint(g):
            g.update(dict.fromkeys(cell, d))
    assert len(set(g.values())) > 1
    for swap, i, j in product(range(2), (-1, 1), (-1, 1)):

        def lookup(x, y, i=i, j=j, swap=swap):
            a, b = x if i == 1 else neg(x), y if j == 1 else neg(y)
            return g.get((b, a) if swap else (a, b), zero)

        for x, y in product(E, repeat=2):
            d = lookup(x, y)
            for a, b in product((zero, d, neg(d)), repeat=2):
                assert lookup(add(x, a), add(y, b)) == d
            assert add(add(x, d), neg(d)) == x


def check_table(base, depth):
    H, h = seed(base, depth)
    n = len(H)
    cells = list(h)

    def plus(a, b):
        return add(a, b, base)

    def minus(a):
        return neg(a, base)

    def diff(a, b):
        return plus(a, minus(b))

    # One address for each K edge, and one transition per occurrence.
    address, turns, old_rows = {}, {}, []
    incident = defaultdict(set)

    def record(i, j, k, family):
        assert (i, j, family) not in turns
        turns[i, j, family] = k
        turns[i, k, family] = j
        incident[i].update((j, k))

    def edge(i, j):
        return (i, j) if i[0] < j[0] else (j, i)

    def row(walk):
        return [edge(a, b) for a, b in zip(walk, walk[1:] + walk[:1], strict=True)]

    for x, y in cells:
        for a, b in product(range(2), repeat=2):
            z = a ^ b
            w = [(0, a, x), (1, b, y), (2, z, diff(x, y) if z else plus(x, y))]
            for e in row(w):
                assert e not in address
                address[e] = (x, y)

    moves = [{} for _ in range(4)]
    for t in cells:
        x, y = t
        p, q = plus(x, h[t]), diff(y, h[t])
        for f, u in zip(moves, [t, (x, q), (p, y), (p, q)], strict=True):
            f[t] = u
        for family in range(3):
            for a, b in product(range(2), repeat=2):
                z = a ^ b ^ int(family != 0)
                i = 0, a, p if family == 2 and a else x
                j = 1, b, q if family == 2 and b else y
                k = 2, z, diff(p if family == 2 else x, y) if z else plus(x, y)
                if family == 2:
                    for node_a, node_b in ((i, j), (j, k), (k, i)):
                        # The common L triangle determines the edge address.
                        ab = [a, b]
                        missing = 3 - node_a[0] - node_b[0]
                        if missing < 2:
                            ab[missing] ^= 1
                        assert (
                            address[edge(node_a, node_b)] == moves[2 * ab[0] + ab[1]][t]
                        )
                old_rows.append(row([i, j, k]))
                record(i, j, k, family)
                record(j, i, k, family)
                record(k, i, j, family)

    edge_ids = {e: i for i, e in enumerate(address)}
    assert len(edge_ids) == 12 * n**2

    def edge_row(w):
        v = 0
        for e in w:
            v ^= 1 << edge_ids[e]
        return v

    def check_charts(order):
        for i, neighbours in incident.items():
            step = {}
            for j in neighbours:
                for f in order:
                    k = turns[i, j, f]
                    direction = 1 if (k[0] - i[0]) % 3 == 1 else -1
                    step[j, f] = k, order[(order.index(f) + direction) % len(order)]
            faces = list(cycles(step))
            if len(order) == 3:
                assert sorted(map(len, faces)) == [4] * (2 * n) + [2 * n] * 2
            assert len(neighbours) - len(step) // 2 + len(faces) == 2
            seen, queue = set(), [next(iter(neighbours))]
            while queue:
                j = queue.pop()
                if j not in seen:
                    seen.add(j)
                    queue.extend(turns[i, j, f] for f in order)
            assert seen == neighbours

    check_charts([0, 1, 2])
    # Compare the pinned binary solution spaces in the two presentations.
    block_rows = []
    cell_ids = {t: idx for idx, t in enumerate(cells)}
    for a, b in combinations(range(4), 2):
        p = {moves[a][t]: moves[b][t] for t in cells}
        for orbit in cycles(p):
            assert len(orbit) == n
            block_rows.append(
                sum((1 << a | 1 << b) << (4 * cell_ids[t]) for t in orbit)
            )
    old = [edge_row(w) for w in old_rows]
    nullity = len(edge_ids) - 6 * n + 1 - rank(old)
    assert nullity == 2 * n**2 + 1 - rank(block_rows)

    reflections = (
        {(x, y): (x, minus(y)) for x, y in cells},
        {(x, y): (minus(x), y) for x, y in cells},
        {(x, y): (y, x) for x, y in cells},
        {(x, y): (minus(y), minus(x)) for x, y in cells},
    )
    for a, b, f in ((0, 1, 0), (2, 3, 0), (0, 2, 1), (1, 3, 1), (0, 3, 2), (1, 2, 3)):
        p = {moves[a][t]: moves[b][t] for t in cells}
        r = reflections[f]
        assert all(p[r[p[t]]] == r[t] for t in cells)

    # Add one occurrence at each edge of every odd layer.
    extra, generic = [], []
    for a, b in product(range(2), repeat=2):
        z = a ^ b ^ 1
        available = set(cells)
        while available:
            t = start = next(iter(available))
            x, y = t
            is_generic = x != minus(x) and y != minus(y) and x not in (y, minus(y))
            walk = []
            while t in available:
                available.remove(t)
                x, y = t
                walk.append((0, a, x))
                t = reflections[0][t]
                walk.append((1, b, t[1]))
                t = reflections[1][t]
                walk.append((2, z, diff(*t) if z else plus(*t)))
                t = reflections[2 + z][t]
            assert t == start and len(walk) in (3, 6)
            for pos, i in enumerate(walk):
                record(i, walk[pos - 1], walk[(pos + 1) % len(walk)], 3)
            w = edge_row(row(walk))
            extra.append(w)
            if is_generic:
                potential_row = 0
                for e in row(walk):
                    for vertex_class, bit, _ in e:
                        potential_row ^= 1 << (
                            6 * cell_ids[address[e]] + 2 * vertex_class + bit
                        )
                generic.append(potential_row)
    check_charts([0, 1, 3, 2])
    assert len(extra) == 2 * n * (n + 1)
    assert rank(generic) * 16 <= 12 * len(generic)
    residual = len(edge_ids) - 6 * n + 1 - rank(old + extra)
    print(f"n={n}, old binary nullity={nullity}, after centred turns={residual}")


if __name__ == "__main__":
    check_packets()
    for params in ((3, 0), (5, 0), (3, 1), (3, 2)):
        check_table(*params)
