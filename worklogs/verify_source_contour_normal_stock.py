"""Normalize a fully resolved source block to an ordinary refined C5 join.

The source-tree quotient is retained on the new fine axis.  This checks
initial stock and exterior face maps, not later spatial rewiring.
"""

from verify_source_path_bigon_folds import (
    R, prepared, fold, source_tree, vertex_named,
    complete_contour_check, deterministic_source_quotient,
)
from verify_doubled_fan_pair_merger import replace_patch


def check():
    tri, names, refs, labelled = prepared(with_labels=True, complete=True)
    for leaf in ('x2', 'x6', 'x3', 'x4', 'x5', 'x7', 'mLL', 'mLRL',
                 'mLRR', 'mRLL', 'mRLR', 'mRRL', 'mRRR'):
        tri, _ = fold(tri, names, refs, leaf)
    contour = complete_contour_check(tri, names, refs, labelled)
    actual_names = [[tet.vertex(c).index() for c in range(4)]
                    for tet in tri.tetrahedra()]
    old_semantics = {}
    for row, semantic in zip(actual_names, names):
        for v, name in zip(row, semantic):
            assert old_semantics.setdefault(v, name) == name

    adjacency, _ = source_tree(tri, refs)
    for end in ('x1', 'x8'):
        occurrences = [(i, R.Edge3.edgeNumber[row.index('m')][row.index(end)])
                       for i, row in enumerate(names) if 'm' in row and end in row]
        edge, = {tri.tetrahedron(i).edge(e).index() for i, e in occurrences}
        a, b = [tri.edge(edge).vertex(c).index() for c in (0, 1)]
        adjacency[a].append((b, edge))
        adjacency[b].append((a, edge))
    start = vertex_named(tri, names, 'x1')
    end = vertex_named(tri, names, 'x8')
    path = [start]
    while path[-1] != end:
        next_vertex = [v for v, _ in adjacency[path[-1]]
                       if len(path) == 1 or v != path[-2]]
        assert len(next_vertex) == 1
        path.append(next_vertex[0])
    assert len(path) == len(adjacency) and len(set(path)) == len(path)
    fine_order = [old_semantics[v] for v in path if old_semantics[v].startswith('x')]
    assert fine_order == [f'x{i}' for i in range(1, 9)]

    poles = [vertex_named(tri, names, u) for u in ('A', 'Up', 'B', 'Um', 'C')]
    removed = [i for i, row in enumerate(names) if 'x0' not in row and 'x9' not in row]
    outside = [i for i in range(tri.size()) if i not in set(removed)]
    replacement = [[a, b, p, q]
                   for a, b in zip(poles, poles[1:] + poles[:1])
                   for p, q in zip(path, path[1:])]
    out, out_names, new_ids = replace_patch(tri, actual_names, removed, replacement)
    assert out.isSphere()
    # The replacement helper copies surviving old tetrahedra in this order.
    old_to_new = {old: new for new, old in enumerate(outside)}
    for old, new in old_to_new.items():
        for f in range(4):
            neighbour = tri.tetrahedron(old).adjacentTetrahedron(f).index()
            if neighbour in old_to_new:
                assert out.tetrahedron(new).adjacentTetrahedron(f).index() == old_to_new[neighbour]
                assert out.tetrahedron(new).adjacentGluing(f) == tri.tetrahedron(old).adjacentGluing(f)

    source_edges = {(actual_names[i][ca], actual_names[i][cb], role)
                    for i, ca, cb, role in labelled}
    new_labelled = []
    for i, row in enumerate(out_names):
        for a, b, role in source_edges:
            if a in row and b in row:
                new_labelled.append((i, row.index(a), row.index(b), role))
    semantics = [[old_semantics[v] for v in row] for row in out_names]
    quotient = deterministic_source_quotient(out, semantics, new_labelled)
    assert len(new_ids) == 5 * (len(path) - 1)
    return dict(before=tri.size(), after=out.size(), fixed_exterior=len(outside),
                original_contour=contour, refined_fine_edges=len(path) - 1,
                original_fine_order=fine_order, decoder=quotient)


if __name__ == '__main__':
    print(check())
