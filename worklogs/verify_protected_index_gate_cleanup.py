"""Native two-face gate and the protected-index four-face alternative.

The bounded cleanup search is relative to the actual midpoint star.
It preserves the index and data edges through surviving embeddings,
and does not constitute an impossibility theorem.
"""
import argparse
import json
from collections import deque
from pathlib import Path

from verify_moving_bracketed_pockets import (
    R, cut_cycle, cycle_join, ed, faces, named_edges, point, read, single,
)
from binding_guard_charts import subdivide_face


def side_read(t, u, y, x, h):
    axis, = named_edges(t, u, y)
    positions = {em.simplex().triangle(em.vertices()[3]).index(): j
                 for j, em in enumerate(axis.embeddings())}
    cuts = []
    for ref in (x, h):
        hit, = faces(t, axis, point(t, *ref))
        cuts.append(positions[t.tetrahedron(hit[0]).triangle(hit[1]).index()])
    assert t.zeroTwoMove(axis, *cuts)


def edge_ref(edge):
    em = edge.embedding(0)
    return em.simplex().index(), em.vertices()[0], em.vertices()[1]


def two_face_gate():
    t = cycle_join(5)
    u, v, h = (0, 0), (0, 1), (0, 2)
    c = single(t, u, v, h)
    x = single(t, u, v, c)
    tail = single(t, u, v, x)
    y = single(t, u, v, h)
    other = single(t, u, v, h)
    before = t.size()
    read(t, u, v, x, y)
    side_read(t, u, y, x, h)
    cuts = []
    for axis in named_edges(t, u, v):
        hit, = faces(t, axis, point(t, *c))
        cuts.append(hit[:2])
    assert len(cuts) == 2
    cut_cycle(t, c, cuts)
    bridge = ed(t, t.size() - 1, 0, 1)
    assert bridge.degree() == 2 and t.move20(bridge) and t.isSphere()
    assert t.size() == before + 4
    assert len(named_edges(t, u, v)) == len(named_edges(t, u, h)) == 1
    assert all(len(named_edges(t, a, b)) == 1
               for a, b in ((x, y), (x, h), (x, tail), (h, other)))
    return dict(before=before, after=t.size(), singleton_UV=True,
                singleton_Uh=True, xy_and_xh_retained=True,
                source_tail_and_other_target_retained=True)


def protected_fixture():
    t = cycle_join(5)
    refs = dict(U=(0, 0), V=(0, 1), h=(0, 2))
    refs['x'] = single(t, refs['U'], refs['V'], refs['h'])
    refs['tail'] = single(t, refs['U'], refs['V'], refs['x'])
    refs['y'] = single(t, refs['U'], refs['V'], refs['h'])
    refs['other'] = single(t, refs['U'], refs['V'], refs['h'])
    old_labels = {name: point(t, *ref) for name, ref in refs.items()}
    rows = [[tet.vertex(j).index() for j in range(4)] for tet in t.tetrahedra()]
    index, = named_edges(t, refs['h'], refs['x'])
    page, = faces(t, index, point(t, *refs['U']))
    initial = t.size()
    t, rows = subdivide_face(t, rows, page[0], page[1], 'midpoint')
    refs = {name: next((i, j) for i, row in enumerate(rows)
                       for j, value in enumerate(row) if value == label)
            for name, label in old_labels.items()}
    refs['c'] = next((i, j) for i, row in enumerate(rows)
                     for j, value in enumerate(row) if value == 'midpoint')
    u, v, h, x, y = [refs[name] for name in ('U', 'V', 'h', 'x', 'y')]
    index, = named_edges(t, h, x)
    index_mark = edge_ref(index)
    assert all(point(t, em.simplex().index(), j) != point(t, *u)
               for em in index.embeddings() for j in range(4))

    read(t, u, v, x, y)
    side_read(t, u, y, x, h)
    data, = named_edges(t, x, y)
    data_mark = edge_ref(data)
    cid, uid, vid, hid = [point(t, *refs[name]) for name in ('c', 'U', 'V', 'h')]
    cuts = []
    for face in t.triangles():
        labels = {face.vertex(j).index() for j in range(3)}
        if labels in ({cid, uid, vid}, {cid, hid, vid}):
            em = face.embedding(0)
            cuts.append((em.simplex().index(), em.face()))
    assert len(cuts) == 4
    before_split = t.size()
    cut_cycle(t, refs['c'], cuts)
    bridge = ed(t, t.size() - 1, 0, 1)
    assert bridge.degree() == 4 and t.isSphere()
    assert len(named_edges(t, u, v)) == 2
    return t, refs, [index_mark, data_mark], bridge.index(), initial, before_split


def core_inventory(t, refs, marks, first_cap):
    roles = {point(t, *ref): name for name, ref in refs.items() if name != 'c'}
    marked_cells = {em.simplex().index() for ref in marks
                    for em in ed(t, *ref).embeddings()}
    result = []
    for edge in t.edges():
        incident = {em.simplex().index() for em in edge.embeddings()}
        if not incident.intersection(range(first_cap, t.size())):
            continue
        names = [roles.get(edge.vertex(j).index(), 'midpoint-copy') for j in (0, 1)]
        result.append(dict(endpoints=names, degree=edge.degree(),
                           loop=edge.vertex(0) == edge.vertex(1),
                           legal20=t.has20(edge), legal32=t.hasPachner(edge),
                           meets_marked_edge_star=bool(incident & marked_cells)))
    return result


def relative_search(initial, uv_refs, marks, depth):
    queue = deque([(initial, uv_refs, marks, [])])
    seen = set()
    count = 0
    while queue:
        t, refs, marks, path = queue.popleft()
        key = (t.tightEncoding(), tuple(refs), tuple(marks),
               tuple(tet.index() for tet in t.tetrahedra() if tet.isLocked()))
        if key in seen:
            continue
        seen.add(key)
        count += 1
        ends = {point(t, *ref) for ref in refs}
        uv_count = sum({edge.vertex(j).index() for j in (0, 1)} == ends
                       for edge in t.edges())
        if uv_count == 1:
            assert t.isSphere()
            return dict(states=count, reunited=True, moves=path, tetrahedra=t.size())
        if len(path) == depth:
            continue
        protected_edges = {ed(t, *ref).index() for ref in marks}
        protected_vertices = {ed(t, *ref).vertex(j).index()
                              for ref in marks for j in (0, 1)}
        actions = []
        for edge in t.edges():
            if edge.index() in protected_edges:
                continue
            support = {em.simplex().index() for em in edge.embeddings()}
            if t.has20(edge):
                actions.append(('edge20', edge.index(), support))
            if t.hasPachner(edge):
                actions.append(('32', edge.index(), support))
        for vertex in t.vertices():
            if vertex.index() not in protected_vertices and t.has20(vertex):
                actions.append(('vertex20', vertex.index(),
                                {em.simplex().index() for em in vertex.embeddings()}))
        loops = {edge.index() for edge in t.edges() if edge.vertex(0) == edge.vertex(1)}
        for face in t.triangles():
            if any(face.edge(j).index() in loops for j in range(3)) and t.hasPachner(face):
                actions.append(('23-on-loop', face.index(),
                                {em.simplex().index() for em in face.embeddings()}))
        for kind, index, support in actions:
            new_marks = []
            for ref in marks:
                survivors = [em for em in ed(t, *ref).embeddings()
                             if em.simplex().index() not in support]
                if not survivors:
                    break
                em = survivors[0]
                new_marks.append((em.simplex().index(), em.vertices()[0], em.vertices()[1]))
            if len(new_marks) != len(marks):
                continue
            out = R.Triangulation3(t)
            vertices = [(out.tetrahedron(i), j) for i, j in refs]
            anchors = [(out.tetrahedron(i), a, b) for i, a, b in new_marks]
            if kind == 'edge20':
                assert out.move20(out.edge(index))
            elif kind == 'vertex20':
                assert out.move20(out.vertex(index))
            elif kind == '32':
                assert out.pachner(out.edge(index))
            else:
                assert out.pachner(out.triangle(index))
            queue.append((out, [(tet.index(), j) for tet, j in vertices],
                          [(tet.index(), a, b) for tet, a, b in anchors],
                          path + [(kind, index)]))
    return dict(states=count, reunited=False, depth=depth)


def check(depth):
    result = dict(two_face_gate=two_face_gate())
    t, refs, marks, bridge, initial, before_split = protected_fixture()
    midpoint_ids = {t.edge(bridge).vertex(j).index() for j in (0, 1)}
    local = {tet.index() for tet in t.tetrahedra()
             if any(tet.vertex(j).index() in midpoint_ids for j in range(4))}
    for tet in t.tetrahedra():
        if tet.index() not in local:
            tet.lock()
    variants = []
    for axis in (0, 1):
        trial = R.Triangulation3(t)
        assert trial.move44(trial.edge(bridge), axis) and trial.isSphere()
        inventory = core_inventory(trial, refs, marks, before_split)
        paired_cleanup = None
        marked_ids = {ed(trial, *ref).index() for ref in marks}
        eligible = [edge for edge in trial.edges() if trial.has20(edge)
                    and edge.index() not in marked_ids
                    and any(em.simplex().index() >= before_split for em in edge.embeddings())]
        if len(eligible) == 2:
            left, right = eligible
            opposite = lambda edge: [ed(trial, em.simplex().index(),
                                       em.vertices()[2], em.vertices()[3]).index()
                                     for em in edge.embeddings()]
            assert len(set(opposite(left))) == len(set(opposite(right))) == 2
            assert set(opposite(left)) == set(opposite(right))
            one = R.Triangulation3(trial)
            keep = right.embedding(0)
            keep_tet = one.tetrahedron(keep.simplex().index())
            keep_corners = keep.vertices()[0], keep.vertices()[1]
            assert one.move20(one.edge(left.index()))
            remaining = keep_tet.edge(R.Edge3.edgeNumber[keep_corners[0]][keep_corners[1]])
            remaining_opposites = [ed(one, em.simplex().index(),
                                      em.vertices()[2], em.vertices()[3]).index()
                                   for em in remaining.embeddings()]
            assert remaining.degree() == 2 and len(set(remaining_opposites)) == 1
            assert not one.has20(remaining)
            paired_cleanup = dict(first_flatten_legal=True,
                                  remaining_opposite_edges_coincide=True,
                                  second_flatten_legal=False,
                                  UV_directions_after_first=len(named_edges(one, refs['U'], refs['V'])))
        outcome = relative_search(trial, [refs['U'], refs['V']], marks, depth)
        variants.append(dict(axis=axis, inventory=inventory,
                             paired_cleanup=paired_cleanup, cleanup=outcome))
    result['protected_index'] = dict(initial=initial, after_face_star=initial + 4,
                                    before_split=before_split, after_split=t.size(),
                                    index_edge_U_free=True, four_face_cycle=True,
                                    variants=variants)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--depth', type=int, default=3)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = check(args.depth)
    print(json.dumps(result, indent=2))
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + '\n')
