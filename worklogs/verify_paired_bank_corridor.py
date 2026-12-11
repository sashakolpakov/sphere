"""Test the green-bank face gluings and clock readout at one paired exchange."""

from verify_local_meridian_fan_edits import R
from verify_paired_hole_cap_union import cap_data, geometric_union
from verify_paired_hole_closed_meridian_exchange import (
    exterior_rows,
    refill_closed,
    two_holes,
)
from verify_released_disk_marked_bypass import disk_crush, mark_tuple_path


def bank_columns(source, height):
    front = exterior_rows(source)
    material, _ = cap_data(source)
    result = []
    for station in (22, 26):
        outer, _, x = front[station]
        row = outer.adjacentTetrahedron(x)
        f = int(row.description().split()[-1])
        z = 1 - f
        base, _, u, v, _ = material[station]
        other = base.vertex(u if station == 22 else v)
        column = []
        for _ in range(height):
            (d,) = [i for i in range(4) if row.vertex(i) == other]
            g = 6 - d - f - z
            column.append((row.index(), f, z, d, g))
            gluing = row.adjacentGluing(f)
            row = row.adjacentTetrahedron(f)
            f, z = gluing[z], gluing[f]
        result.append(column)
    return result


def component_rows(tri, lookup, lower):
    """Trace the same four lower witness tetrahedra; all mark one true edge."""
    endpoints = set()
    edges = set()
    for index, slot, tip in lower:
        tet = tri.tetrahedron(lookup[index])
        endpoints.add(tet.vertex(slot).index())
        edges.add(tet.edge(R.Edge3.edgeNumber[slot][tip]).index())
    assert len(edges) == len(endpoints) == 1
    return endpoints.pop()


def direct_corridor(height, *, return_chart=False, **layout):
    front, trunk, outside = two_holes(height, archive_branch=False, **layout)
    source, _ = refill_closed(front, trunk, outside, height, return_mesh=True)
    points, edges, faces = geometric_union(source)
    columns = bank_columns(source, height)
    lower = []
    for tet in source.tetrahedra():
        names = tet.description().split()
        if "lower-branch" in names and "on" not in names:
            i = names.index("lower-branch")
            row, tip, slot = map(int, names[i + 1 :])
            if row in (8, 14):
                lower.append((tet.index(), slot, tip))
    # A selected path of two sides of an unselected triangle is not a normal
    # corner. Split such faces, retaining the other t--g edges and bank cells.
    irregular = {
        f.index()
        for f in source.triangles()
        if f.index() not in faces
        and all(f.vertex(i).index() in points for i in range(3))
        and sum(f.edge(i).index() in edges for i in range(3)) >= 2
    }
    refined, _, face_map, _, intact = mark_tuple_path(source, [], irregular, set())
    result, _, survivor = disk_crush(refined, {face_map[f] for f in faces}, [])
    image = {i: survivor[j] for i, j in intact.items() if j in survivor}
    lower = [record for record in lower if record[0] in image]
    assert len(lower) == 4
    chart = [
        [(result.tetrahedron(image[q]), f, z, d, g) for q, f, z, d, g in col]
        for col in columns
    ]
    for level, (left, right) in enumerate(zip(*chart, strict=True)):
        a, f, z, d, g = left
        b, ff, zz, dd, gg = right
        assert (a.triangle(d) == b.triangle(dd)) == (level + 1 < height)
        for i, j, u, v in ((f, z, ff, zz), (f, g, ff, gg), (z, g, zz, gg)):
            assert a.edge(R.Edge3.edgeNumber[i][j]) == b.edge(R.Edge3.edgeNumber[u][v])
        if level + 1 < height:
            gluing = a.adjacentGluing(d)
            assert [gluing[i] for i in (f, z, d, g)] == [ff, zz, dd, gg]
    a, f, z, d, g = chart[0][-1]
    b, ff, zz, dd, gg = chart[1][-1]
    assert a.vertex(g) == a.vertex(z) and a.vertex(g).index() == component_rows(
        result, image, lower
    )
    cap = a.adjacentTetrahedron(d)
    a.unjoin(d)
    b.unjoin(dd)
    comp = result.triangulateComponents()
    assert sum(c.isBall() for c in comp) == 2
    pocket_size = cap.component().size()
    assert pocket_size == (20 if height == 1 else 8)
    assert cap.component() != a.component() and a.component() == b.component()
    gluing = [None] * 4
    for old, new in zip((f, z, d, g), (ff, zz, dd, gg), strict=True):
        gluing[old] = new
    a.join(d, b, R.Perm4(*gluing))
    comp = result.triangulateComponents()
    assert all(c.isBall() or c.isSphere() for c in comp)
    assert comp[a.component().index()].isSphere()
    assert a.vertex(g) != a.vertex(z)
    assert a.vertex(z).index() == component_rows(result, image, lower)
    assert a.vertex(g) == b.vertex(gg) and a.vertex(z) == b.vertex(zz)
    clock_edge = a.edge(R.Edge3.edgeNumber[z][g])
    assert clock_edge.degree() == 4
    green, terminal = a.vertex(g).index(), a.vertex(z).index()
    assert [
        e.index()
        for e in result.edges()
        if {e.vertex(k).index() for k in (0, 1)} == {green, terminal}
    ] == [clock_edge.index()]
    upper_radial = a.edge(R.Edge3.edgeNumber[f][g])
    assert upper_radial.degree() == 4 and upper_radial != a.edge(
        R.Edge3.edgeNumber[f][z]
    )
    if height > 1:
        expected = {col[j][0].index() for col in chart for j in (-2, -1)}
        assert {
            ep.tetrahedron().index() for ep in upper_radial.embeddings()
        } == expected
    if return_chart:
        return source, result, chart, image
    return len(irregular), pocket_size, a.component().size()


if __name__ == "__main__":
    for height in (1, 2, 3, 5):
        print(height, *direct_corridor(height))
