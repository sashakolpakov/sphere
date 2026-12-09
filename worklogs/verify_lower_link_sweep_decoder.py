"""Decode honest tetrahedral complexes from local links and a sweep seed graph.

The decoder receives no global vertex names or sweep order.  The test code uses
rooted planar link charts, cyclic frames, a plane tree, and k extra port pairs.
It verifies reconstruction, not the published separation-index inequality.
"""
from collections import Counter, defaultdict, deque
from itertools import combinations, permutations, product
from math import ceil, log2
from random import Random


def normalized(cells):
    cells = [tuple(sorted(t)) for t in cells]
    assert all(len(set(t)) == 4 for t in cells)
    assert len(set(cells)) == len(cells)
    facets = Counter(f for t in cells for f in combinations(t, 3))
    assert set(facets.values()) == {2}
    return sorted(cells)


def link_chart(triangles):
    """Label a spherical triangulated link by traversal from an oriented flag."""
    triangles = sorted(tuple(sorted(t)) for t in triangles)
    by_edge = defaultdict(list)
    for i, t in enumerate(triangles):
        for edge in combinations(t, 2):
            by_edge[edge].append(i)
    assert all(len(ends) == 2 for ends in by_edge.values())
    orientations = {0: triangles[0]}
    queue = deque([0])
    labels = {}
    while queue:
        i = queue.popleft()
        a, b, c = orientations[i]
        for x in (a, b, c):
            labels.setdefault(x, len(labels))
        for x, y in ((a, b), (b, c), (c, a)):
            pair = by_edge[tuple(sorted((x, y)))]
            j = pair[0] if pair[1] == i else pair[1]
            z = next(v for v in triangles[j] if v not in (x, y))
            proposed = (y, x, z)
            if j not in orientations:
                orientations[j] = proposed
                queue.append(j)
            else:
                old = orientations[j]
                assert proposed in (old, old[1:] + old[:1], old[2:] + old[:2])
    assert len(orientations) == len(triangles)
    assert len(labels) - len(by_edge) + len(triangles) == 2
    local = sorted(tuple(sorted(labels[x] for x in t)) for t in triangles)
    return local, labels


def circle(triangles, port):
    graph = defaultdict(set)
    for triangle in triangles:
        if port in triangle:
            a, b = [x for x in triangle if x != port]
            graph[a].add(b)
            graph[b].add(a)
    assert graph and all(len(v) == 2 for v in graph.values())
    start = min(graph)
    out = [start, min(graph[start])]
    while True:
        nxt, = graph[out[-1]] - {out[-2]}
        if nxt == start:
            break
        assert nxt not in out
        out.append(nxt)
    assert len(out) == len(graph)
    return out


def frame(canonical, desired):
    d = len(canonical)
    offset = canonical.index(desired[0])
    direction = 1 if canonical[(offset + 1) % d] == desired[1] else -1
    assert desired == [canonical[(offset + direction * j) % d] for j in range(d)]
    return offset, direction


def build_code(cells, order):
    cells = normalized(cells)
    original_links = defaultdict(list)
    for t in cells:
        for v in t:
            original_links[v].append(tuple(x for x in t if x != v))
    vertices = sorted(original_links)
    assert sorted(order) == vertices
    charts, local_labels = {}, {}
    for v in vertices:
        charts[v], local_labels[v] = link_chart(original_links[v])
    edges = {edge for t in cells for edge in combinations(t, 2)}
    rank = {v: i for i, v in enumerate(order)}
    seed = set()
    for v in order:
        lower = {x for x in local_labels[v] if rank[x] < rank[v]}
        adjacency = {x: set() for x in lower}
        for triangle in original_links[v]:
            for x, y in combinations(triangle, 2):
                if x in lower and y in lower:
                    adjacency[x].add(y)
                    adjacency[y].add(x)
        while lower:
            anchor = min(lower)
            seed.add(tuple(sorted((v, anchor))))
            pending = [anchor]
            while pending:
                x = pending.pop()
                if x in lower:
                    lower.remove(x)
                    pending.extend(adjacency[x] & lower)

    adjacency = {v: set() for v in vertices}
    for v, w in seed:
        adjacency[v].add(w)
        adjacency[w].add(v)
    root = vertices[0]
    parent = {root: None}
    queue = deque([root])
    while queue:
        v = queue.popleft()
        for w in sorted(adjacency[v], key=local_labels[v].get):
            if w not in parent:
                parent[w] = v
                queue.append(w)
    assert len(parent) == len(vertices)
    tree = {tuple(sorted((v, p))) for v, p in parent.items() if p is not None}
    children = {v: [] for v in vertices}
    for v, p in parent.items():
        if p is not None:
            children[p].append(v)
    for v in vertices:
        children[v].sort(key=local_labels[v].get)
    traversal = []
    def visit(v):
        traversal.append(v)
        for child in children[v]:
            visit(child)
    visit(root)
    chart_number = {v: i for i, v in enumerate(traversal)}

    frames = {v: {} for v in vertices}
    frame_bits = 0
    for v, w in sorted(edges):
        p = local_labels[v][w]
        v_inverse = {value: key for key, value in local_labels[v].items()}
        raw = [v_inverse[x] for x in circle(charts[v], p)]
        # Only a cyclic offset and direction are stored at each local port.
        least = raw.index(min(raw))
        raw = raw[least:] + raw[:least]
        if raw[1] > raw[-1]:
            raw = raw[:1] + raw[:0:-1]
        for a, b in ((v, w), (w, v)):
            port = local_labels[a][b]
            desired = [local_labels[a][x] for x in raw]
            canonical = circle(charts[a], port)
            frames[a][port] = frame(canonical, desired)
            frame_bits += ceil(log2(2 * len(canonical)))
    assert frame_bits <= 12 * len(cells)

    records = []
    for v in traversal:
        records.append(dict(
            triangles=charts[v], frames=frames[v],
            parent_port=None if parent[v] is None else local_labels[v][parent[v]],
            children_ports=[local_labels[v][w] for w in children[v]],
        ))
    extra_pairs = [((chart_number[v], local_labels[v][w]),
                    (chart_number[w], local_labels[w][v]))
                   for v, w in sorted(seed - tree)]
    expected = {tuple(sorted(chart_number[v] for v in t)) for t in cells}
    return dict(records=records, extra_pairs=extra_pairs), expected, dict(
        tetrahedra=len(cells), vertices=len(vertices), edges=len(edges),
        seed_cycles=len(extra_pairs), frame_bits=frame_bits,
    )


def decode(code):
    records = code['records']
    partners = {}
    standard = {}
    for i, record in enumerate(records):
        for p, (offset, direction) in record['frames'].items():
            canonical = circle(record['triangles'], p)
            standard[i, p] = [canonical[(offset + direction * j) % len(canonical)]
                              for j in range(len(canonical))]
    def register(a, b):
        assert a != b and a[0] != b[0]
        assert len(standard[a]) == len(standard[b])
        if a in partners:
            assert partners[a] == b and partners[b] == a
            return False
        assert b not in partners
        partners[a], partners[b] = b, a
        return True
    def read_tree(i):
        nxt = i + 1
        for port in records[i]['children_ports']:
            assert nxt < len(records)
            register((i, port), (nxt, records[nxt]['parent_port']))
            nxt = read_tree(nxt)
        return nxt
    assert read_tree(0) == len(records)
    for a, b in code['extra_pairs']:
        register(a, b)
    seed_edges = len(partners) // 2
    rounds = 0
    while True:
        changed = False
        for i, record in enumerate(records):
            for px in record['frames']:
                if (i, px) not in partners:
                    continue
                j, qv = partners[i, px]
                for py in standard[i, px]:
                    index = standard[i, px].index(py)
                    ry = standard[j, qv][index]
                    if (j, ry) not in partners:
                        continue
                    k, sx = partners[j, ry]
                    index = standard[j, ry].index(qv)
                    tv = standard[k, sx][index]
                    changed |= register((i, py), (k, tv))
        rounds += 1
        if not changed:
            break
    assert set(partners) == set(standard)
    tetrahedra = Counter()
    for i, record in enumerate(records):
        for triangle in record['triangles']:
            tet = tuple(sorted([i] + [partners[i, p][0] for p in triangle]))
            assert len(set(tet)) == 4
            tetrahedra[tet] += 1
    assert set(tetrahedra.values()) == {4}
    return set(tetrahedra), dict(seed_edges=seed_edges,
                                propagated_edges=len(partners)//2-seed_edges,
                                closure_rounds=rounds)


def join_cycles(a, b):
    return normalized([(i, (i+1) % a, a+j, a+(j+1) % b)
                       for i in range(a) for j in range(b)])


def torus_grid(side):
    assert side >= 4
    def label(p):
        return sum((x % side) * side**i for i, x in enumerate(p))
    cells = []
    for origin in product(range(side), repeat=3):
        for axes in permutations(range(3)):
            current = list(origin)
            tet = [label(current)]
            for axis in axes:
                current[axis] += 1
                tet.append(label(current))
            cells.append(tet)
    return normalized(cells)


if __name__ == '__main__':
    fixtures = [('simplex_boundary', list(combinations(range(5), 4))),
                ('cycle_join', join_cycles(5, 7)), ('three_torus', torus_grid(4))]
    rng = Random(20261208)
    for name, cells in fixtures:
        order = sorted({v for t in cells for v in t})
        rng.shuffle(order)
        code, expected, counts = build_code(cells, order)
        recovered, result = decode(code)
        assert recovered == expected
        print(dict(fixture=name, **counts, **result))
