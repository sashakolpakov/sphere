"""Two full-link path writes with disjoint material chord/meridian balls."""
import json
from collections import defaultdict, deque

from verify_interleaved_two_hub_reset import (
    archive_edge_star, ed, faces, occurrence_split, point,
)
from verify_material_chord_reset import (
    cycle_join, induced_cells, named_edges, v_link_table,
)


def link_graph(t, u):
    graph = defaultdict(list)
    table = {}
    u_id = point(t, *u)
    seen = set()
    for tet in t.tetrahedra():
        i = tet.index()
        us = [j for j in range(4) if point(t, i, j) == u_id]
        if not us:
            continue
        assert len(us) == 1
        c = us[0]
        for f in range(4):
            if f == c or tet.triangle(f).index() in seen:
                continue
            seen.add(tet.triangle(f).index())
            a, b = [j for j in range(4) if j not in (c, f)]
            x, y = ed(t, i, c, a).index(), ed(t, i, c, b).index()
            assert x != y
            data = (i, f, c, {x: a, y: b}, ed(t, i, a, b).index())
            graph[x].append(y)
            graph[y].append(x)
            table.setdefault(frozenset((x, y)), data)
    return graph, table


def bfs(graph, start, end, forbidden=frozenset()):
    if start in forbidden or end in forbidden:
        return None
    parent = {start: None}
    queue = deque([start])
    while queue:
        x = queue.popleft()
        if x == end:
            path = []
            while x is not None:
                path.append(x)
                x = parent[x]
            return path[::-1]
        for y in graph[x]:
            if y not in parent and y not in forbidden:
                parent[y] = x
                queue.append(y)
    return None


def cell_table(t, cells):
    return [(i, f, t.tetrahedron(i).adjacentTetrahedron(f).index(),
             tuple(t.tetrahedron(i).adjacentGluing(f)[j] for j in range(4)))
            for i in sorted(cells) for f in range(4)]


def add_pair(t, u, ki, kj, force_edge=None):
    graph, table = link_graph(t, u)
    # Original source tetrahedra remain and specify actual endpoint germs.
    ends = [(ki[0], 0, ki[1]), (kj[0], 0, kj[1])]
    start, end = [ed(t, *ref).index() for ref in ends]
    if force_edge is None:
        path = bfs(graph, start, end)
    else:
        forced_id = ed(t, *force_edge).index()
        x, y = next(tuple(key) for key, data in table.items() if data[4] == forced_id)
        path = None
        for a, b in ((x, y), (y, x)):
            left = bfs(graph, start, a, {b, end})
            if left is None:
                continue
            right = bfs(graph, b, end, set(left))
            if right is not None:
                path = left + right
                break
        assert path is not None
    assert len(set(path)) == len(path)
    frames = []
    for j, (x, y) in enumerate(zip(path, path[1:])):
        i, f, c, coords, _ = table[frozenset((x, y))]
        a, b = (x, y) if j % 2 == 0 else (y, x)
        frames.append((i, f, (coords[a], coords[b], c)))
    old_size = t.size()
    s = len(frames)
    w = occurrence_split(t, [], u, face_frames=frames)
    info = {}
    t, _, w, remap = archive_edge_star(
        t, u, w, diagonal_ends=ends, private_info=info)
    assert all(remap[i] == i for i in range(old_size))
    keep = {name: (t.tetrahedron(i), corner) for name, (i, corner) in info.items()}
    w_keep = t.tetrahedron(w[0]), w[1]
    chord, = named_edges(t, ki, kj)
    ((i, f, _),) = faces(t, chord, point(t, *u))
    assert t.pachner(t.tetrahedron(i).triangle(f), True, False)
    assert t.pachner(t.tetrahedron(i).triangle(f))
    assert t.isValid() and t.isSphere()
    assert t.size() == old_size + 4*s+5
    private = {name: (tet.index(), corner) for name, (tet, corner) in keep.items()}
    private['w'] = w_keep[0].index(), w_keep[1]
    vertex_ids = {point(t, *ref) for ref in (ki, kj, *private.values())}
    assert len(vertex_ids) == 5
    chord, = named_edges(t, ki, kj)
    assert chord.degree() == 3
    cells = {e.simplex().index() for e in chord.embeddings()}
    assert len(cells) == 3
    assert {point(t, i, j) for i in cells for j in range(4)} == vertex_ids
    assert point(t, *u) not in vertex_ids
    ball, _ = induced_cells(t, cells)
    assert ball.isBall() and ball.countBoundaryTriangles() == 6
    assert ball.countVertices() == 5
    meridian = []
    for x, y in (('a', 'w'), ('w', 'b'), ('b', 'a')):
        edge, = named_edges(t, private[x], private[y])
        emb = edge.embedding(0)
        frame = emb.vertices()
        meridian.append((emb.simplex().index(), frame[0], frame[1]))
    return t, dict(path_length=s, added_tetrahedra=4*s+5,
                   cells=cells, vertex_ids=vertex_ids,
                   helper_edge=meridian[-1], meridian=meridian,
                   cells_before_future=cell_table(t, cells))


def check():
    m = 6
    t = cycle_join(m)
    u, v = (0, 0), (2*m, 1)
    reference = v_link_table(t, v, 8*m)
    t, first = add_pair(t, u, (0, 2), (4, 2))
    t, second = add_pair(t, u, (2, 2), (6, 2), first['helper_edge'])
    assert second['path_length'] > 2
    assert cell_table(t, first['cells']) == first['cells_before_future']
    assert first['vertex_ids'].isdisjoint(second['vertex_ids'])
    assert v_link_table(t, v, 8*m) == reference
    assert t.isSphere()
    return dict(sphere=True, final_tetrahedra=t.size(),
                path_lengths=[first['path_length'], second['path_length']],
                added=[first['added_tetrahedra'], second['added_tetrahedra']],
                vertex_disjoint_balls=True, first_ball_table_preserved=True,
                V_link_table_preserved=True,
                second_route_crosses_first_meridian_helper=True)


if __name__ == '__main__':
    print(json.dumps(check(), indent=2))
