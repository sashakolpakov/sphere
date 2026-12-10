"""Seven-cell two-outlet support: exact boundary-side audit.

The source a is a genuine polygon-rim corner, c its rim neighbour.  The
DATA edge ab is new; there is no ab edge before the two native moves.
"""
import json
from collections import defaultdict

from verify_interleaved_two_hub_reset import R, ed, faces, point
from verify_material_chord_reset import induced_cells, named_edges


def check():
    rim = ['a', 'c', 'b', 'u', 'v', 'd']
    disk = [('a', 'u', 'v'), ('a', 'c', 'u'),
            ('c', 'b', 'u'), ('a', 'v', 'd')]
    cells = [(pole, *tri) for pole in ('U', 'z') for tri in disk]
    cells += [(p, q, rim[i], rim[(i+1) % 6])
              for p, q in [('P', 'U'), ('P', 'z')] for i in range(6)]
    t, slots = R.Triangulation3(), defaultdict(list)
    for vertices in cells:
        i = t.size()
        t.newTetrahedron()
        for f in range(4):
            slots[tuple(sorted(v for j, v in enumerate(vertices) if j != f))].append((i, f))
    for incident in slots.values():
        assert len(incident) == 2
        (i, f), (j, g) = incident
        mapping = {f: g}
        for c, name in enumerate(cells[i]):
            if c != f:
                mapping[c] = cells[j].index(name)
        t.tetrahedron(i).join(f, t.tetrahedron(j), R.Perm4(*[mapping[c] for c in range(4)]))
    assert t.isSphere()
    keep = {}
    for i, vertices in enumerate(cells):
        if 'U' in vertices:
            for c, name in enumerate(vertices):
                keep.setdefault(name, (t.tetrahedron(i), c))
    keep['z'] = t.tetrahedron(6), 0

    def refs():
        return {name: (tet.index(), c) for name, (tet, c) in keep.items()}

    r = refs()
    assert not named_edges(t, r['a'], r['b'])
    assert t.pachner(t.tetrahedron(4).triangle(1))
    r = refs()
    pa = next(edge for edge in named_edges(t, r['P'], r['a']) if edge.degree() == 3)
    zp, = named_edges(t, r['z'], r['P'])
    # There are now two zPa faces on this rail. Select the one on the NEW
    # Pa edge by its actual incidence, never merely by the true a name.
    hits = []
    for i, f, _ in faces(t, zp, point(t, *r['a'])):
        corners = {point(t, i, c): c for c in range(4) if c != f}
        if ed(t, i, corners[point(t, *r['P'])], corners[point(t, *r['a'])]) == pa:
            hits.append((i, f))
    assert len(hits) == 1
    i, f = hits[0]
    bi, bf, _ = faces(t, zp, point(t, *r['b']))[0]
    bank = {emb.simplex().triangle(emb.vertices()[3]).index(): j
            for j, emb in enumerate(zp.embeddings())}
    assert t.zeroTwoMove(zp, bank[t.tetrahedron(i).triangle(f).index()],
                        bank[t.tetrahedron(bi).triangle(bf).index()])
    assert t.isSphere()
    r = refs()
    names = {point(t, *ref): name for name, ref in r.items()}
    pa = next(edge for edge in named_edges(t, r['P'], r['a']) if edge.degree() == 5)
    support = {emb.simplex().index() for emb in pa.embeddings()}
    for wanted in ({'z', 'a', 'u', 'c'}, {'z', 'P', 'a', 'c'}):
        hits = [tet.index() for tet in t.tetrahedra()
                if {names.get(tet.vertex(c).index()) for c in range(4)} == wanted]
        assert len(hits) == 1
        support.add(hits[0])
    ball, remap = induced_cells(t, support)
    assert ball.isBall() and ball.size() == 7
    assert ball.countVertices() == 8 and ball.countBoundaryTriangles() == 12
    local = defaultdict(set)
    for old, new in remap.items():
        for c in range(4):
            local[names[point(t, old, c)]].add(point(ball, new, c))
    assert len(local['P']) == 2
    a, z, u, v, b, c = [next(iter(local[name])) for name in ('a', 'z', 'u', 'v', 'b', 'c')]
    boundary, by_edge = [], defaultdict(list)
    for tet in ball.tetrahedra():
        for f in range(4):
            if tet.adjacentTetrahedron(f) is not None:
                continue
            corners = [j for j in range(4) if j != f]
            number = len(boundary)
            boundary.append({tet.vertex(j).index() for j in corners})
            for j in range(3):
                edge = ed(ball, tet.index(), corners[j], corners[(j+1) % 3])
                by_edge[edge.index()].append(number)
    curve = set()
    for edge in ball.edges():
        ends = {edge.vertex(j).index() for j in (0, 1)}
        if ends in ({a, z}, {z, u}, {u, a}):
            assert edge.isBoundary()
            curve.add(edge.index())
    assert len(curve) == 3
    adjacency = defaultdict(list)
    for edge, incident in by_edge.items():
        assert len(incident) == 2
        if edge not in curve:
            i, j = incident
            adjacency[i].append(j)
            adjacency[j].append(i)
    seen, components = set(), []
    for i in range(len(boundary)):
        if i in seen:
            continue
        stack, component = [i], set()
        seen.add(i)
        while stack:
            j = stack.pop()
            component.add(j)
            for k in adjacency[j]:
                if k not in seen:
                    seen.add(k)
                    stack.append(k)
        components.append(component)
    assert len(components) == 2
    sides = [set().union(*(boundary[j] for j in component)) for component in components]
    near = next(j for j, side in enumerate(sides) if v in side)
    assert b in sides[near] and c not in sides[near]
    a_faces = [boundary[j] for j in components[near] if a in boundary[j]]
    assert len(a_faces) == 2 and {a, z, v} in a_faces and {a, u, v} in a_faces
    return dict(sphere=True, support_tetrahedra=7, support_is_ball=True,
                support_parameter_vertices=8, two_distinct_P_occurrences=True,
                separating_boundary_cycle='a-z-u-a', b_and_v_on_same_side=True,
                c_on_other_side=True, a_faces_on_b_side=['azv', 'auv'],
                data_edge_new=True)


if __name__ == '__main__':
    print(json.dumps(check(), indent=2))
