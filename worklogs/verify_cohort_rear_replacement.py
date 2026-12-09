"""Relative rear replacement with a cohort core and two AC source rails.

No native endpoint registration or later proxy custody is claimed.
"""
from collections import defaultdict
import regina as R
from verify_doubled_fan_pair_merger import join_named
from verify_open_pair_bridge import physical_edge


def assemble(rows, skip=()):
    tri = R.Triangulation3()
    faces = defaultdict(list)
    for i, row in enumerate(rows):
        tri.newTetrahedron()
        for f in range(4):
            faces[frozenset(row[:f] + row[f + 1:])].append((i, f))
    for names, occurrences in faces.items():
        assert len(occurrences) <= 2
        if len(occurrences) == 2 and names not in skip:
            join_named(tri, rows, *occurrences)
    assert tri.isBall()
    return tri


def boundary(tri, rows):
    named_faces = {}
    reference = {}
    for bank in ('A', 'C'):
        i, = [i for i, row in enumerate(rows) if {bank, 'l', 'r'} <= set(row)
              and tri.tetrahedron(i).triangle(next(j for j, x in enumerate(row)
                  if x not in {bank, 'l', 'r'})).isBoundary()]
        reference[bank] = physical_edge(tri, rows, i, 'l', 'r').index()
    assert reference['A'] != reference['C']
    for i, row in enumerate(rows):
        for f in range(4):
            tet = tri.tetrahedron(i)
            if tet.adjacentTetrahedron(f) is not None:
                continue
            names = frozenset(row[:f] + row[f + 1:])
            bank = ''
            if names == {'B', 'l', 'r'}:
                edge = physical_edge(tri, rows, i, 'l', 'r').index()
                bank, = [b for b, e in reference.items() if e == edge]
            key = (tuple(sorted(names)), bank)
            assert key not in named_faces
            named_faces[key] = (i, f)
    edge_classes = defaultdict(list)
    vertex_classes = defaultdict(set)
    for key, (i, f) in named_faces.items():
        row = rows[i]
        for j in range(4):
            if j != f:
                vertex_classes[tri.tetrahedron(i).vertex(j).index()].add(row[j])
            for k in range(j + 1, 4):
                if f not in (j, k):
                    e = physical_edge(tri, rows, i, row[j], row[k]).index()
                    edge_classes[e].append((key, tuple(sorted((row[j], row[k])))))
    assert all(len(names) == 1 for names in vertex_classes.values())
    assert len({next(iter(names)) for names in vertex_classes.values()}) == len(vertex_classes)
    return sorted(named_faces), sorted(tuple(sorted(v)) for v in edge_classes.values())


def old_rear():
    rows = [[x, y, 'l', 'r'] for x, y in zip('Aubv', 'ubvC')]
    tri = assemble(rows)
    i, j = 1, 2
    tri.tetrahedron(i).unjoin(rows[i].index('u'))
    p, q = tri.size(), tri.size() + 1
    for _ in range(2):
        tri.newTetrahedron()
        rows.append(['B', 'b', 'l', 'r'])
    for name in ('l', 'r'):
        join_named(tri, rows, (p, rows[p].index(name)), (q, rows[q].index(name)))
    join_named(tri, rows, (p, rows[p].index('B')), (i, rows[i].index('u')))
    join_named(tri, rows, (q, rows[q].index('B')), (j, rows[j].index('v')))
    assert tri.isBall()
    record = physical_edge(tri, rows, p, 'B', 'b')
    assert record.degree() == 2 and not record.isBoundary()
    return tri, rows


def new_rear():
    fan = [['b', 'A', 'u'], ['b', 'A', 'C'], ['b', 'C', 'v']]
    rows = [face + [tip] for tip in ('l', 'r') for face in fan]
    rows += [['A', 'C', 'l', 'B'], ['A', 'C', 'B', 'r'],
             ['A', 'B', 'l', 'r'], ['C', 'B', 'l', 'r']]
    tri = assemble(rows, skip=(frozenset(('B', 'l', 'r')),))
    before = boundary(tri, rows)
    axis = physical_edge(tri, rows, 6, 'A', 'C')
    assert axis.degree() == 4 and not axis.isBoundary()
    ports = {}
    for j, emb in enumerate(axis.embeddings()):
        name = rows[emb.simplex().index()][emb.vertices()[2]]
        assert name not in ports
        ports[name] = j
    assert set(ports) == {'l', 'B', 'r', 'b'}
    names = {}
    for i, row in enumerate(rows):
        for j, name in enumerate(row):
            ident = tri.tetrahedron(i).vertex(j).index()
            assert names.setdefault(ident, name) == name
    size = tri.size()
    assert tri.zeroTwoMove(axis, ports['B'], ports['b'])
    for i in range(size, tri.size()):
        rows.append([names[tri.tetrahedron(i).vertex(j).index()] for j in range(4)])
    assert tri.isBall() and boundary(tri, rows) == before
    record = physical_edge(tri, rows, size, 'B', 'b')
    assert record.degree() == 2 and not record.isBoundary()
    rails = [physical_edge(tri, rows, i, 'A', 'C') for i in (6, 7)]
    assert rails[0] != rails[1]
    assert all(not e.isBoundary() for e in rails)
    return tri, rows


def check():
    old, oldrows = old_rear()
    new, newrows = new_rear()
    assert old.size() == 6 and new.size() == 12
    assert boundary(old, oldrows) == boundary(new, newrows)
    assert old.countBoundaryTriangles() == new.countBoundaryTriangles() == 12
    return dict(old_cells=old.size(), new_cells=new.size(),
                boundary_triangles=new.countBoundaryTriangles(),
                exact_boundary=True, cohort_core=True, distinct_source_rails=True)


if __name__ == '__main__':
    print(check(), flush=True)
