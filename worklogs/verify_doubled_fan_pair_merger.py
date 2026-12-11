"""Independent occurrence-level check of the doubled five-triangle merger."""
from collections import defaultdict

try:
    from regina import engine as R
except ImportError:
    import regina as R


def join_named(tri, names, first, second, rename=None):
    i, f = first
    j, g = second
    rename = rename or {}
    p = [g if a == f else names[j].index(rename.get(names[i][a], names[i][a]))
         for a in range(4)]
    tri.tetrahedron(i).join(f, tri.tetrahedron(j), R.Perm4(*p))


def from_cells(cells):
    tri = R.Triangulation3()
    faces = defaultdict(list)
    for i, cell in enumerate(cells):
        tri.newTetrahedron()
        for f in range(4):
            faces[tuple(sorted(cell[:f] + cell[f+1:]))].append((i, f))
    for key, group in faces.items():
        assert len(group) == 2, (key, group)
        join_named(tri, cells, *group)
    return tri


def labels_after_identifications(tri, names):
    labels = [[tri.tetrahedron(i).vertex(a).index() for a in range(4)]
              for i in range(tri.size())]
    by_name = {}
    for cell, row in zip(names, labels):
        for name, vertex in zip(cell, row):
            assert by_name.setdefault(name, vertex) == vertex
    return labels, by_name


def replace_patch(tri, names, removed, cells, *, face_key=None):
    """Copy exterior facet maps literally; glue only named patch occurrences."""
    removed = set(removed)
    out = R.Triangulation3()
    index, new_names = {}, []
    boundary = {}
    for i in range(tri.size()):
        if i not in removed:
            index[i] = out.size()
            out.newTetrahedron()
            new_names.append(names[i])
    for i in removed:
        tet = tri.tetrahedron(i)
        for f in range(4):
            j = tet.adjacentTetrahedron(f).index()
            if j not in removed:
                key = (face_key(names[i], f, True) if face_key else
                       tuple(sorted(names[i][:f] + names[i][f+1:])))
                assert key not in boundary
                boundary[key] = (index[j], tet.adjacentGluing(f)[f])
    for i, ni in index.items():
        tet = tri.tetrahedron(i)
        for f in range(4):
            other = tet.adjacentTetrahedron(f)
            if other.index() in index and out.tetrahedron(ni).adjacentTetrahedron(f) is None:
                out.tetrahedron(ni).join(f, out.tetrahedron(index[other.index()]),
                                         tet.adjacentGluing(f))
    patch_faces = defaultdict(list)
    patch_indices = []
    for cell in cells:
        i = out.size()
        patch_indices.append(i)
        out.newTetrahedron()
        new_names.append(cell)
        for f in range(4):
            key = (face_key(cell, f, False) if face_key else
                   tuple(sorted(cell[:f] + cell[f+1:])))
            patch_faces[key].append((i, f))
    for key, group in patch_faces.items():
        assert len(group) in (1, 2)
        if len(group) == 2:
            join_named(out, new_names, *group)
        else:
            join_named(out, new_names, group[0], boundary.pop(key))
    assert not boundary
    assert out.isValid() and out.isClosed() and out.isOrientable()
    return out, new_names, patch_indices


def edge_inventory(tri, names, a, b):
    found = {}
    for i, row in enumerate(names):
        if a in row and b in row:
            edge = tri.tetrahedron(i).edge(R.Edge3.edgeNumber[row.index(a)][row.index(b)])
            found[edge.index()] = edge.degree()
    return found


def initial(length_e, length_f):
    assert length_e >= 1 and length_f >= 1
    e = [f'e{i}' for i in range(length_e)] + ['x']
    f = ['y'] + [f'f{i}' for i in range(length_f)]
    cycle = e + f + ['g']
    pairs = list(zip(cycle, cycle[1:] + cycle[:1]))
    north = [['A', a, b] for a, b in pairs]
    intervals = {tuple(pair): pole for path, pole in ((e, 'Be'), (f, 'Bf'))
                 for pair in zip(path, path[1:])}
    south = [[intervals.get((a, b), 'R'), a, b] for a, b in pairs]
    for path, pole in ((e, 'Be'), (f, 'Bf')):
        south += [['R', pole, path[0]], ['R', pole, path[-1]]]
    surface = north + south
    cells = [[u] + face for u in ('Up', 'Um') for face in surface]
    tri = from_cells(cells)
    assert tri.isSphere()
    return tri, cells, e, f


def check(length_e, length_f):
    tri, names, e, f = initial(length_e, length_f)
    old_size = tri.size()
    z, w = e[-2], f[1]
    disk = [('Be', z, 'x'), ('A', z, 'x'), ('A', 'x', 'y'),
            ('A', 'y', w), ('Bf', 'y', w)]
    old = {frozenset([u, *face]) for u in ('Up', 'Um') for face in disk}
    removed = [i for i, cell in enumerate(names) if frozenset(cell) in old]
    assert len(removed) == 10
    cycle = ['Be', z, 'A', w, 'Bf', 'y', 'x']
    star = [['Up', 'Um', a, b] for a, b in zip(cycle, cycle[1:] + cycle[:1])]
    tri, names, ids = replace_patch(tri, names, removed, star)
    assert tri.isSphere() and tri.size() == old_size - 3
    assert sorted(edge_inventory(tri, names, 'Up', 'Um').values()) == [7]

    # Cut the two physical tip faces, then close the two cyclic intervals.
    tri.tetrahedron(ids[0]).unjoin(3)  # Be: old sectors 6 and 0.
    tri.tetrahedron(ids[4]).unjoin(3)  # Bf: old sectors 3 and 4.
    join_named(tri, names, (ids[0], 3), (ids[3], 2), {'Be': 'Bf'})
    join_named(tri, names, (ids[4], 3), (ids[6], 2), {'Bf': 'Be'})
    assert tri.isValid() and tri.isClosed() and tri.isOrientable() and tri.isSphere()
    labels, vertices = labels_after_identifications(tri, names)
    assert vertices['Be'] == vertices['Bf']
    assert len(set(vertices.values())) == len(vertices) - 1
    assert sorted(edge_inventory(tri, names, 'Up', 'Um').values()) == [3, 4]
    for u in ('Up', 'Um'):
        joined = {**edge_inventory(tri, names, u, 'Be'),
                  **edge_inventory(tri, names, u, 'Bf')}
        assert len(joined) == 1
    old_other_radials = {**edge_inventory(tri, names, 'R', 'Be'),
                        **edge_inventory(tri, names, 'R', 'Bf')}
    assert len(old_other_radials) == 2  # Same endpoints do not merge these edges.

    # Stellar subdivision of each daughter axis, retaining exterior maps.
    B, A, up, um = (vertices[x] for x in ('Be', 'A', 'Up', 'Um'))
    c, cp = max(vertices.values()) + 1, max(vertices.values()) + 2
    loops = [(c, [B, vertices[z], A, vertices[w]]),
             (cp, [B, vertices['y'], vertices['x']])]
    cells = [[u, guard, a, b] for guard, loop in loops
             for a, b in zip(loop, loop[1:] + loop[:1]) for u in (up, um)]
    tri, labels, _ = replace_patch(tri, labels, ids, cells)
    assert tri.isSphere() and tri.size() == old_size + 4
    joined_path = [vertices[x] for x in e[:-1]] + [c] + [vertices[x] for x in f[1:]]
    wanted = {frozenset([u, pole, a, b]) for u in (up, um) for pole in (A, B)
              for a, b in zip(joined_path, joined_path[1:])}
    available = defaultdict(list)
    for i, cell in enumerate(labels):
        available[frozenset(cell)].append(i)
    assert all(len(available[key]) == 1 for key in wanted)
    for u in (up, um):
        for pole in (A, B):
            edges = set()
            for key in wanted:
                if u in key and pole in key:
                    i = available[key][0]
                    a, b = labels[i].index(u), labels[i].index(pole)
                    edges.add(tri.tetrahedron(i).edge(R.Edge3.edgeNumber[a][b]).index())
            assert len(edges) == 1
    return dict(lengths=(length_e, length_f), old=old_size, new=tri.size(),
                surplus=4, retained_path_edges=len(joined_path)-1,
                axis_degrees_before_subdivision=(4, 3))


if __name__ == '__main__':
    for lengths in ((1, 1), (3, 9), (40, 73)):
        print(check(*lengths))
