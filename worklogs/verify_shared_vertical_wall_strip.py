"""Check the parameter boundary of a rounded vertical wall with mixed trace types."""

from collections import defaultdict

import regina


def wall_edges(traces):
    sides = ('left', 'right')
    banks = {side: (side, 0) for side in sides}
    panel = [(banks['left'], banks['right'])]
    traces_at = []
    for t, changed in enumerate(traces, start=1):
        assert changed and set(changed) <= set(sides)
        side_edges = []
        for side in changed:
            previous = banks[side]
            banks[side] = (side, t)
            side_edges.append((('horizontal', t, side), (previous, banks[side])))
        traces_at.append(side_edges)
        panel.append((banks['left'], banks['right']))
    return panel, traces_at


def cells(traces, compressed):
    panel, trace_at = wall_edges(traces)
    total = len(panel)
    table = []
    for t, endpoints in enumerate(panel):
        axis = ('panel', t)
        if compressed:
            if t in (0, total-1):
                end = 0 if t == 0 else total
                table.extend([(axis, endpoints, end), (axis, endpoints, 'f')])
        else:
            table.extend([(axis, endpoints, t), (axis, endpoints, t+1)])
    for t, horizontal_edges in enumerate(trace_at, start=1):
        for axis, endpoints in horizontal_edges:
            table.append((axis, endpoints, 'f' if compressed else t))
    return table


def triangulate(table):
    tri = regina.Triangulation3()
    faces = defaultdict(list)
    for axis, endpoints, blue in table:
        tet = tri.newTetrahedron()
        labels = (*endpoints, 'a', 'b')
        for face in range(4):
            if face < 2:
                key = ('blue', blue, labels[1-face])
            else:
                key = ('red', axis, labels[5-face])
            faces[key].append((tet, face, labels))
    boundary = {}
    for key, occurrences in faces.items():
        if len(occurrences) == 1:
            boundary[key], = occurrences
            continue
        first, second = occurrences
        tet, face, labels = first
        other, opposite, dest = second
        mapping = [opposite if i == face else dest.index(name)
                   for i, name in enumerate(labels)]
        tet.join(face, other, regina.Perm4(*mapping))
    return tri, boundary


def boundary_signature(boundary):
    classes = {'vertex': defaultdict(set), 'edge': defaultdict(set)}
    for face_key, (tet, face, labels) in boundary.items():
        corners = [i for i in range(4) if i != face]
        for q, i in enumerate(corners):
            classes['vertex'][tet.vertex(i).index()].add((face_key, labels[i]))
            for j in corners[q+1:]:
                edge = tet.edge(regina.Edge3.edgeNumber[i][j])
                classes['edge'][edge.index()].add((face_key, frozenset((labels[i], labels[j]))))
    return {kind: frozenset(frozenset(occurrences) for occurrences in parts.values())
            for kind, parts in classes.items()}


def check():
    traces = [('left',), ('right',), ('left', 'right'), ('left',), ('right', 'left')]
    before, old = triangulate(cells(traces, False))
    after, new = triangulate(cells(traces, True))
    assert before.isValid() and after.isValid() and before.isBall() and after.isBall()
    assert old.keys() == new.keys()
    assert boundary_signature(old) == boundary_signature(new)
    compressed = cells(traces, True)
    central = {t.edge(5).index() for t, (_, _, column) in zip(after.tetrahedra(), compressed)
               if column == 'f'}
    middle, = central
    link = [compressed[occ.simplex().index()][0] for occ in after.edge(middle).embeddings()]
    assert len(link) == 2 + sum(map(len, traces))
    end_panels = [i for i, axis in enumerate(link) if axis[0] == 'panel']
    a, b = end_panels
    left = link[a+1:b]
    right = link[b+1:] + link[:a]
    assert all(group and len({axis[2] for axis in group}) == 1 for group in (left, right))
    assert left[0][2] != right[0][2]
    for group in (left, right):
        times = [axis[1] for axis in group]
        assert times in (sorted(times),sorted(times,reverse=True))
    print(dict(panels=len(traces)+1, horizontal_occurrences=sum(map(len,traces)),
               before=before.size(), after=after.size(), boundary_triangles=len(old),
               shared_row_degree=len(link)))


if __name__ == '__main__':
    check()
