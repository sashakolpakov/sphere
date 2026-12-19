"""Exact checks for binary-layers-and-latin-routing-in-the-switch-network.md."""

from collections import Counter
from itertools import combinations, product


def edge_order(p, q, reversed_side):
    def order(edge):
        i, j = edge
        return (p - 1 - i if reversed_side else i) + j - p, j

    return sorted(product(range(p), range(p, p + q)), key=order)


def zero(x, b):
    return x & ~(1 << b)


def trace(a, x, flips, order):
    # The chronological order on undirected pairs restricts to each class.
    for i, j in order:
        if a in (i, j):
            b = i ^ j ^ a
            if zero(x, b) in flips[a, b]:
                x ^= 1 << b
    return x


def check_pass(k, order, flips):
    proposed = {
        (a, x): (a, trace(a, x, flips, order)) for a in range(k) for x in range(1 << k)
    }
    assert set(proposed) == set(proposed.values())
    # Run the network independently from proposed program names.
    active = {orientation for i, j in order for orientation in [(i, j), (j, i)]}
    for (a, x), output in proposed.items():
        for i, j in order:
            if a not in (i, j):
                continue
            b = i ^ j ^ a
            z = zero(x, b)
            owner_class, y = proposed[b, z]
            control = ((y >> a) & 1) if (a, owner_class) in active else 0
            bit = (x >> b) & 1
            out = bit ^ control ^ ((z >> a) & 1)
            x = z | (out << b)
        assert (a, x) == output
    return tuple(proposed.values())


def components(k, order, pos, flips, bipartite):
    a, b = order[pos]
    prior = order[:pos]
    successor = {}
    for i, j in [(a, b), (b, a)]:
        for x in range(1 << k):
            if zero(x, j) == x:
                y = zero(trace(j, x, flips, prior), i)
                successor[i, x] = j, y
    # Each component has one eventual directed cycle.
    colours = {}
    count = 0
    for start in successor:
        v = start
        path = set()
        while v not in path and v not in colours:
            path.add(v)
            v = successor[v]
        if v in colours:
            c = colours[v]
        else:
            c = count
            count += 1
        for w in path:
            colours[w] = c
    if bipartite:
        remaining = {x for x in range(1 << k) if zero(zero(x, a), b) == x}
        cycles = 0
        while remaining:
            cycles += 1
            first = x = min(remaining)
            while x in remaining:
                remaining.remove(x)
                x = trace(a, trace(b, x, flips, prior), flips, prior)
            assert x == first
        earlier = sum(i in e for i in (a, b) for e in prior)
        assert 2 ** (k - 2 - earlier) <= cycles == count <= 2 ** (k - 2)
    return count, colours


def recurse(k, order, bipartite=True, full=True):
    outputs = set()
    flips = {}
    distribution = [Counter() for _ in order]

    def visit(pos):
        if pos == len(order):
            out = check_pass(k, order, flips)
            assert out not in outputs
            outputs.add(out)
            return 1
        a, b = order[pos]
        count, colours = components(k, order, pos, flips, bipartite)
        distribution[pos][count] += 1
        if not full and pos + 1 == len(order):
            return 1 << count
        total = 0
        for mask in range(1 << count):
            flips[a, b], flips[b, a] = set(), set()
            for (i, z), c in colours.items():
                if (mask >> c) & 1:
                    flips[i, a ^ b ^ i].add(z)
            total += visit(pos + 1)
        return total

    total = visit(0)
    if full:
        assert len(outputs) == total
    return total, distribution, outputs


def exhaustive(k, order):
    # All entries of all directed flip tables, independently of the recursion.
    entries = [
        (a, b, x)
        for i, j in order
        for a, b in ((i, j), (j, i))
        for x in range(1 << k)
        if x == zero(x, b)
    ]
    outputs = set()
    for mask in range(1 << len(entries)):
        flips = {(a, b): set() for a, b, _ in entries}
        for r, (a, b, x) in enumerate(entries):
            if (mask >> r) & 1:
                flips[a, b].add(x)
        if all(
            ((x ^ trace(b, x, flips, order)) >> a) & 1 == int(x in flips[a, b])
            for a, b, x in entries
        ):
            outputs.add(check_pass(k, order, flips))
    return outputs


def check_sparse(p, q):
    k = p + q
    n = 1 << (k - 2)
    h = n // (4 * k)
    assert h
    flips = {}
    used = [set() for _ in range(k)]
    order = edge_order(p, q, True)
    for a, b in order:
        cubes = []
        for x in range(1 << k):
            if x != zero(zero(x, a), b):
                continue
            cube = {x, x | 1 << a, x | 1 << b, x | 1 << a | 1 << b}
            if cube.isdisjoint(used[a]) and cube.isdisjoint(used[b]):
                cubes.append(cube)
        assert len(cubes) >= n // 2
        selected = set().union(*cubes[:h])
        used[a].update(selected)
        used[b].update(selected)
        flips[a, b] = {zero(x, b) for x in selected}
        flips[b, a] = {zero(x, a) for x in selected}
    out = check_pass(k, order, flips)
    assert out == check_pass(k, edge_order(p, q, False), flips)
    assert all(
        (x ^ z).bit_count() <= 1
        for (_, z), x in zip(out, (x for _ in range(k) for x in range(1 << k)))
    )
    assert sum(map(len, used)) == 8 * p * q * h


def check_latin():
    d, s = 4, 2
    words = list(product(range(d), repeat=s))
    names = list(product(range(d), words))

    def table_programs(tables):
        programs = {}
        for t in range(s):
            for x in words:
                square = tables[t, x[1 - t]]
                programs[2 * t, x] = square[x[t]]
                programs[2 * t + 1, x] = tuple(row.index(x[t]) for row in square)
        return programs

    def route(programs):
        result = {}
        for name in names:
            a, x = name
            for t in range(s):
                u = x[t]
                c = programs[2 * t, x][a]
                y = list(x)
                y[t] = c
                x = tuple(y)
                a = programs[2 * t + 1, x][u]
            result[name] = a, x
        assert set(result.values()) == set(names)
        return result

    def recover(result):
        tables = {}
        for t in range(s):
            for (a, x), (b, y) in result.items():
                assert a == b
                state = y[:t] + x[t:]
                rows = tables.setdefault(
                    (t, state[1 - t]), [[None] * d for _ in range(d)]
                )
                rows[state[t]][a] = y[t]
        return {key: tuple(map(tuple, rows)) for key, rows in tables.items()}

    tables = {
        (t, z): tuple(tuple((u + a + z + t) % d for a in range(d)) for u in range(d))
        for t in range(s)
        for z in range(d)
    }
    first = table_programs(tables)
    p = route(first)
    assert recover(p) == tables
    # Pull back one assignment into a fixed inventory. This particular P passes.
    f = {p[i]: first[i] for i in names}
    assert route({i: f[p[i]] for i in names}) == p
    tables[0, 0], tables[0, 1] = tables[0, 1], tables[0, 0]
    second = table_programs(tables)
    other = route(second)
    assert recover(other) == tables
    assert p != other and Counter(first.values()) == Counter(second.values())
    # The same histogram need not impose the same pointwise conditions.
    assert any(f[other[i]] != second[i] for i in names)


if __name__ == "__main__":
    for p, q in [(1, 1), (2, 1), (2, 2)]:
        summaries = []
        for reverse in [False, True]:
            order = edge_order(p, q, reverse)
            count, distribution, outputs = recurse(p + q, order, full=p + q <= 3)
            if p + q <= 3:
                assert outputs == exhaustive(p + q, order)
            summaries.append((count, distribution))
        assert summaries[0] == summaries[1]
        print(f"Binary {p} by {q} in either order: {count} fixed points")
    recurse(3, list(combinations(range(3), 2)), bipartite=False)
    check_sparse(5, 5)
    check_latin()
    print("Triangle, sparse selections and Latin maps checked.")
