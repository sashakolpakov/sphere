"""Decode a neutral forest from local marks without its edge-end registrations."""

from collections import defaultdict


def encode(vertices, p, forest):
    owner = {d: i for i, ports in enumerate(vertices) for d in ports}
    loops, outside, marks = {}, {}, set()
    groups = defaultdict(list)
    for i, cycle in enumerate(vertices):
        for d in cycle:
            if p[d] < 0:
                continue
            j = owner[p[d]]
            if j == i:
                loops[d] = p[d]
            else:
                groups[i, j].append(d)
    local_orders = {}
    for (i, j), darts in groups.items():
        if i > j:
            continue
        marked = [d for d in darts if d in forest]
        a = marked[0] if marked else darts[0]
        b = p[a]
        if marked:
            assert len(marked) == 1 and b in forest
            marks.update((a, b))
        else:
            outside[a] = b
        for root, ports in ((a, darts), (b, groups[j, i])):
            cut = ports.index(root)
            local_orders[root] = ports[cut:] + ports[:cut]
    return loops, outside, marks, local_orders


def decode(x, code):
    loops, outside, marks, orders = code
    solved = dict(loops)
    pending = set(marks)

    def register(a, b):
        first, second = orders[a], orders[b]
        assert len(first) == len(second)
        for i, d in enumerate(first):
            e = second[-i]
            solved[d], solved[e] = e, d

    for a, b in outside.items():
        register(a, b)
    while pending:
        for a in sorted(pending):
            d = x[a]
            while d in solved:
                d = x[solved[d]]
            if d in pending:
                assert a != d
                register(a, d)
                pending.difference_update((a, d))
                break
        else:
            raise AssertionError('No marked polygon becomes accessible')
    return [solved.get(d, -1) for d in range(len(x))]


def check(n):
    # A plane cycle of triple parallel edges. Omit the last bundle from the forest.
    # The three darts to the next vertex and the three incoming darts have opposite orders.
    vertices = [[] for _ in range(n)]
    x, p, edges = [], [], []

    def new(vertex):
        dart = len(x)
        x.append(-1)
        p.append(-1)
        vertices[vertex].append(dart)
        return dart

    for i in range(n):
        a = [new(i) for _ in range(3)]
        b = [new((i + 1) % n) for _ in range(3)]
        bundle = list(zip(a, reversed(b)))
        for d, e in bundle:
            p[d], p[e] = e, d
        edges.append(bundle)
    u, v = new(0), new(0)
    p[u], p[v] = v, u
    forest = {d for bundle in edges[:-1] for d in bundle[0]}
    for i in range(n - 1):
        polygon = [edges[i][0], edges[i - 1][1]]
        if i == 0:
            polygon.append((u, v))
        for j, (_, e) in enumerate(polygon):
            d = polygon[(j + 1) % len(polygon)][0]
            x[e], x[d] = d, e
    # Unused p-edges are in alternating paths ending at fresh unpaired ports.
    for d in range(len(x)):
        if x[d] < 0:
            e = new(0)
            x[d], x[e] = e, d
    assert decode(x, encode(vertices, p, forest)) == p


if __name__ == '__main__':
    for size in (3, 4, 9, 27):
        check(size)
    print('Recovered the parallel bundles, loops and all forest registrations from the marks.')
