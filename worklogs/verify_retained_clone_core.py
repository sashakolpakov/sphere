"""Keep a physical pole-record edge through a two-fan clone and portal flip.

Repeated replacements check literal boundary labels, the two portal banks,
the untouched fine fan, and every earlier degree-two record edge.
"""
from collections import Counter, defaultdict
import json
import regina as R
from verify_doubled_fan_pair_merger import join_named
from verify_open_pair_bridge import physical_edge


def describe(tet, names, kind):
    tet.setDescription(json.dumps(dict(names=names, kind=kind)))


def read(tri):
    records = [json.loads(t.description()) for t in tri.tetrahedra()]
    return [r['names'] for r in records], [r['kind'] for r in records]


def vertex_names(tri):
    registry = {}
    for tet in tri.tetrahedra():
        if not tet.description():
            continue
        names = json.loads(tet.description())['names']
        for corner, name in enumerate(names):
            ident = tet.vertex(corner).index()
            assert registry.setdefault(ident, name) == name
    assert len(registry) == tri.countVertices()
    assert len(set(registry.values())) == len(registry)
    return registry


def build(rows, kinds):
    tri = R.Triangulation3()
    sides = defaultdict(list)
    for i, (row, kind) in enumerate(zip(rows, kinds)):
        describe(tri.newTetrahedron(), row, kind)
        for f in range(4):
            sides[frozenset(row[:f] + row[f + 1:])].append((i, f))
    for choices in sides.values():
        assert len(choices) <= 2
        if len(choices) == 2:
            join_named(tri, rows, *choices)
    assert tri.isBall()
    return tri


def boundary(tri):
    rows, _ = read(tri)
    return Counter(frozenset(row[:f] + row[f + 1:])
                   for i, row in enumerate(rows) for f in range(4)
                   if tri.tetrahedron(i).adjacentTetrahedron(f) is None)


def template(path, old, new):
    x, y = path[0], path[-1]
    rows = [[new, bank, a, b] for bank in ('a', 'b')
            for a, b in zip(path, path[1:])]
    k = len(path) - 1
    rows += [[old, new, a, b] for a, b in
             ((x, 'a'), ('a', y), (y, 'b'), ('b', x))]
    tri = build(rows, ['fine'] * (2 * k) + ['collar'] * 4)
    before_boundary = boundary(tri)
    collar = tri.tetrahedron(2 * k)
    axis = physical_edge(tri, rows, 2 * k, 'a', x)
    outer = collar.triangle(rows[2 * k].index(new))
    inner = collar.triangle(rows[2 * k].index(old))
    assert outer.isBoundary() and not inner.isBoundary()
    e0, = [i for i in range(3) if outer.edge(i) == axis]
    e1, = [i for i in range(3) if inner.edge(i) == axis]
    size = tri.size()
    assert tri.zeroTwoMove(outer, e0, inner, e1)
    names = vertex_names(tri)
    for i in (size, size + 1):
        tet = tri.tetrahedron(i)
        describe(tet, [names[tet.vertex(c).index()] for c in range(4)], 'record')
    rows, _ = read(tri)
    core = physical_edge(tri, rows, 2 * k, old, new)
    assert core.degree() == 4
    kept = physical_edge(tri, rows, size, old, new)
    assert kept != core and kept.degree() == 2
    expected = {frozenset([x, y, a, b]) for a, b in
                ((old, 'a'), ('a', new), (new, 'b'), ('b', old))}
    for direction in (0, 1):
        out = R.Triangulation3(tri)
        assert out.fourFourMove(out.edge(core.index()), direction)
        names = vertex_names(out)
        fresh = [tet for tet in out.tetrahedra() if not tet.description()]
        newrows = [[names[tet.vertex(c).index()] for c in range(4)] for tet in fresh]
        assert len(fresh) == 4
        if {frozenset(row) for row in newrows} != expected:
            continue
        for tet, row in zip(fresh, newrows):
            describe(tet, row, 'portal')
        assert out.isBall() and boundary(out) == before_boundary
        assert out.size() == 2 * k + 6
        rows, kinds = read(out)
        for pole in (old, new):
            faces = []
            for i, row in enumerate(rows):
                if kinds[i] == 'portal' and {pole, x, y} <= set(row):
                    f, = [c for c, name in enumerate(row) if name not in {pole, x, y}]
                    faces.append(out.tetrahedron(i).triangle(f).index())
            assert len(faces) == 2 and faces[0] == faces[1]
        return out
    raise AssertionError('No xy portal axis')


def replace_fine(tri, block):
    rows, kinds = read(tri)
    newrows, newkinds = read(block)
    removed = {i for i, kind in enumerate(kinds) if kind == 'fine'}
    keep = {i: j for j, i in enumerate(i for i in range(tri.size()) if i not in removed)}
    out = R.Triangulation3()
    for i in keep:
        describe(out.newTetrahedron(), rows[i], kinds[i])
    offset = out.size()
    out.insertTriangulation(block)
    output_rows = [rows[i] for i in keep] + newrows
    interfaces = {}
    for i in removed:
        tet = tri.tetrahedron(i)
        for f in range(4):
            neighbour = tet.adjacentTetrahedron(f)
            if neighbour is not None and neighbour.index() in removed:
                continue
            key = frozenset(rows[i][:f] + rows[i][f + 1:])
            assert key not in interfaces
            interfaces[key] = (None if neighbour is None else
                               (keep[neighbour.index()], tet.adjacentGluing(f)[f]))
    for i, j in keep.items():
        tet = tri.tetrahedron(i)
        for f in range(4):
            neighbour = tet.adjacentTetrahedron(f)
            if neighbour is not None and neighbour.index() in keep:
                if out.tetrahedron(j).adjacentTetrahedron(f) is None:
                    out.tetrahedron(j).join(f, out.tetrahedron(keep[neighbour.index()]),
                                            tet.adjacentGluing(f))
    for i, row in enumerate(newrows):
        for f in range(4):
            if block.tetrahedron(i).adjacentTetrahedron(f) is None:
                mate = interfaces.pop(frozenset(row[:f] + row[f + 1:]))
                if mate is not None:
                    join_named(out, output_rows, (offset + i, f), mate)
    assert not interfaces
    assert out.isBall() and boundary(out) == boundary(tri)
    return out


def check(k=3, rounds=3):
    path = [f'x{i}' for i in range(k + 1)]
    rows = [['v0', bank, a, b] for bank in ('a', 'b') for a, b in zip(path, path[1:])]
    tri = build(rows, ['fine'] * len(rows))
    original_boundary = boundary(tri)
    for step in range(rounds):
        old, new = f'v{step}', f'v{step + 1}'
        tri = replace_fine(tri, template(path, old, new))
        rows, kinds = read(tri)
        assert kinds.count('fine') == 2 * k
        assert tri.size() == 2 * k + 6 * (step + 1)
        assert boundary(tri) == original_boundary
        vertex_names(tri)
        for earlier in range(step + 1):
            a, b = f'v{earlier}', f'v{earlier + 1}'
            edges = {physical_edge(tri, rows, i, a, b).index()
                     for i, row in enumerate(rows) if {a, b} <= set(row)}
            edge, = edges
            assert tri.edge(edge).degree() == 2
            assert all(kinds[e.simplex().index()] == 'record'
                       for e in tri.edge(edge).embeddings())
    return dict(fine_edges=k, rounds=rounds, tetrahedra=tri.size(),
                boundary_triangles=tri.countBoundaryTriangles(), records=rounds)


if __name__ == '__main__':
    print(check())
