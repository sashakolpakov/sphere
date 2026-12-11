"""Contract a whole marked interval and read its tangle from the native vertex link."""

from collections import defaultdict
from itertools import pairwise
from random import Random

from verify_backed_meridian_fan_splits import cycle_edges
from verify_local_meridian_fan_edits import R, join


def fixture(strands, height):
    # The payload is the join of the two port intervals. Their interior cross-edges
    # can carry any requested matching. Only the outer collar will be contracted.
    red = [("red", i) for i in range(strands + 2)]
    green = [("green", i) for i in range(strands + 2)]
    ports = red + green[::-1]
    bank = [("bank", i) for i in range(len(ports))]
    poles = [("pole", j) for j in range(height + 1)]
    cells = [(a, b, c, d) for a, b in pairwise(red) for c, d in pairwise(green)]
    for pole, red_end, green_end in (
        (poles[0], red[-1], green[0]),
        (poles[-1], red[0], green[-1]),
    ):
        cells.extend((pole, a, b, green_end) for a, b in pairwise(red))
        cells.extend((pole, red_end, a, b) for a, b in pairwise(green))
    for (a, b), (x, y) in zip(cycle_edges(bank), cycle_edges(ports), strict=True):
        for pole in (poles[0], poles[-1]):
            cells.extend(((pole, a, b, y), (pole, a, x, y)))
        cells.extend((a, b, p, q) for p, q in pairwise(poles))
    tri = R.Triangulation3()
    sides = defaultdict(list)
    for i, cell in enumerate(cells):
        tet = tri.newTetrahedron()
        tet.setDescription(str(i))
        for j in range(4):
            sides[frozenset(cell[:j] + cell[j + 1 :])].append((tet, cell, j))
    for faces in sides.values():
        assert len(faces) == 2
        join(*faces)
    assert tri.isValid() and tri.isSphere()
    return tri, cells, bank, ports, red, green


def vertex_indices(tri, cells, merged):
    indices = {}
    for tet in tri.tetrahedra():
        for i, label in enumerate(cells[int(tet.description())]):
            name = "hub" if label in merged else label
            actual = tet.vertex(i).index()
            assert indices.setdefault(name, actual) == actual
    assert len(set(indices.values())) == len(indices) == tri.countVertices()
    return indices


def edge_between(tri, left, right):
    (edge,) = (
        e for e in tri.edges() if {e.vertex(i).index() for i in range(2)} == {left, right}
    )
    return edge


def check(strands, height):
    tri, cells, bank, ports, red, green = fixture(strands, height)
    original = tri.size()
    merged = {bank[1]}
    for b in bank[2:-1]:
        indices = vertex_indices(tri, cells, merged)
        edge = edge_between(tri, indices["hub"], indices[b])
        assert edge.degree() == height + 2
        assert tri.collapseEdge(edge)
        merged.add(b)
    expected = original - (len(bank) - 3) * (height + 2)
    assert tri.isValid() and tri.isSphere() and tri.size() == expected
    remaining_tower = sum(
        [v[0] for v in cells[int(t.description())]] == ["bank", "bank", "pole", "pole"]
        for t in tri.tetrahedra()
    )
    assert remaining_tower == 3 * height

    indices = vertex_indices(tri, cells, merged)
    hub = tri.vertex(indices["hub"])
    link = hub.buildLink()
    inclusion = hub.buildLinkInclusion()
    assert link.isSphere()
    directions = {}
    for triangle in link.triangles():
        t = triangle.index()
        tet = tri.tetrahedron(inclusion.tetImage(t))
        perm = inclusion.facePerm(t)
        assert tet.vertex(perm[3]) == hub
        for i in range(3):
            direction = triangle.vertex(i).index()
            target = tet.vertex(perm[i]).index()
            assert directions.setdefault(target, direction) == direction
    ordered = [directions[indices[x]] for x in ports[1:-1]]
    assert len(set(ordered)) == len(ordered)
    link_edges = {
        frozenset(e.vertex(i).index() for i in range(2)) for e in link.edges()
    }
    assert all(frozenset(ab) in link_edges for ab in pairwise(ordered))

    # Extract the orders from the actual link path, and the partners from the
    # ends of the selected true edges of the unchanged tangle.
    direction_position = {d: i for i, d in enumerate(ordered)}
    input_positions = sorted(direction_position[directions[indices[x]]] for x in red[1:-1])
    output_positions = sorted(
        (direction_position[directions[indices[x]]] for x in green[1:-1]), reverse=True
    )
    rank = list(range(strands))
    rng = Random(37 * strands + height)
    for _ in range(8):
        rng.shuffle(rank)
        decoded = {}
        for i, j in enumerate(rank):
            arc = edge_between(tri, indices[red[1 + i]], indices[green[1 + j]])
            ends = [direction_position[directions[arc.vertex(k).index()]] for k in range(2)]
            source, target = sorted(ends)
            decoded[input_positions.index(source)] = output_positions.index(target)
        assert [decoded[i] for i in range(strands)] == rank
    print(f"{strands} strands, height {height}: {original} -> {expected}, {remaining_tower} tower cells")


if __name__ == "__main__":
    for size, depth in ((2, 2), (4, 7), (8, 21), (12, 40)):
        check(size, depth)
