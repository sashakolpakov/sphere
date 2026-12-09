"""Fold source-path bigons and track the exact surviving source-edge forest.

The test uses fixed tetrahedron-corner records, not equality of old owner names.
"""
from collections import defaultdict, deque

import regina as R

from verify_doubled_fan_pair_merger import join_named
from verify_whole_source_archive_clone import (
    initial, insert_chip, split_chip, edge_ref,
)


def prepared(with_labels=False, complete=False):
    tri, names, path = initial()
    tri, names = insert_chip(tri, names, path, 'm')
    active = {'m': path}
    records = []
    splits = [
        ('m', 'x4', 'mL', 'mR'),
        ('mL', 'x2', 'mLL', 'mLR'),
        ('mR', 'x6', 'mRL', 'mRR'),
        ('mLR', 'x3', 'mLRL', 'mLRR'),
    ]
    if complete:
        splits += [('mRL', 'x5', 'mRLL', 'mRLR'),
                   ('mRR', 'x7', 'mRRL', 'mRRR')]
    for owner, pivot, left, right in splits:
        tri, names, lp, rp = split_chip(
            tri, names, owner, active.pop(owner), pivot, left, right)
        active[left], active[right] = lp, rp
        records.extend([(owner, left, 'L'), (owner, right, 'R'), (owner, pivot, 'P')])
    refs = []
    labelled = []
    for a, b, role in records:
        rr = edge_ref(tri, names, a, b)
        refs.extend(rr)
        labelled.extend((i, names[i].index(a), names[i].index(b), role) for i, _ in rr)
    if with_labels:
        return tri, names, refs, labelled
    return tri, names, refs


def vertex_named(tri, names, name):
    found = {tri.tetrahedron(i).vertex(c.index(name)).index()
             for i, c in enumerate(names) if name in c}
    assert len(found) == 1, (name, found)
    return next(iter(found))


def source_tree(tri, refs):
    actual = {tri.tetrahedron(i).edge(e).index() for i, e in refs}
    adj = defaultdict(list)
    for index in actual:
        edge = tri.edge(index)
        a, b = edge.vertex(0).index(), edge.vertex(1).index()
        assert a != b
        adj[a].append((b, index))
        adj[b].append((a, index))
    seen = set()
    todo = [next(iter(adj))]
    while todo:
        a = todo.pop()
        if a in seen:
            continue
        seen.add(a)
        todo.extend(b for b, _ in adj[a])
    assert seen == set(adj)
    assert len(actual) == len(adj) - 1, (len(actual), len(adj))
    return adj, actual


def B_inventory(tri, B):
    radials = defaultdict(set)
    source_faces = defaultdict(dict)
    for i, tet in enumerate(tri.tetrahedra()):
        vertices = [tet.vertex(c).index() for c in range(4)]
        if B not in vertices:
            continue
        assert vertices.count(B) == 1
        bc = vertices.index(B)
        for c, v in enumerate(vertices):
            if c != bc:
                e = R.Edge3.edgeNumber[bc][c]
                radials[v].add(tet.edge(e).index())
        for f in range(4):
            if f == bc:
                continue
            others = [c for c in range(4) if c not in (f, bc)]
            e = R.Edge3.edgeNumber[others[0]][others[1]]
            source_faces[tet.edge(e).index()].setdefault(tet.triangle(f).index(), (i, f))
    return radials, source_faces


def nearest_shared_path(tri, names, refs, pivot):
    adj, _ = source_tree(tri, refs)
    B = vertex_named(tri, names, 'B')
    z = vertex_named(tri, names, pivot)
    radials, faces = B_inventory(tri, B)
    assert len(radials[z]) == 2, (pivot, radials[z])
    parent = {z: None}
    queue = deque([z])
    stop = None
    while queue:
        a = queue.popleft()
        if len(radials[a]) == 1:
            stop = a
            break
        for b, edge in adj[a]:
            if b not in parent:
                parent[b] = (a, edge)
                queue.append(b)
    assert stop is not None
    path, edges = [stop], []
    while parent[path[-1]] is not None:
        b, e = parent[path[-1]]
        assert len(faces[e]) == 2, (e, faces[e])
        path.append(b)
        edges.append(e)
    assert path[-1] == z
    return B, z, path, edges, faces


def fold(tri, names, refs, pivot):
    old_size = tri.size()
    old_adj, old_edges = source_tree(tri, refs)
    B, z, path, edges, faces = nearest_shared_path(tri, names, refs, pivot)
    chosen = [ref for e in edges for ref in faces[e].values()]
    assert len(chosen) == 2 * len(edges)
    opened = []
    for i, f in chosen:
        tet = tri.tetrahedron(i)
        opened.append((i, f))
        opened.append((tet.adjacentTetrahedron(f).index(), tet.adjacentGluing(f)[f]))
    out = R.Triangulation3(tri)
    for i, f in chosen:
        out.tetrahedron(i).unjoin(f)
    assert out.isValid() and out.isBall()
    cut_labels = [[tet.vertex(c).index() for c in range(4)] for tet in out.tetrahedra()]
    groups = defaultdict(list)
    for i, f in opened:
        key = tuple(sorted(cut_labels[i][:f] + cut_labels[i][f+1:]))
        groups[key].append((i, f))
    assert len(groups) == 2 * len(edges)
    for group in groups.values():
        assert len(group) == 2, group
        join_named(out, cut_labels, *group)
    assert out.size() == old_size
    assert out.isValid() and out.isClosed() and out.isSphere()
    for name in ('B', 'x1', 'x2', 'x3', 'x4', 'x6', 'x8'):
        vertex_named(out, names, name)
    new_B = vertex_named(out, names, 'B')
    new_z = vertex_named(out, names, pivot)
    new_radials, new_faces = B_inventory(out, new_B)
    assert len(new_radials[new_z]) == 1
    new_adj, new_edges = source_tree(out, refs)
    assert len(new_adj) - len(old_adj) == len(edges)
    assert len(new_edges) - len(old_edges) == len(edges)

    # Every old path edge has two surviving copies, each with one B face.
    for edge in edges:
        old_refs = [(i, e) for i, e in refs if tri.tetrahedron(i).edge(e).index() == edge]
        copies = {out.tetrahedron(i).edge(e).index() for i, e in old_refs}
        assert len(copies) == 2
        assert all(len(new_faces[e]) == 1 for e in copies)
    # Off-path semantic edges retain a single physical copy.
    for edge in old_edges - set(edges):
        old_refs = [(i, e) for i, e in refs if tri.tetrahedron(i).edge(e).index() == edge]
        copies = {out.tetrahedron(i).edge(e).index() for i, e in old_refs}
        assert len(copies) == 1
    return out, dict(pivot=pivot, path_edges=len(edges),
                     source_vertices=len(new_adj), source_edges=len(new_edges),
                     boundary_triangles=len(opened))


def deterministic_source_quotient(tri, names, labelled):
    """Compute the forced labelled quotient without knowing old vertex names."""
    edges = set()
    original = set()
    projection = {}
    for i, ca, cb, role in labelled:
        a = tri.tetrahedron(i).vertex(ca).index()
        b = tri.tetrahedron(i).vertex(cb).index()
        edges.add((a, b, role))
        original.add((names[i][ca], names[i][cb], role))
        assert projection.setdefault(a, names[i][ca]) == names[i][ca]
        assert projection.setdefault(b, names[i][cb]) == names[i][cb]
    parent = {v: v for v in projection}

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    merges = 0
    while True:
        transitions = {}
        changed = False
        for a, b, role in edges:
            for src, dst, label in ((a, b, role), (b, a, '-' + role)):
                key = (find(src), label)
                target = find(dst)
                if key not in transitions:
                    transitions[key] = target
                elif find(transitions[key]) != target:
                    parent[target] = find(transitions[key])
                    merges += 1
                    changed = True
                    break
            if changed:
                break
        if not changed:
            break
    class_names = defaultdict(set)
    for v, name in projection.items():
        class_names[find(v)].add(name)
    assert all(len(group) == 1 for group in class_names.values())
    decoded_names = {v: next(iter(group)) for v, group in class_names.items()}
    assert len(set(decoded_names.values())) == len(decoded_names)
    decoded = {(decoded_names[find(a)], decoded_names[find(b)], role)
               for a, b, role in edges}
    assert decoded == original
    return dict(quotient_vertices=len(class_names), quotient_edges=len(decoded),
                forced_vertex_folds=merges)


def complete_contour_check(tri, names, refs, labelled):
    """Audit full resolution against the original tree, not a stored fold order."""
    adj, edges = source_tree(tri, refs)
    B = vertex_named(tri, names, 'B')
    rays, faces = B_inventory(tri, B)
    assert all(len(rays[v]) == 1 for v in adj)
    assert all(len(faces[e]) == 1 for e in edges)
    ends = [v for v in adj if len(adj[v]) == 1]
    assert len(ends) == 2 and max(map(len, adj.values())) == 2
    path = [ends[0]]
    while path[-1] != ends[1]:
        following = [v for v, _ in adj[path[-1]]
                     if len(path) == 1 or v != path[-2]]
        assert len(following) == 1
        path.append(following[0])

    projection = {}
    children = defaultdict(dict)
    for i, ca, cb, role in labelled:
        a, b = names[i][ca], names[i][cb]
        assert children[a].setdefault(role, b) == b
        for corner in (ca, cb):
            vertex = tri.tetrahedron(i).vertex(corner).index()
            assert projection.setdefault(vertex, names[i][corner]) == names[i][corner]
    roots = set(children) - {b for row in children.values() for b in row.values()}
    assert len(roots) == 1

    def contour(a):
        word = [a]
        for role in ('L', 'P', 'R'):
            if role in children.get(a, {}):
                word.extend(contour(children[a][role]))
                word.append(a)
        return word

    expected = contour(next(iter(roots)))
    actual = [projection[v] for v in path]
    assert actual == expected or actual[::-1] == expected
    return dict(vertices=len(adj), edges=len(edges), contour_vertices=len(actual))


def check():
    tri, names, refs, labelled = prepared(with_labels=True)
    steps = []
    for pivot in ('x2', 'x6', 'x3', 'x4'):
        tri, step = fold(tri, names, refs, pivot)
        steps.append(step)
    quotient = deterministic_source_quotient(tri, names, labelled)
    for terminal in ('mLL', 'mLRL', 'mLRR', 'mRL', 'mRR'):
        tri, step = fold(tri, names, refs, terminal)
        steps.append(step)
    complete = complete_contour_check(tri, names, refs, labelled)
    complete_quotient = deterministic_source_quotient(tri, names, labelled)
    assert sum(step['path_edges'] for step in steps) == complete_quotient['quotient_edges']
    return dict(tetrahedra=tri.size(), folds=steps, pivot_decoder=quotient,
                complete_contour=complete, complete_decoder=complete_quotient)


if __name__ == '__main__':
    print(check())
