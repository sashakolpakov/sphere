"""Compare the plat component-graph bound with lifted bottom-relator homology over Q."""

from collections import Counter
from itertools import pairwise, permutations, product
from math import gcd

from verify_positive_genus_hyperbolic_plat import plat_rows, sheets

if not __debug__:
    raise RuntimeError("Run without -O to enable the regression checks.")


class Forest:
    def __init__(self, size):
        self.parent = list(range(size))

    def root(self, v):
        while self.parent[v] != v:
            self.parent[v] = self.parent[self.parent[v]]
            v = self.parent[v]
        return v

    def join(self, v, w):
        v, w = self.root(v), self.root(w)
        if v == w:
            return False
        self.parent[w] = v
        return True


def edge_rank(vertex_count, edges):
    forest = Forest(vertex_count)
    return sum(not forest.join(v, w) for v, w in edges)


def component_chart(rows):
    """J has one edge per orbit of the common involution, including fixed sheets."""
    degree = len(rows[0])
    node_count = cyclic_nodes = 0
    layers = []
    for left, right in pairwise(rows):
        forest = Forest(degree)
        for colour in (left, right):
            for v, w in enumerate(colour):
                if v < w and not forest.join(v, w):
                    cyclic_nodes += 1
        roots = [forest.root(v) for v in range(degree)]
        node = {v: i + node_count for i, v in enumerate(sorted(set(roots)))}
        layers.append([node[v] for v in roots])
        node_count += len(node)

    edges = []
    paths = [[] for _ in range(degree)]
    for i, shared in enumerate(rows[1:-1]):
        for v, w in enumerate(shared):
            if v <= w:
                e = len(edges)
                edges.append((layers[i][v], layers[i + 1][v]))
                assert layers[i][v] == layers[i][w] and layers[i + 1][v] == layers[i + 1][w]
                paths[v].append(e)
                if v != w:
                    paths[w].append(e)
    assert all(len(path) == len(rows) - 2 for path in paths)
    j = edge_rank(node_count, edges)
    assert j == len(edges) - node_count + 1
    return j, cyclic_nodes, node_count, edges, paths


def trajectory_rank(observed):
    """Allow all boundary permutations encountered at the two ends of each bridge."""
    degree = len(next(iter(observed[0])))

    def labels(colours):
        forest = Forest(degree)
        for colour in colours:
            for v, w in enumerate(colour):
                forest.join(v, w)
        return [forest.root(v) for v in range(degree)]

    nodes = 0
    layers = []
    for left, right in pairwise(observed):
        owners = labels(left | right)
        node = {v: nodes + i for i, v in enumerate(sorted(set(owners)))}
        layers.append([node[v] for v in owners])
        nodes += len(node)
    edges = []
    for i, shared in enumerate(observed[1:-1]):
        for v in set(labels(shared)):
            edges.append((layers[i][v], layers[i + 1][v]))
    rank = edge_rank(nodes, edges)
    assert rank == len(edges) - nodes + 1
    return rank


def top_paths(rows):
    """The top tangle retracts onto the sheet graph. Record signed cotree coordinates."""
    degree = len(rows[0])
    forest = Forest(degree)
    chords = []
    for colour, permutation in enumerate(rows):
        for v, w in enumerate(permutation):
            if v < w and not forest.join(v, w):
                chords.append((colour, v, w))
    if len({forest.root(v) for v in range(degree)}) > 1:
        return None
    rank = len(chords)
    chains = [[[0] * rank for _ in range(degree)] for _ in rows]
    for coordinate, (colour, v, w) in enumerate(chords):
        chains[colour][v][coordinate] = 1
        chains[colour][w][coordinate] = -1
    return [(row, tuple(map(tuple, vectors))) for row, vectors in zip(rows, chains, strict=True)]


def compose(left, right):
    """Concatenate lifted paths left to right, transporting the second starting sheet."""
    a, x = left
    b, y = right
    return (tuple(b[v] for v in a),
            tuple(tuple(u + w for u, w in zip(vector, y[v], strict=True))
                  for v, vector in zip(a, x, strict=True)))


def inverse(path):
    ends, vectors = path
    start = [0] * len(ends)
    for v, w in enumerate(ends):
        start[w] = v
    return tuple(start), tuple(tuple(-x for x in vectors[v]) for v in start)


def power(path, exponent):
    if exponent < 0:
        return power(inverse(path), -exponent)
    degree = len(path[0])
    result = tuple(range(degree)), ((0,) * len(path[1][0]),) * degree
    while exponent:
        if exponent % 2:
            result = compose(result, path)
        exponent //= 2
        if exponent:
            path = compose(path, path)
    return result


def rational_rank(vectors):
    """Integer row elimination, dividing by the row gcd to preserve its rational span."""
    pivots = {}
    for vector in vectors:
        row = list(vector)
        for col, pivot in sorted(pivots.items()):
            if row[col]:
                a, b = pivot[col], row[col]
                row = [a * x - b * y for x, y in zip(row, pivot, strict=True)]
                divisor = gcd(*row)
                if divisor > 1:
                    row = [x // divisor for x in row]
        for col, x in enumerate(row):
            if x:
                pivots[col] = row
                break
    return len(pivots)


def check_word(top, chart, boxes):
    initial = [path for path in top for _ in range(2)]
    boundary = initial.copy()
    changed = set()
    observed = [{path[0]} for path in top]
    for position, exponent in boxes:
        i = position - 1
        a, b = boundary[i:i + 2]
        # Hurwitz fixes ab, and after k steps the new pair is ((ab)^k a, (ab)^(k-1) a).
        if exponent == 1:
            update = compose(compose(a, b), a), a
        elif exponent == -1:
            update = b, compose(compose(b, a), b)
        else:
            ab = compose(a, b)
            update = compose(power(ab, exponent), a), compose(power(ab, exponent - 1), a)
        for offset, path in enumerate(update):
            observed[(i + offset) // 2].add(path[0])
            before = initial[i + offset][0]
            changed.update(v for v, w in enumerate(path[0]) if w != before[v])
        boundary[i:i + 2] = update

    if any(a[0] != b[0] for a, b in zip(boundary[::2], boundary[1::2], strict=True)):
        return None
    degree = len(top[0][0])
    lifts = []
    for a, b in zip(boundary[::2], boundary[1::2], strict=True):
        ends, chains = compose(a, b)
        assert ends == tuple(range(degree))
        lifts.extend(chains)
    genus = len(top[0][1][0])
    betti = genus - rational_rank(lifts)
    j, cyclic_nodes, nodes, edges, paths = chart
    assert j + cyclic_nodes == genus
    marked = {e for sheet in changed for e in paths[sheet]}
    excised_rank = edge_rank(nodes, [edges[e] for e in marked])
    assert 0 <= j - excised_rank <= betti <= genus
    trajectory = trajectory_rank(observed)
    assert 0 <= trajectory <= betti
    if not changed:
        assert trajectory == j
    return j, excised_rank, betti, len(changed), trajectory


def small_words(bridges):
    # Exhaust all words of length <= 2 on the inter-bridge generators with either sign.
    alphabet = tuple(product(range(2, 2 * bridges, 2), (1, -1)))
    yield ()
    yield from ((op,) for op in alphabet)
    yield from product(alphabet, repeat=2)
    # A mixed box, a turn inside an original bridge, and another mixed box.
    yield ((2, 1), (3, -1), (4, 1), (3, 1), (2, -1))
    yield ((2, 3), (3, -2), (4, 3))


def small_actions():
    record = Counter()
    # Labelled actions include fixed sheets, shared swaps, and trivial meridians.
    for bridges, degree in ((3, 2), (4, 2), (3, 3), (4, 3)):
        involutions = [p for p in permutations(range(degree)) if all(p[p[v]] == v for v in range(degree))]
        for rows in product(involutions, repeat=bridges):
            top = top_paths(rows)
            if top is None:
                continue
            chart = component_chart(rows)
            for word in small_words(bridges):
                record['tested'] += 1
                result = check_word(top, chart, word)
                if result is None:
                    continue
                j, excised, betti, moved, trajectory = result
                record['positive trajectory rank'] += trajectory > 0
                record['actions'] += 1
                kind = 'unchanged' if not moved else 'partial' if moved < degree else 'all'
                record[kind] += 1
                record['positive surviving rank'] += j > excised
                record['active cycles'] += excised > 0
                record['equality'] += j - excised == betti
    assert all(record[key] for key in ('unchanged', 'partial', 'all', 'active cycles', 'positive surviving rank'))
    return record


def controls():
    # A degree-four path tree enlarged by two parallel end swaps. The extra middle
    # colour swaps only sheets 0,1 when its two strand ends exchange with an identity.
    ident = (0, 1, 2, 3)
    a, b, c = (1, 0, 2, 3), (0, 2, 1, 3), (0, 1, 3, 2)
    rows = a, ident, a, b, c, c
    top = top_paths(rows)
    chart = component_chart(rows)
    assert check_word(top, chart, ()) == (1, 0, 2, 0, 1)
    assert check_word(top, chart, ((2, 1), (2, -1)))[:4] == (1, 1, 2, 2)

    x, y, identity = (0, 2, 1), (1, 0, 2), (0, 1, 2)
    local_word = ((2, 1), (3, -1), (4, 1), (3, 1), (2, -1))
    for rows, expected in (((x, identity, x, y), (1, 1, 0, 2)),
                           ((x, identity, x, y, identity, y), (2, 1, 1, 2))):
        assert check_word(top_paths(rows), component_chart(rows), local_word)[:4] == expected

    full_word = tuple(box for row in plat_rows() for box in row)
    for surplus in range(3):
        rows = sheets((1, 1), tuple((i, i) for i in range(surplus)))
        top = top_paths(rows)
        chart = component_chart(rows)
        assert chart[:2] == (surplus, 4)
        assert check_word(top, chart, full_word) == (surplus, 0, surplus, 0, surplus)
        if surplus == 1:
            a, b, c = rows
            incoming = a, tuple(c[b[c[v]]] for v in range(len(a))), c
            conjugate = ((3, 1), (4, 1)) * 3 + full_word + ((4, -1), (3, -1)) * 3
            moving = check_word(top_paths(incoming), component_chart(incoming), conjugate)
            assert moving == (5, 5, 1, 106, 0)


if __name__ == '__main__':
    controls()
    print('Local-change controls, three fixed-box module plats, and the conjugated module plat passed.')
    print(dict(small_actions()))
