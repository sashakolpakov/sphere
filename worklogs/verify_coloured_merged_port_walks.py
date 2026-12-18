"""Check elimination and literal strand programs on signed polygon-port data."""
from collections import defaultdict, deque
from fractions import Fraction
from random import Random


def matching(n, random):
    labels = random.sample(range(n), n)
    p = [None] * n
    for i, j in zip(labels[::2], labels[1::2]):
        p[i], p[j] = j, i
    return p


def circuits(strands):
    unused = set(range(len(strands[0])))
    result = []
    while unused:
        i = min(unused)
        side = 0
        circuit = []
        while i in unused:
            unused.remove(i)
            circuit.append((side, i))
            side = 1 - side
            i = strands[side][i]
        assert i == circuit[0][1] and side == 0
        result.append(circuit)
    return result


def rank(rows, cols, coefficients, p):
    a = [[coefficients(j, i) % p for j in cols] for i in rows]
    dim = 0
    for j in range(len(cols)):
        pivot = next((i for i in range(dim, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[dim], a[pivot] = a[pivot], a[dim]
        for i in range(dim + 1, len(a)):
            factor = a[i][j] * pow(a[dim][j], -1, p) % p
            a[i] = [(v - factor * w) % p for v, w in zip(a[i], a[dim])]
        dim += 1
    return dim


def basis(indices, dimension):
    chosen = []
    for i in indices:
        if dimension(chosen + [i]) > len(chosen):
            chosen.append(i)
    return chosen


def recover_program(target, unknown, clusters, walks, strands, row, tally):
    # Each support edge retains its actual endpoint at both ports. A vertex
    # abbreviation only allows a same-port jump at a currently missing pair.
    def vertex(endpoint):
        side, i = endpoint
        return ('open', side, row[i]) if row[i] in unknown else ('fixed', side, i)

    g = defaultdict(list)

    def add(u, v, op):
        g[vertex(u)].append((vertex(v), u, v, op))
        g[vertex(v)].append((vertex(u), v, u, op))

    for j in clusters:
        for side, i in walks[j]:
            other = 1 - side
            if row[i] not in unknown:
                add((side, i), (other, i), 'cross')
            add((other, i), (other, strands[other][i]), 'strand')
    start, goal = ('open', 0, target), ('open', 1, target)
    previous = {start: None}
    todo = deque([start])
    while todo and goal not in previous:
        here = todo.popleft()
        for there, u, v, op in g[here]:
            if there not in previous:
                previous[there] = (here, (u, v, op))
                todo.append(there)
    path = []
    cursor = goal
    while cursor != start:
        cursor, step = previous[cursor]
        path.append(step)
    path.reverse()
    state = path[0][0]
    assert row[state[1]] == target and state[0] == 0
    for u, v, op in path:
        if u != state:
            assert state[0] == u[0] and row[u[1]] == row[state[1]] in unknown
            state = u  # programmed local end index
            tally['jump'] += 1
        side, i = state
        if op == 'cross':
            assert row[i] not in unknown
            state = 1 - side, i
        else:
            state = side, strands[side][i]
        assert state == v
    assert state[0] == 1 and row[state[1]] == target
    assert len(path) <= 2 * sum(len(walks[j]) for j in clusters)


def check(widths, strands, p, tally):
    row = [i for i, d in enumerate(widths) for _ in range(d)]
    walks = circuits(strands)
    data = [[sum(1 if side == 0 else -1 for side, site in w if row[site] == i) % p
             for i in range(len(widths))] for w in walks]
    columns = [{j: 1} for j in range(len(walks))]

    def coefficient(cluster, i):
        return sum(c * data[j][i] for j, c in cluster.items()) % p

    indices = list(range(len(widths)))
    rows = basis(indices, lambda rs: rank(rs, columns, coefficient, p))
    keys = basis(range(len(columns)), lambda js: rank(rows, [columns[j] for j in js], coefficient, p))
    cols = [columns[j] for j in keys]

    def potential(rs, cs):
        return sum(min(1, Fraction(2, sum(bool(coefficient(v, i)) for v in cs))) for i in rs)

    initial = potential(rows, cols)
    witnesses = []
    while rows:
        small = None
        for i in rows:
            support = [j for j, v in enumerate(cols) if coefficient(v, i)]
            if len(support) <= 2:
                small = i, support
                break
        if small is None:
            phi = potential(rows, cols)
            options = (([k for k in rows if k != i], cols[:j] + cols[j + 1:])
                       for i in rows for j in range(len(cols)))
            rows, cols = next((rs, cs) for rs, cs in options
                              if rank(rs, cs, coefficient, p) == len(rs) and potential(rs, cs) >= phi)
            tally['seed'] += 1
            continue
        i, support = small
        children = [cols[j] for j in support]
        witnesses.append((i, min(children, key=lambda v: sum(len(walks[j]) for j in v))))
        cols = [v for j, v in enumerate(cols) if j not in support]
        rows.remove(i)
        if len(children) == 2:
            a, b = children
            assert not (a.keys() & b.keys())
            scalar = -coefficient(a, i) * pow(coefficient(b, i), -1, p) % p
            cols.append({**a, **{j: c * scalar % p for j, c in b.items()}})
            tally['merge'] += 1
        assert rank(rows, cols, coefficient, p) == len(rows)
    assert len(witnesses) >= initial
    unknown = {i for i, _ in witnesses}
    for i, witness in reversed(witnesses):
        assert all(bool(coefficient(witness, j)) == (i == j) for j in unknown)
        recover_program(i, unknown, witness, walks, strands, row, tally)
        unknown.remove(i)
        tally['recover'] += 1


def dense_control():
    # First four column vectors have three ones apiece on the four
    # nonanchor rows.  The fifth gives the four polygon ports even widths.
    widths = [4] * 4 + [16]
    available = {}
    start = 0
    for i, d in enumerate(widths):
        available[i] = deque(range(start, start + d))
        start += d
    strands = [[None] * start for _ in range(2)]
    for omitted in range(5):
        plus = [available[i].popleft() for i in range(4) if i != omitted]
        minus = [available[4].popleft() for _ in plus]
        for i, a in enumerate(plus):
            b, c = minus[i], plus[(i + 1) % len(plus)]
            strands[1][a], strands[1][b] = b, a
            strands[0][b], strands[0][c] = c, b
    return widths, strands


if __name__ == '__main__':
    random = Random(476)
    counts = defaultdict(int)
    for _ in range(240):
        widths = random.choices((2, 2, 4, 4, 6), k=random.randrange(4, 13))
        strands = [matching(sum(widths), random) for _ in range(2)]
        for prime in (2, 3, 5):
            check(widths, strands, prime, counts)
    widths, strands = dense_control()
    for prime in (2, 3, 5):
        check(widths, strands, prime, counts)
    assert all(counts[op] for op in ('merge', 'jump', 'recover', 'seed'))
    print(dict(counts))
