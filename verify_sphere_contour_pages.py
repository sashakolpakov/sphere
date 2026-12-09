"""Check the edge rotation that forces pairwise alternating chords in a sphere."""

from collections import Counter, defaultdict
from itertools import combinations

from verify_vertex_merge import insert_arch


def edges(cycle):
    return list(zip(cycle, cycle[1:] + cycle[:1]))


def faces(tetrahedra):
    occurrences = defaultdict(list)
    for t, vertices in enumerate(tetrahedra):
        for f in range(4):
            occurrences[vertices[:f] + vertices[f + 1:]].append((t, f))
    return occurrences


def split_polygon(polygon, i, j):
    assert 1 < j-i < len(polygon)-1
    return polygon[i:j+1], polygon[j:] + polygon[:i+1]


def layered_disk(path, c, block_size):
    interior = path[1:-1]
    blocks = [interior[i:i+block_size] for i in range(0, len(interior), block_size)]
    assert all(len(block) == block_size for block in blocks)
    a, b = path[0], path[-1]
    upper = [a, *(v for block in blocks for v in reversed(block)), b]
    jumps = [(a, blocks[0][-1])]
    jumps.extend((first[0], second[-1]) for first, second in zip(blocks, blocks[1:]))
    jumps.append((blocks[-1][0], b))
    sides = [[path], [path + [c]]]
    present = {tuple(sorted(pair)) for side in sides for polygon in side for pair in edges(polygon)}
    for index, (u, v) in enumerate(jumps):
        side = sides[index % 2]
        position = next(i for i, polygon in enumerate(side) if u in polygon and v in polygon)
        polygon = side.pop(position)
        i, j = sorted((polygon.index(u), polygon.index(v)))
        assert tuple(sorted((u, v))) not in present
        side.extend(split_polygon(polygon, i, j))
        present.add(tuple(sorted((u, v))))

    pending = [polygon for side in sides for polygon in side]
    triangles = []
    while pending:
        polygon = pending.pop()
        if len(polygon) == 3:
            triangles.append(tuple(polygon))
            continue
        i, j = next((i, j) for i, j in combinations(range(len(polygon)), 2)
                    if 1 < j-i < len(polygon)-1
                    and tuple(sorted((polygon[i], polygon[j]))) not in present)
        present.add(tuple(sorted((polygon[i], polygon[j]))))
        pending.extend(split_polygon(polygon, i, j))
    return triangles, upper


def build_sphere(m, block_size=None):
    # B < A ensures the diagonal B(bottom)-A(top) in the prism triangulation.
    b, a, c = 0, 1, 2
    level = m + 3
    path = [a, *range(3, level), b]
    if block_size is None:
        disk = [(c, i, j) for i, j in zip(path, path[1:])]
        disk += [(a, i, j) for i, j in zip(path[1:], path[2:])]
        upper = path
    else:
        disk, upper = layered_disk(path, c, block_size)
    assert len(disk) == 2*m+1
    prism = []
    for face in disk:
        i, j, k = sorted(face)
        prism.extend([(i, j, k, k+level), (i, j, j+level, k+level),
                      (i, i+level, j+level, k+level)])
    boundary = [f for f, places in faces(prism).items() if len(places) == 1]
    cycle = path + [i+level for i in upper] + [c+level, c]
    cycle_edges = {tuple(sorted(pair)) for pair in edges(cycle)}
    by_edge = defaultdict(list)
    for face in boundary:
        for pair in combinations(face, 2):
            by_edge[pair].append(face)
    assert all(pair in by_edge for pair in cycle_edges)
    first, stack = set(), [boundary[0]]
    while stack:
        face = stack.pop()
        if face in first:
            continue
        first.add(face)
        for pair in combinations(face, 2):
            if pair not in cycle_edges:
                stack.extend(by_edge[pair])

    pole, anchor = 2*level, 2*level + 1
    tets = prism + [(*f, pole if f in first else anchor) for f in boundary]
    tets += [tuple(sorted((pole, anchor, i, j))) for i, j in edges(cycle)]
    assert len(tets) == 12*m + 17
    special = c, c+level, b+level
    return tets, cycle, pole, anchor, special


def crossings_on_edge(gluing, labels, t, i, j):
    """Traverse one link around a directed primal edge and record changes of tail label."""
    f = next(h for h in range(4) if h not in (i, j))
    initial = t, i, j, f
    crossings = []
    while True:
        u, chart = gluing[4*t + f]
        h, k = chart[i], chart[j]
        start, end = labels[4*t + i], labels[4*u + h]
        if start != end:
            crossings.append((start, end))
        f = 6 - h - k - chart[f]
        t, i, j = u, h, k
        if (t, i, j, f) == initial:
            return crossings


def verify(m, block_size=None):
    tets, cycle, pole, anchor, (d, e, f) = build_sphere(m, block_size)
    sides = faces(tets)
    g = [None] * (4 * len(tets))
    for (t, i), (u, j) in sides.values():
        p = tuple(j if k == i else tets[u].index(v) for k, v in enumerate(tets[t]))
        g[4*t + i] = u, p
        g[4*u + j] = t, tuple(p.index(k) for k in range(4))
    labels = [v for tet in tets for v in tet]
    active = [v for v in cycle if v not in (d, e)]
    supports = [(pole, v, anchor) for v in active]
    supports += [(pole, d, e), (pole, e, f), (d, anchor, e)]
    touched = set()
    for x, y, z in supports:
        support = tuple(sorted((x, y, z)))
        touched.update(combinations(support, 2))
        t, face = sides[support][0]
        g = insert_arch(g, t, face, tets[t].index(x), tets[t].index(y))
        _, back = g[-4]
        labels.extend((z, z, tets[t][back[2]], tets[t][back[3]]))
    assert len(g) == 4 * (14*m + 24)

    # Each protected leaf has precisely one side adjacency to the outside.
    contacts = Counter()
    for t in range(len(g) // 4):
        for face in range(4):
            u, p = g[4*t + face]
            for i in range(4):
                if i != face and labels[4*t + i] != labels[4*u + p[i]]:
                    contacts[labels[4*t + i], labels[4*u + p[i]]] += 1
    level = m + 3
    for i in range(3, level):
        assert (i, i+level) not in touched
        for leaf in (i, i+level):
            assert sum(n for (v, _), n in contacts.items() if v == leaf) == 1

    tet = next(t for t, vertices in enumerate(tets) if pole in vertices and anchor in vertices)
    order = crossings_on_edge(g, labels, tet, tets[tet].index(pole), tets[tet].index(anchor))
    entered = [end for start, end in order if start == pole]
    assert len(order) == 2 * len(active) and set(entered) == set(active)
    start = entered.index(active[0])
    assert any([entered[(start + sign*j) % len(entered)] for j in range(len(entered))]
               == active for sign in (1, -1))
    pos = {v: i for i, v in enumerate(entered)}
    for i, j in combinations(range(3, level), 2):
        a, b = sorted((pos[i], pos[i+level]))
        alternating = (a < pos[j] < b) != (a < pos[j+level] < b)
        expected = block_size is None or (i-3)//block_size != (j-3)//block_size
        assert alternating == expected
    return g


if __name__ == "__main__":
    for m in (2, 3, 5, 10, 20, 50):
        verify(m)
        print(f"{14*m + 24} tetrahedra, {m} pairwise alternating protected chords")
    for k in (2, 3, 5):
        verify(k*k, k)
        print(f"{14*k*k + 24} tetrahedra, {k} blocks of {k} reversed pairs")
