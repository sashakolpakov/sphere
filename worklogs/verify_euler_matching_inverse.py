"""Round-trip balanced tetrahedron tables through an uncoloured Euler matching."""

from collections import Counter
from random import Random


def coloured_dual(rows):
    """A row gives the white neighbour of each black chamber."""
    m = len(rows[0])
    graph = [[None] * 4 for _ in range(2 * m)]
    for colour, row in enumerate(rows):
        assert sorted(row) == list(range(m))
        for black, white in enumerate(row):
            graph[black][colour] = m + white
            graph[m + white][colour] = black
    return graph


def canonical(graph):
    """Root in turn at every chamber, including both possible shores."""
    def rooted(start):
        order = [start]
        index = {start: 0}
        for v in order:
            for w in graph[v]:
                if w not in index:
                    index[w] = len(order)
                    order.append(w)
        assert len(order) == len(graph)
        return tuple(index[w] for v in order for w in graph[v])

    return min(rooted(v) for v in range(len(graph)))


def encode(rows, rng):
    m = len(rows[0])
    edges = []
    size = 2 * m
    for colour, row in enumerate(rows):
        for black, white in enumerate(row):
            last = black
            for _ in range(colour + 1):
                x, y = size, size + 1
                edges.append((last, x))
                edges.extend([(x, y)] * 3)
                last, size = y, size + 2
            edges.append((last, m + white))
    assert size == 22 * m

    # Forget all chamber names and randomize the Euler traversal.
    names = list(range(size))
    rng.shuffle(names)
    rng.shuffle(edges)
    incident = [[] for _ in names]
    for edge, (u, v) in enumerate(edges):
        u, v = names[u], names[v]
        incident[u].append((edge, v))
        incident[v].append((edge, u))
    stack, circuit, used = [rng.randrange(size)], [], set()
    while stack:
        choices = incident[stack[-1]]
        if not choices:
            circuit.append(stack.pop())
            continue
        edge, other = choices.pop()
        if edge not in used:
            used.add(edge)
            stack.append(other)
    assert len(used) == len(edges) and circuit[0] == circuit[-1]
    circuit.pop()
    assert len(circuit) == 44 * m
    visits = [[] for _ in names]
    for i, v in enumerate(circuit):
        visits[v].append(i)
    mate = [None] * len(circuit)
    for i, j in visits:
        mate[i], mate[j] = j, i
    return tuple(mate)


def decode(mate):
    """The input consists only of the involution in cyclic station order."""
    n = len(mate)
    for i, j in enumerate(mate):
        assert 0 <= j < n and i != j and mate[j] == i
    roots = [i for i, j in enumerate(mate) if i < j]
    index = {v: j for j, v in enumerate(roots)}
    stations = [index[min(i, j)] for i, j in enumerate(mate)]
    adjacent = [Counter() for _ in roots]
    for u, v in zip(stations, stations[1:] + stations[:1]):
        adjacent[u][v] += 1
        adjacent[v][u] += 1

    old = [v for v, counts in enumerate(adjacent) if len(counts) == 4]
    number = {v: i for i, v in enumerate(old)}
    assert old and all(sorted(c.values()) in ([1, 1, 1, 1], [1, 3]) for c in adjacent)
    graph = [[None] * 4 for _ in old]
    for origin in old:
        for v in adjacent[origin]:
            length = 0
            while v not in number:
                partner, = (w for w, k in adjacent[v].items() if k == 3)
                v, = (w for w, k in adjacent[partner].items() if k == 1)
                length += 1
                assert length <= 4
            assert length and graph[number[origin]][length - 1] is None
            graph[number[origin]][length - 1] = number[v]
    for v, row in enumerate(graph):
        assert all(w is not None and graph[w][c] == v for c, w in enumerate(row))
    return graph


def shifted(mate, start, direction):
    n = len(mate)
    return tuple(direction * (mate[(start + direction * i) % n] - start) % n for i in range(n))


def sphere_cases(rng):
    yield [[0] for _ in range(4)]                       # Four parallel edges.
    yield [[0, 1]] * 2 + [[1, 0]] * 2                  # Two parallel edges.
    rows = [[0] for _ in range(4)]
    for size in range(1, 8):
        colour, site = rng.randrange(4), rng.randrange(size)
        for row in rows:
            row.append(size)
        row = rows[colour]                              # Proper 3-dipole.
        row[site], row[size] = row[size], row[site]
        if size in (1, 7):
            yield [r[:] for r in rows]
    # Boundary of the four-dimensional cross-polytope, with simple dual Q4.
    black = [v for v in range(16) if v.bit_count() % 2 == 0]
    white = [v for v in range(16) if v.bit_count() % 2 == 1]
    yield [[white.index(v ^ (1 << colour)) for v in black] for colour in range(4)]


if __name__ == "__main__":
    rng = Random(1889)
    checked = 0
    multiplicities = set()
    for rows in sphere_cases(rng):
        original = coloured_dual(rows)
        expected = canonical(original)
        multiplicities.update(k for row in original for k in Counter(row).values())
        for _ in range(2):
            mate = encode(rows, rng)
            for direction in (1, -1):
                for start in range(len(mate)):
                    assert canonical(decode(shifted(mate, start, direction))) == expected
                    checked += 1
    assert multiplicities == {1, 2, 3, 4}
    print(f"Passed {checked} uncoloured matching inverses, including every rotation and reversal.")
