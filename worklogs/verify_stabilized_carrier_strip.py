"""Merge two based loop edges and reunite all marked interior vertices of their strip."""

from argparse import ArgumentParser
from bisect import bisect_left

from verify_folding_an_embedded_bigon import R, fold_bigon, join_cone_sides
from verify_lune_midpoint_vertices import bisect


def corner_images(table, occurrences):
    return {table.tetrahedron(i).vertex(j).index() for i, j in occurrences}


def stabilize_carrier_strip(table, faces, endpoint, marks):
    """Return a new table, its waist flags, and two old flags for the merged edge.

    faces describes a two-edge disk with both boundary ends at endpoint.
    marks contains an old (tetrahedron, corner) for each interior stitch vertex.
    Each strip triangle contains at most one of these marked vertices.
    The original tetrahedra retain their indices, corners and descriptions.
    """
    old_size = table.size()
    protected = corner_images(table, marks)
    occurrences = {v: [] for v in protected}
    for tet in table.tetrahedra():
        for j in range(4):
            v = tet.vertex(j).index()
            if v in occurrences:
                occurrences[v].append((tet.index(), j))

    out = R.Triangulation3(table)
    rim = fold_bigon(out, faces, endpoint, endpoint)
    half = len(faces) + 2
    caps = [[old_size + bank * half + i for i in range(half)] for bank in (0, 1)]
    descendants = [corner_images(out, flags) for flags in occurrences.values()]
    assert all(len(vs) == 2 for vs in descendants)
    selected = set().union(*descendants)
    spokes, seen = [], set()
    for i, index in enumerate(caps[0]):
        tet = out.tetrahedron(index)
        assert sum(tet.vertex(j).index() in selected for j in range(3)) <= 1
        for j in range(3):
            edge = tet.edge(3, j).index()
            if tet.vertex(j).index() not in selected and edge not in seen:
                seen.add(edge)
                spokes.append((i, j))

    # Subdivide only rays of the two new stars, stopping at each protected tip.
    # The unique child retaining the centre keeps exactly the old local chart.
    for bank in (0, 1):
        for i, j in spokes:
            edge = out.tetrahedron(caps[bank][i]).edge(3, j)
            splits = {em.simplex().index(): tuple(em.vertices()[h] for h in (0, 1))
                      for em in edge.embeddings()}
            assert len(splits) == edge.degree() and all(k >= old_size for k in splits)
            updated, _ = bisect(out, edge)
            split_ids = sorted(splits)
            for rows in caps:
                for r, k in enumerate(rows):
                    offset = bisect_left(split_ids, k)
                    if k in splits:
                        assert 3 in splits[k]
                        offset += splits[k].index(next(v for v in splits[k] if v != 3))
                    rows[r] = k + offset
            out = updated

    inside = set(caps[0] + caps[1])
    assert len(inside) == 2 * half
    boundary_verts, boundary_faces = [], []
    for rows in caps:
        centre = out.tetrahedron(rows[0]).vertex(3)
        link = centre.buildLink()
        assert centre.linkEulerChar() == 2 and link.size() == half
        tips, edges, facets = set(), set(), set()
        for i in rows:
            tet = out.tetrahedron(i)
            tips.update(tet.vertex(j).index() for j in range(3))
            edges.update(tet.edge(j, (j+1) % 3).index() for j in range(3))
            facets.add(tet.triangle(3).index())
        assert (len(tips), len(edges), len(facets)) == (
            link.countVertices(), link.countEdges(), link.size())
        boundary_verts.append(tips)
        boundary_faces.append(facets)
    assert boundary_verts[0].isdisjoint(boundary_verts[1])
    assert boundary_faces[0].isdisjoint(boundary_faces[1])
    for flags in occurrences.values():
        pair = corner_images(out, flags)
        assert all(len(pair & tips) == 1 for tips in boundary_verts)

    seams = []
    for pair in zip(*caps):
        banks = []
        for i in pair:
            tet = out.tetrahedron(i)
            peer = tet.adjacentTetrahedron(3).index()
            assert peer not in inside
            banks.append((peer, tet.adjacentGluing(3)))
        seams.append(banks)
    for i in inside:
        out.tetrahedron(i).unjoin(3)
    for (i, a), (j, b) in seams:
        out.tetrahedron(i).join(a[3], out.tetrahedron(j), b * a.inverse())
    removed = sorted(inside)
    for i in reversed(removed):
        out.removeTetrahedronAt(i)
    for tet in table.tetrahedra():
        out.tetrahedron(tet.index()).setDescription(tet.description())
    waist = [(i - bisect_left(removed, i), a[3]) for (i, a), _ in seams]
    assert len({out.tetrahedron(i).triangle(j).index() for i, j in waist}) == half
    reunited = [corner_images(out, flags) for flags in occurrences.values()]
    assert all(len(vs) == 1 for vs in reunited)
    assert len(set().union(*reunited)) == len(reunited)
    assert len({out.tetrahedron(i).edge(a, b).index() for i, a, b in rim}) == 1
    assert out.isValid() and out.isClosed() and out.isOrientable()
    assert out.size() <= old_size + 6 * half
    return out, waist, rim


def fixture(length):
    """Suspend a sphere drawn with meridians, then collapse an unused meridian."""
    assert length >= 1
    sphere = R.Triangulation2()
    sectors = [(sphere.newTriangle(), sphere.newTriangle()) for _ in range(length + 3)]
    for i, (a, b) in enumerate(sectors):
        for j in (0, 1):
            a.join(j, b, R.Perm3())
        b.join(2, sectors[(i + 1) % len(sectors)][0], R.Perm3())
    table = R.Triangulation3()
    cones = [[table.newTetrahedron() for _ in range(sphere.size())] for _ in range(2)]
    for bank, cells in enumerate(cones):
        join_cone_sides(sphere, cells)
        for i, cell in enumerate(cells):
            cell.setDescription(f"{bank}/{i}")
            if bank:
                cell.join(3, cones[0][i], R.Perm4())
    assert table.collapseEdge(cones[0][0].edge(0, 1))
    names = {tet.description(): tet for tet in table.tetrahedra()}
    faces = [(names[f"0/{i}"].index(), 3) for i in range(2, 2+2*length)]
    marks = [(i, 2) for i, _ in faces[::2]]
    endpoint = table.tetrahedron(faces[0][0]).vertex(0).index()
    assert table.isSphere()
    return table, faces, endpoint, marks


def verify(length):
    table, faces, endpoint, marks = fixture(length)
    new, waist, _ = stabilize_carrier_strip(table, faces, endpoint, marks)
    assert new.homology().isFree(1)
    small = R.Triangulation3(new)
    small.simplify()
    pieces = small.summands()
    assert len(pieces) == 1 and pieces[0].homology().isFree(1)
    assert not pieces[0].isIrreducible()  # The orientable reducible prime is S^2 x S^1.
    print(f"{length} marked vertices, {table.size()} -> {new.size()} tetrahedra, "
          f"{len(waist)} waist triangles, S^2 x S^1")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("lengths", nargs="*", type=int, default=[1, 2, 4, 8])
    for length in parser.parse_args().lengths:
        verify(length)
