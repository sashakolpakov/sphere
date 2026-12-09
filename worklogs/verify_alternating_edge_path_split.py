"""Check one alternating edge-path replacement, including private radial germs."""
from collections import defaultdict
import regina

def sector(path, new, even):
    cells = []
    if not new:
        for a, b in zip(path, path[1:]):
            cells += [["P", "W", a, b], ["W", "M", a, b]]
        return cells
    centre = "W0" if even else "W1"
    for a, b in zip(path, path[1:]):
        cells += [["P", centre, a, b], [centre, "M", a, b]]
    opposite = "M" if even else "P"
    for end in (path[0], path[-1]):
        cells += [[opposite, "W0", "T", end], [opposite, "T", "W1", end]]
    return cells

def build(lengths, new, *, with_names=False):
    n = len(lengths)
    assert n >= 4 and n % 2 == 0 and all(x >= 1 for x in lengths)
    paths = [[f"v{i}"] + [f"x{i}_{j}" for j in range(1, size)]
             + [f"v{(i+1) % n}"] for i, size in enumerate(lengths)]
    tri = regina.Triangulation3()
    names, boundaries = [], []
    def pair(left, right):
        i, f = left
        j, g = right
        p = [g if a == f else names[j].index(names[i][a]) for a in range(4)]
        tri.tetrahedron(i).join(f, tri.tetrahedron(j), regina.Perm4(*p))
    for i, path in enumerate(paths):
        cells = sector(path, new, i % 2 == 0)
        offset = len(names)
        groups = defaultdict(list)
        for local, cell in enumerate(cells):
            tri.newTetrahedron()
            names.append(cell)
            for f in range(4):
                groups[tuple(sorted(cell[:f] + cell[f+1:]))].append((offset+local, f))
        boundary = {}
        for key, occurrences in groups.items():
            assert len(occurrences) in (1, 2), (i, key, occurrences)
            if len(occurrences) == 2:
                pair(*occurrences)
            else:
                boundary[key] = occurrences[0]
        boundaries.append(boundary)
    radial = ["P", "W0", "T", "W1", "M"] if new else ["P", "W", "M"]
    for i in range(n):
        following = (i+1) % n
        station = f"v{following}"
        for a, b in zip(radial, radial[1:]):
            key = tuple(sorted((a, b, station)))
            pair(boundaries[i].pop(key), boundaries[following].pop(key))
    outer = {}
    for i, path in enumerate(paths):
        wanted = {tuple(sorted((pole, a, b))) for pole in ("P", "M")
                  for a, b in zip(path, path[1:])}
        assert set(boundaries[i]) == wanted
        for key, occurrence in boundaries[i].items():
            assert key not in outer
            outer[key] = occurrence
    assert tri.isValid() and tri.isOrientable() and tri.isBall()
    assert tri.countBoundaryTriangles() == 2 * sum(lengths)
    by_name, by_vertex, edges, boundary_edges = {}, {}, defaultdict(dict), {}
    for i, cell in enumerate(names):
        tet = tri.tetrahedron(i)
        for a, name in enumerate(cell):
            vertex = tet.vertex(a).index()
            assert by_name.setdefault(name, vertex) == vertex
            assert by_vertex.setdefault(vertex, name) == name
        for a in range(4):
            for b in range(a+1, 4):
                edge = tet.edge(regina.Edge3.edgeNumber[a][b])
                edges[tuple(sorted((cell[a], cell[b])))][edge.index()] = edge.degree()
    for key, (i, f) in outer.items():
        tet = tri.tetrahedron(i)
        assert tet.adjacentTetrahedron(f) is None
        for a in key:
            for b in key:
                if a >= b:
                    continue
                ai, bi = names[i].index(a), names[i].index(b)
                edge = tet.edge(regina.Edge3.edgeNumber[ai][bi]).index()
                assert boundary_edges.setdefault((a, b), edge) == edge
    assert len(set(boundary_edges.values())) == len(boundary_edges)
    result = tri, outer, edges, paths
    return result + (names,) if with_names else result

def check(lengths):
    old, old_boundary, _, _ = build(lengths, False)
    new, new_boundary, edges, paths = build(lengths, True)
    n, total = len(lengths), sum(lengths)
    assert old.size() == 2 * total
    assert new.size() == 2 * total + 4 * n
    assert set(old_boundary) == set(new_boundary)
    def degrees(a, b):
        return sorted(edges.get(tuple(sorted((a, b))), {}).values())
    assert degrees("P", "W0") == [sum(lengths[::2]) + n]
    assert degrees("M", "W1") == [sum(lengths[1::2]) + n]
    assert degrees("M", "W0") == sorted(x+2 for x in lengths[::2])
    assert degrees("P", "W1") == sorted(x+2 for x in lengths[1::2])
    assert not degrees("W0", "W1")
    assert degrees("T", "W0") == degrees("T", "W1") == [2*n]
    assert degrees("T", "P") == degrees("T", "M") == [4] * (n//2)
    for i, path in enumerate(paths):
        assert degrees("T", path[0]) == [4]
        for station in path[1:-1]:
            assert not degrees("T", station)
            assert degrees("W0" if i % 2 == 0 else "W1", station)
            assert not degrees("W1" if i % 2 == 0 else "W0", station)
    return dict(segments=n, fine_edges=total, old=old.size(), new=new.size(),
                surplus=new.size()-old.size(), boundary_triangles=len(new_boundary))

if __name__ == "__main__":
    for lengths in ([1]*4, [1,7,2,11], [2,5,1,9,3,4], [1,3,2,100,5,1,8,2,34,7]):
        print(check(lengths))
