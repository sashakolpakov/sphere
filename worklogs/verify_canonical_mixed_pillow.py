"""Verify the relative eight-tetrahedron ball for the two canonical fillings."""

import json
from itertools import combinations
from pathlib import Path

# Some older worklogs alias the regina package while importing its engine.
from verify_repeated_radial_splices import R

# isort: split
from verify_coaxial_class_writes import fill_cycle
from verify_folding_an_embedded_bigon import fold_bigon
from verify_sphere_mixed_carrier_publication import mixed_pillow


def canonical_fillings(table, flags):
    """Insert the raw pillow and fill its one-sector and two-sector contours."""
    n = table.size()
    mixed_pillow(table, flags)
    fill_cycle(table, [(n, 0, (1, 2, 3))])
    fill_cycle(table, [(n, 2, (0, 1, 3)), (n + 1, 2, (0, 3, 1))])


def extract_cells(table, numbers):
    indices = {number: i for i, number in enumerate(numbers)}
    block = R.Triangulation3()
    cells = block.newTetrahedra(len(numbers))
    for number, cell in zip(numbers, cells, strict=True):
        original = table.tetrahedron(number)
        for facet in range(4):
            neighbour = original.adjacentTetrahedron(facet).index()
            if neighbour in indices and cell.adjacentTetrahedron(facet) is None:
                cell.join(facet, cells[indices[neighbour]], original.adjacentGluing(facet))
    return block


def trace_banks(old, new, block, flags):
    vertices, edges = [], []
    for index, order in flags:
        tetra = old.tetrahedron(index)
        gluing = tetra.adjacentGluing(order[3])
        banks = [(index, order), (tetra.adjacentTetrahedron(order[3]).index(),
                                 [gluing[i] for i in order])]
        for number, corners in banks:
            outside = new.tetrahedron(number)
            local = outside.adjacentTetrahedron(corners[3]).index() - old.size()
            assert 0 <= local < block.size()
            match = outside.adjacentGluing(corners[3])
            o, s, d, facet = [match[c] for c in corners]
            cell = block.tetrahedron(local)
            assert cell.triangle(facet).isBoundary()
            vertices.append(tuple(cell.vertex(c).index() for c in (o, s, d)))
            edges.append(tuple(cell.edge(a, b).index() for a, b in combinations((o, s, d), 2)))
    return vertices, edges


def check_old_edges(old, new, shared):
    old_to_new = {}
    for vertex in old.vertices():
        images = {new.tetrahedron(em.simplex().index()).vertex(em.vertex()).index()
                  for em in vertex.embeddings()}
        assert len(images) == 1
        old_to_new[vertex.index()] = images.pop()
    assert len(set(old_to_new.values())) == old.countVertices()
    image = {}
    for edge in old.edges():
        lifts = {new.tetrahedron(em.simplex().index()).edge(em.vertices()[0], em.vertices()[1]).index()
                 for em in edge.embeddings()}
        assert len(lifts) == (2 if edge.index() == shared else 1)
        for lift in lifts:
            assert lift not in image
            image[lift] = edge.index()
    assert len(image) == old.countEdges() + 1


def simplify_relative(block):
    """A relative Pachner/2-0 certificate terminating in the two-tetrahedron pillow."""
    reduced = R.Triangulation3(block)
    moves = (("triangle", 2, "pachner"), ("edge", 2, "pachner"),
             ("vertex", 5, "move20"), ("edge", 10, "move20"),
             ("triangle", 3, "pachner"), ("vertex", 3, "pachner"))
    for kind, index, operation in moves:
        face = getattr(reduced, kind)(index)
        assert not face.isBoundary() and getattr(reduced, operation)(face)
        assert reduced.countBoundaryTriangles() == 4
    assert reduced.size() == 2 and reduced.isoSig() == "cHaba" and reduced.isBall()


def stabilized_filling(old, data):
    n = old.size()
    flags = data["stamped_faces"]
    back = []
    for i, order in flags:
        cell = old.tetrahedron(i)
        gluing = cell.adjacentGluing(order[3])
        back.append((cell.adjacentTetrahedron(order[3]).index(), [gluing[k] for k in order]))

    mixed = R.Triangulation3(old)
    mixed_pillow(mixed, flags)
    disk = []
    for face in data["publication_faces"]:
        original = next(em for em in mixed.triangle(face).embeddings() if em.simplex().index() < n)
        disk.append((original.simplex().index(), original.face()))
    bare = R.Triangulation3(old)
    fold_bigon(bare, disk, 0, 2)
    fold_bigon(mixed, disk, 0, 2)
    start = mixed.size()
    i, (o, s, d, facet) = back[1]
    fill_cycle(mixed, [(n + 1, 3, (1, 0, 2)), (n, 0, (1, 2, 3)), (i, facet, (s, d, o))])
    i, (o, s, d, facet) = back[0]
    fill_cycle(mixed, [(i, facet, (o, s, d)), (n, 3, (0, 2, 1))])
    cylinder = extract_cells(mixed, [n, n + 1, *range(start, mixed.size())])
    assert cylinder.isValid() and cylinder.isConnected() and cylinder.isOrientable()
    assert cylinder.countBoundaryComponents() == 2 and cylinder.size() == 12
    assert cylinder.fundamentalGroup().countGenerators() == 0
    assert all(b.eulerChar() == 2 and b.countTriangles() == 2
               for b in cylinder.boundaryComponents())
    ends = [cylinder.tetrahedron(0).vertex(k).boundaryComponent() for k in (2, 3)]
    assert ends[0] != ends[1]
    assert not cylinder.tetrahedron(0).edge(2, 3).isBoundary()

    # Compare ALL corner and edge occurrences of the pre-publication tetrahedra.
    for dim in (0, 1):
        seen, inverse = {}, {}
        for i in range(n):
            before, after = bare.tetrahedron(i), mixed.tetrahedron(i)
            for j in range(4 if dim == 0 else 6):
                old_id, new_id = before.face(dim, j).index(), after.face(dim, j).index()
                assert seen.setdefault(old_id, new_id) == new_id
                assert inverse.setdefault(new_id, old_id) == old_id
    assert bare.isSphere() and mixed.isValid() and mixed.isClosed() and mixed.isOrientable()
    assert mixed.homology().rank() == 1
    closed = R.Triangulation3(mixed)
    closed.simplify()
    assert [summand.isoSig() for summand in closed.summands()] == [R.Example3.sphereBundle().isoSig()]
    print(f"Relative S² × I {cylinder.isoSig()} has its new edge on opposite shores.")


def verify():
    path = Path(__file__).with_name("fixtures") / "mixed-carrier-before-publication.json"
    data = json.loads(path.read_text())
    old = R.Triangulation3.tightDecoding(data["table"])
    flags = data["stamped_faces"]
    diagonals = {old.tetrahedron(i).edge(s, d).index() for i, (_, s, d, _) in flags}
    assert len(diagonals) == 1
    assert len({old.tetrahedron(i).edge(a, b).index()
                for i, (o, s, d, _) in flags for a, b in ((o, s), (o, d), (s, d))}) == 5
    table = R.Triangulation3(old)
    canonical_fillings(table, flags)
    block = extract_cells(table, range(old.size(), table.size()))
    assert block.size() == 8 and block.isValid() and block.isOrientable()
    assert block.countBoundaryComponents() == 1 and block.countBoundaryTriangles() == 4
    assert block.boundaryComponent(0).eulerChar() == 2 and block.isBall()
    simplify_relative(block)
    vertices, edges = trace_banks(old, table, block, flags)
    assert vertices[0] == vertices[1] and vertices[2] == vertices[3]
    assert vertices[0][1:] == vertices[2][1:]
    assert len(set(vertices[0] + vertices[2])) == 4
    assert edges[0][:2] == edges[1][:2] and edges[2][:2] == edges[3][:2]
    assert edges[0][2] == edges[3][2] and edges[1][2] == edges[2][2]
    assert len(set(edges[0] + edges[2])) == 6
    # The physical stitch is the very same local edge in both raw pillow tetrahedra.
    for c in (0, 1):
        cell = block.tetrahedron(c)
        assert cell.vertex(2) == cell.vertex(3)
    assert block.tetrahedron(0).edge(2, 3) == block.tetrahedron(1).edge(2, 3)
    check_old_edges(old, table, diagonals.pop())
    assert old.isSphere() and table.isSphere()
    print(f"Relative ball {block.isoSig()} has four boundary banks with edge triples {edges}.")
    print("Both old carriers survive and the shared diagonal splits into two.")
    stabilized_filling(old, data)


if __name__ == "__main__":
    verify()
