"""Check the constant-boundary archive pockets after full source resolution.

This audits actual face cuts and source-edge occurrences.  It does not
infer a growth estimate or a later spatial-source inverse from the fixture.
"""

from collections import defaultdict

from verify_source_path_bigon_folds import (
    R, prepared, fold, source_tree, vertex_named,
)


def reachable_tetrahedra(tri, start):
    seen, todo = set(), [start]
    while todo:
        i = todo.pop()
        if i in seen:
            continue
        seen.add(i)
        for f in range(4):
            other = tri.tetrahedron(i).adjacentTetrahedron(f)
            if other is not None:
                todo.append(other.index())
    return seen


def check():
    tri, names, refs, labelled = prepared(with_labels=True)
    for leaf in ('x2', 'x6', 'x3', 'x4', 'mLL', 'mLRL',
                 'mLRR', 'mRL', 'mRR'):
        tri, _ = fold(tri, names, refs, leaf)
    active = {'mLL': ('x1', 'x2'), 'mLRL': ('x2', 'x3'),
              'mLRR': ('x3', 'x4'), 'mRL': ('x4', 'x6'),
              'mRR': ('x6', 'x8')}
    all_source_edges = source_tree(tri, refs)[1]
    archive = {i for i, row in enumerate(names)
               if 'B' in row and any(v.startswith('m') for v in row)
               and not {'Up', 'Um'}.intersection(row)}
    seen_cells, seen_edges, records = set(), set(), []
    for owner, ends in active.items():
        for x in ends:
            cap_faces = []
            for u in ('Up', 'Um'):
                wanted = {u, 'B', owner, x}
                i, = [i for i, row in enumerate(names) if set(row) == wanted]
                cap_faces.append((i, names[i].index(u)))
            triangles = [tri.tetrahedron(i).triangle(f) for i, f in cap_faces]
            assert triangles[0] != triangles[1]
            assert ({triangles[0].edge(j).index() for j in range(3)}
                    == {triangles[1].edge(j).index() for j in range(3)})
            assert len({triangles[0].vertex(j).index() for j in range(3)}) == 3

            cut = R.Triangulation3(tri)
            for i, f in cap_faces:
                cut.tetrahedron(i).unjoin(f)
            assert cut.isValid() and cut.countComponents() == 2
            assert all(child.isBall() for child in cut.triangulateComponents())
            outside = reachable_tetrahedra(cut, cap_faces[0][0])
            assert cap_faces[1][0] in outside
            inside = set(range(cut.size())) - outside
            assert inside <= archive and not inside.intersection(seen_cells)
            boundary = [(i, f) for i in inside for f in range(4)
                        if cut.tetrahedron(i).adjacentTetrahedron(f) is None]
            assert len(boundary) == 2

            edges = {tri.tetrahedron(i).edge(e).index() for i, e in refs
                     if i in inside}
            assert not edges.intersection(seen_edges)
            # The entire original edge star lies in this same pocket.
            assert all(i in inside for i, e in refs
                       if tri.tetrahedron(i).edge(e).index() in edges)
            adjacency = defaultdict(list)
            for e in edges:
                a, b = [tri.edge(e).vertex(j).index() for j in (0, 1)]
                adjacency[a].append(b)
                adjacency[b].append(a)
            ends_of_path = [v for v, row in adjacency.items() if len(row) == 1]
            assert len(ends_of_path) == 2
            assert all(len(row) <= 2 for row in adjacency.values())
            assert len(adjacency) == len(edges) + 1
            m = vertex_named(tri, names, owner)
            assert m in ends_of_path
            if x not in ('x1', 'x8'):
                assert vertex_named(tri, names, x) in ends_of_path
                assert len(inside) == 2 * (len(edges) - 1)
            else:
                # The unmarked initial root-to-base-end edge adds one
                # more segment to the augmented contour in this pocket.
                assert len(inside) == 2 * len(edges)
            seen_cells.update(inside)
            seen_edges.update(edges)
            records.append(dict(owner=owner, endpoint=x,
                                tetrahedra=len(inside), source_edges=len(edges)))
    assert seen_cells == archive
    assert seen_edges == all_source_edges
    return dict(sphere_tetrahedra=tri.size(), pockets=records,
                archived_tetrahedra=len(archive), contour_edges=len(seen_edges))


if __name__ == '__main__':
    print(check())
