"""Finite checks for interacting-latin-switches-by-partial-triples.md."""

from itertools import combinations, permutations, product
from math import comb

S = 3
A, B, C = range(S)
PAIRS = [(A, B), (A, C)]
VISITS = [
    [i ^ j ^ a for i, j in PAIRS if a in (i, j)]
    + [b for b in range(S) if b == a or (min(a, b), max(a, b)) not in PAIRS]
    for a in range(S)
]


def put(x, i, c):
    return x[:i] + (c,) + x[i + 1 :]


def prefix(table, a, x):
    for t in VISITS[a]:
        if (t, a, x) in table:
            x = put(x, t, table[t, a, x])
    return x


def verify_tables(d, table):
    for x in permutations(range(d), S):
        for t in range(S):
            y = prefix(table, t, x)
            assert len(set(y)) == S and y[t] == x[t]
            for a in range(S):
                if (t, a, x) in table:
                    c = table[t, a, x]
                    assert c not in x and y[a] == c
                    assert table[t, a, put(x, t, c)] == x[t]
                else:
                    assert y[a] == x[a]


def legal_components(d, table, a, b):
    """Traverse (3), retaining injective components avoiding all forbidden demands."""
    points = list(permutations(range(d), S))
    u = {x: prefix(table, a, x) for x in points}
    v = {x: prefix(table, b, x) for x in points}
    ui = {y: x for x, y in u.items()}
    assert len(set(v.values())) == len(ui) == len(points)
    seen = set()
    for start in product(points, range(d)):
        if start in seen:
            continue
        component = set()
        pending = [start]
        valid = True
        while pending:
            x, c = pending.pop()
            if (x, c) in component:
                continue
            component.add((x, c))
            assert (x, c) not in seen
            if (
                c in x
                or c in u[x]
                or any(
                    table.get((a, t, x)) == c or table.get((b, t, u[x])) == c
                    for t in range(S)
                )
            ):
                valid = False
            pending.append((v[u[x]], c))
            z = put(x, a, c)
            if len(set(z)) == S:
                pending.append((z, x[a]))
            z = put(u[x], b, c)
            if len(set(z)) == S:
                pending.append((ui[z], x[b]))
        seen.update(component)
        if valid and len({x for x, _ in component}) == len(component):
            assert len(component) >= 6
            yield component


def check_component_selection(d, first, result):
    a, b = PAIRS[1]
    selected = {(x, c) for (i, j, x), c in result.items() if (i, j) == (a, b)}
    sizes = []
    for comp in legal_components(d, first, a, b):
        if selected & comp:
            assert comp <= selected
            sizes.append(len(comp))
            selected -= comp
    assert not selected
    assert sizes
    return sizes


def check_network(d, table):
    """Execute all terminal paths, then every unvisited internal port."""
    verify_tables(d, table)
    points = list(permutations(range(d), S))
    programs = {}
    for x in points:
        for a in range(S):
            y = prefix(table, a, x)
            p = y + tuple(sorted(set(range(d)) - set(y)))
            programs[a, 1, x] = p
            programs[a, -1, x] = tuple(p.index(i) for i in range(d))

    def next_input(port):
        t, bank, x, i, sign = port
        j = programs[t, bank, x][i]
        if bank == 1:
            z = put(x, t, j)
            if len(set(z)) == S:
                return (t, -1, z, x[t], sign)
            return (t, -1, x, j, sign)
        if j >= S:
            return (t, 1, x, j, sign)
        stages = VISITS[j]
        r = stages.index(t)
        if r + 1 == S:
            return (j, sign, x)
        return (stages[r + 1], 1, x, j, sign)

    seen = set()
    changed_twice = 0
    for a, sign, x in product(range(S), [1, -1], points):
        port = (VISITS[a][0], 1, x, a, sign)
        for _ in range(2 * S):
            assert len(port) == 5 and port not in seen
            seen.add(port)
            port = next_input(port)
        target = prefix(table, a, x)
        assert port == (a, sign, target)
        changed_twice += sum(i != j for i, j in zip(x, target)) == 2

    counts = {2: 0, 4: 0}
    for name in programs:
        for j, sign in product(range(d), [1, -1]):
            start = (*name, j, sign)
            if start in seen:
                continue
            length = 0
            port = start
            while port not in seen:
                seen.add(port)
                port = next_input(port)
                length += 1
            assert port == start
            counts[length] += 1
    assert len(seen) == len(programs) * 2 * d
    assert counts[2] == 2 * len(table)
    assert counts[4] == S * len(points) * (d - S) - len(table)
    return changed_twice, counts


def add_triple(table, i, j, other, triple):
    for u, v, w in permutations(triple):
        x = put(put((other,) * S, i, u), j, v)
        for a, b in [(i, j), (j, i)]:
            assert (a, b, x) not in table
            table[a, b, x] = w


def check_first_and_second():
    d = 8
    components = list(legal_components(d, {}, A, B))
    assert len(components) == d * comb(d - 1, 3)
    assert set(map(len, components)) == {6}
    table = {}
    for z in range(d):
        remaining = set(range(d)) - {z}
        for i, j, k in combinations(sorted(remaining), 3):
            if i ^ j ^ k == z:
                add_triple(table, A, B, z, (i, j, k))
        for u, w in permutations(remaining, 2):
            others = remaining - {u, w, z ^ u ^ w}
            while others:
                x = min(others)
                cycle = {x, x ^ u ^ z, x ^ w ^ z, x ^ u ^ w}
                assert len(cycle) == 4 and cycle <= others
                others -= cycle
            assert (d - 2) % 4
    assert all(len(c) >= 24 for c in legal_components(d, table, A, C))
    return check_network(d, table)


def interacting(p, h):
    d = 5 * p
    first = {}
    for u, v, z in product(range(p), range(p), range(3 * p, 5 * p)):
        add_triple(first, A, B, z, (u, p + v, 2 * p + (u + v) % p))
    table = first.copy()
    used = set()
    for u, v, z in product(range(h), range(p), range(h)):
        c = (u + v) % p

        def marks(w, u=u, v=v, z=z, c=c):
            return {("uv", u, v, w), ("vz", v, z, w), ("cz", c, z, w)}

        available = [w for w in range(p) if used.isdisjoint(marks(w))]
        assert len(available) >= p - 3 * h
        w = available[-1]
        used.update(marks(w))
        for index in [p + v, 2 * p + c]:
            add_triple(table, A, C, index, (u, 3 * p + z, 4 * p + w))
    verify_tables(d, table)
    return first, table


if __name__ == "__main__":
    print("Binary-vector first layer", check_first_and_second())
    first, table = interacting(2, 1)
    assert set(check_component_selection(10, first, table)) == {12}
    changes, counts = check_network(10, table)
    assert changes > 0
    print("Two interacting layers", changes, "terminals changed twice", counts)
    for p in [4, 8]:
        interacting(p, p // 4)
    print("Greedy choices checked.")
