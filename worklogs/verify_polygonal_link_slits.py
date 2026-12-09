"""Build the polygon filler as actual tetrahedra and check its opposite-pole inverse."""

from collections import Counter, defaultdict

import regina

from verify_rainbow_link_slits import suspension


def source():
    rows, active, opposite = suspension()
    n = len(rows[0])
    tri = regina.Triangulation3()
    tets = [tri.newTetrahedron() for _ in range(2*n)]
    for c, row in enumerate(rows):
        for a, b in enumerate(row):
            tets[a].join(c, tets[n+b], regina.Perm4())
    return tri, active | {n + b for b in active}, opposite | {n + b for b in opposite}


def disk(colours, palette=range(3)):
    """Each triangle lists its three edges as (edge token, opposite colour)."""
    vertices = list(enumerate(colours))
    edges = [("rim", i) for i in range(len(colours))]
    triangles = []
    while len(vertices) > 3:
        ear = next((i for i in range(1, len(vertices))
                    if vertices[i-1][1] != vertices[(i+1) % len(vertices)][1]), None)
        if ear is None:
            break
        before, after = ear-1, (ear+1) % len(vertices)
        diagonal = ("diagonal", len(triangles))
        triangles.append([(edges[before], vertices[after][1]),
                          (edges[ear], vertices[before][1]), (diagonal, vertices[ear][1])])
        edges[before] = diagonal
        edges.pop(ear)
        vertices.pop(ear)
    if len(vertices) == 3:
        triangles.append([(edges[i], vertices[(i+2) % 3][1]) for i in range(3)])
    else:
        centre, = set(palette) - {colour for _, colour in vertices}
        for i, edge in enumerate(edges):
            first, second = vertices[i], vertices[(i+1) % len(vertices)]
            triangles.append([(edge, centre), (("spoke", second[0]), first[1]),
                              (("spoke", first[0]), second[1])])
    return triangles


def link_graph(tri, active, pole=3):
    palette = [c for c in range(4) if c != pole]
    sides = {min(active): 0}
    pending = list(sides)
    while pending:
        t = pending.pop()
        for c in palette:
            u = tri.tetrahedron(t).adjacentTetrahedron(c).index()
            assert u in active
            if u not in sides:
                sides[u] = 1 - sides[t]
                pending.append(u)
            assert sides[u] != sides[t]
    assert set(sides) == active
    info = {}
    neighbours = defaultdict(list)
    for t in sorted(active):
        if sides[t]:
            continue
        tet = tri.tetrahedron(t)
        for index, c in enumerate(palette):
            i, j = palette[(index+1) % 3], palette[(index+2) % 3]
            a, b = tet.edge(pole, i).index(), tet.edge(pole, j).index()
            info[a] = (i, tet.vertex(i).index())
            info[b] = (j, tet.vertex(j).index())
            opposite = tet.adjacentTetrahedron(c).index()
            neighbours[a].append((b, (t, opposite, c)))
            neighbours[b].append((a, (opposite, t, c)))
    return info, neighbours


def paths(tri, active, limit):
    info, neighbours = link_graph(tri, active)
    def extend(vertices, rims, names):
        v = vertices[-1]
        if len(rims) >= 2 and info[v][0] == info[vertices[0]][0]:
            yield [info[u][0] for u in vertices[:-1]], rims, list(names), (vertices[0], v)
        if len(rims) == limit:
            return
        for u, rim in neighbours[v]:
            name = info[u][1]
            if name not in names:
                yield from extend(vertices+[u], rims+[rim], names | {name})
    for start in sorted(info):
        yield from extend([start], [], {info[start][1]})


def install(tri, colours, rims, pole=3):
    cells = disk(colours, [c for c in range(4) if c != pole])
    old = tri.size()
    cones = [[tri.newTetrahedron() for _ in cells] for _ in range(2)]
    identity = regina.Perm4()
    for t, _, c in rims:
        tri.tetrahedron(t).unjoin(c)
    for i in range(len(cells)):
        cones[0][i].join(pole, cones[1][i], identity)
    for side in range(2):
        pending = {}
        for i, edges in enumerate(cells):
            for edge, c in edges:
                if edge[0] == "rim":
                    rim = rims[edge[1]]
                    assert rim[2] == c
                    cones[side][i].join(c, tri.tetrahedron(rim[side]), identity)
                elif edge in pending:
                    partner = pending.pop(edge)
                    cones[side][i].join(c, cones[side][partner], identity)
                else:
                    pending[edge] = i
        assert not pending
    return set(range(old, tri.size()))


def read_partition(tri, opposite):
    classes = defaultdict(set)
    for t in opposite:
        for c in range(3):
            classes[tri.tetrahedron(t).vertex(c).index()].add((t, c))
    return {frozenset(block) for block in classes.values()}


def check_child(parent, active, opposite, data):
    colours, rims, _, (start, end) = data
    info, _ = link_graph(parent, active)
    orig = read_partition(parent, opposite)
    endpoints = {info[start][1], info[end][1]}
    merged = [block for block in orig
              if parent.tetrahedron(min(block)[0]).vertex(min(block)[1]).index() in endpoints]
    expected = orig - set(merged)
    if merged:
        expected.add(frozenset().union(*merged))
    tri = regina.Triangulation3(parent)
    additions = install(tri, colours, rims)
    assert len(additions) <= 2*len(rims)
    assert tri.isSphere()
    assert read_partition(tri, opposite) == expected
    assert {tri.tetrahedron(t).vertex(3).index() for t in active | additions}.isdisjoint(
        {tri.tetrahedron(t).vertex(3).index() for t in opposite})
    link_graph(tri, active | additions)
    return tri, active | additions


if __name__ == "__main__":
    tri, active, opposite = source()
    counts = Counter()
    second = Counter()
    for data in paths(tri, active, 5):
        child, enlarged = check_child(tri, active, opposite, data)
        counts[len(data[1])] += 1
        if counts[len(data[1])] == 1:
            for next_data in paths(child, enlarged, 3):
                check_child(child, enlarged, opposite, next_data)
                second[len(next_data[1])] += 1
    print("First moves by path length", counts)
    print("Moves from representative children", second)
