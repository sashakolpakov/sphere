"""Native local checks for a chord receipt and its proposed access reset.

Run with the repo Regina runtime.  This is one parameter-template check,
not a census.  Linking is proved in the companion note from the checked
three-cell ball and the untouched opposite source path.
"""
import json

from verify_interleaved_two_hub_reset import (
    R, archive_edge_star, ed, faces, new_pair, occurrence_split, pick_edge, point,
)


def cycle_join(m):
    t = R.Triangulation3()
    for _ in range(8*m):
        t.newTetrahedron()
    at = lambda i, j: i*(2*m) + j % (2*m)
    for i in range(4):
        for j in range(2*m):
            t.tetrahedron(at(i, j)).join(
                0, t.tetrahedron(at((i+1) % 4, j)), R.Perm4(1, 0, 2, 3))
            t.tetrahedron(at(i, j)).join(
                2, t.tetrahedron(at(i, j+1)), R.Perm4(0, 1, 3, 2))
    assert t.isSphere()
    return t


def named_edges(t, a, b):
    ends = {point(t, *a), point(t, *b)}
    return [e for e in t.edges()
            if {e.vertex(j).index() for j in (0, 1)} == ends]


def v_link_table(t, v, original_size):
    result = []
    for i in range(original_size):
        tet = t.tetrahedron(i)
        corners = [j for j in range(4) if point(t, i, j) == point(t, *v)]
        if not corners:
            continue
        assert len(corners) == 1
        for f in range(4):
            if f != corners[0]:
                result.append((i, f, tet.adjacentTetrahedron(f).index(),
                               tuple(tet.adjacentGluing(f)[j] for j in range(4))))
    return result


def summary(t, u, a, ki, kj):
    chord, = named_edges(t, ki, kj)
    u_id = point(t, *u)
    return dict(tetrahedra=t.size(), UA_directions=len(named_edges(t, u, a)),
                chord_degree=chord.degree(),
                chord_U_free_cells=sum(
                    all(point(t, e.simplex().index(), j) != u_id for j in range(4))
                    for e in chord.embeddings()))


def induced_cells(t, indices):
    out = R.Triangulation3()
    remap = {old: new for new, old in enumerate(sorted(indices))}
    for _ in remap:
        out.newTetrahedron()
    for old, new in remap.items():
        tet = t.tetrahedron(old)
        for f in range(4):
            other = tet.adjacentTetrahedron(f).index()
            if other not in remap:
                continue
            perm = tet.adjacentGluing(f)
            if (old, f) < (other, perm[f]):
                out.tetrahedron(new).join(f, out.tetrahedron(remap[other]), perm)
    return out, remap


def check():
    m = 6
    u, a, v, ki, kj = (0, 0), (0, 1), (2*m, 1), (0, 2), (4, 2)
    initial = cycle_join(m)
    protected = v_link_table(initial, v, 8*m)
    outputs = []
    for archived in (False, True):
        t = R.Triangulation3(initial)
        w = occurrence_split(t, [(0, 2, 1), (4, 2, 1)], u)
        if archived:
            t, _, w, remap = archive_edge_star(t, u, w)
            assert all(remap[i] == i for i in range(8*m))
        else:
            new_pair(t, named_edges(t, w, a)[0], ki, kj)
        assert t.isSphere()
        assert v_link_table(t, v, 8*m) == protected
        before = summary(t, u, a, ki, kj)
        after = []
        for edge in named_edges(t, w, a):
            assert t.collapseEdge(edge, True, False)
            q = R.Triangulation3(t)
            assert q.collapseEdge(q.edge(edge.index()))
            assert q.isSphere()
            assert v_link_table(q, v, 8*m) == protected
            result = summary(q, u, a, ki, kj)
            assert result['UA_directions'] == 2
            after.append(result)
        outputs.append(dict(archived=archived, before=before, collapses=after))

        if archived:
            chord, = named_edges(t, ki, kj)
            ((i, f, _),) = faces(t, chord, point(t, *u))
            assert t.pachner(t.tetrahedron(i).triangle(f), True, False)
            assert t.pachner(t.tetrahedron(i).triangle(f))
            assert t.isSphere()
            assert v_link_table(t, v, 8*m) == protected
            loop, = [e for e in t.edges()
                     if all(e.vertex(j).index() == point(t, *a) for j in (0, 1))]
            assert loop.degree() == 3
            for tip in (ki, kj):
                ((i, f, (a0, a1, c)),) = faces(t, loop, point(t, *tip))
                assert ed(t, i, a0, c) == ed(t, i, a1, c)
            ((i, f, (a0, a1, c)),) = faces(t, loop, point(t, *u))
            assert ed(t, i, a0, c) != ed(t, i, a1, c)
            chord, = named_edges(t, ki, kj)
            cells = {e.simplex().index() for e in chord.embeddings()}
            assert len(cells) == 3
            assert all(all(point(t, i, j) not in (point(t, *u), point(t, *v))
                           for j in range(4)) for i in cells)
            ball, remap = induced_cells(t, cells)
            assert ball.isValid() and ball.isBall()
            assert ball.countBoundaryTriangles() == 2
            emb = chord.embedding(0)
            frame = emb.vertices()
            local_chord = ed(ball, remap[emb.simplex().index()], frame[0], frame[1])
            assert not local_chord.isBoundary()
            assert all(local_chord.vertex(j).isBoundary() for j in (0, 1))
            outputs.append(dict(meridian_variant=summary(t, u, a, ki, kj),
                                loop_degree=loop.degree(),
                                chord_ball_tetrahedra=ball.size(),
                                chord_ball_boundary_faces=ball.countBoundaryTriangles()))
    return outputs


if __name__ == '__main__':
    print(json.dumps(check(), indent=2))
