"""Replay five independent physical edge writes on a single rooted numerical cycle."""

import json
from pathlib import Path

from verify_repeated_radial_splices import R

# isort: split
from verify_coaxial_class_writes import fill_cycle
from verify_compressed_radial_scar import rotation
from verify_lune_midpoint_vertices import bisect
from verify_sphere_mixed_carrier_publication import mixed_pillow


def vertices(table, flags):
    locations = {tet.description(): tet for tet in table.tetrahedra() if tet.description()}
    return [locations[name].vertex(corner).index() for name, corner in flags]


def make_book(n):
    """Bisect the qS edge, print the upper rail, then isolate each remaining lower page."""
    book = R.Triangulation3()
    cells = book.newTetrahedra(2 * n)
    for i in range(n):
        for facet in range(3):
            cells[2 * i].join(facet, cells[2 * i + 1], R.Perm4())
        cells[2 * i + 1].join(3, cells[(2 * i + 2) % (2 * n)], R.Perm4())

    table, midpoint = bisect(book, book.tetrahedron(0).edge(0, 2))
    for i in range(2 * n):
        for child in (2 * i, 2 * i + 1):
            tet = table.tetrahedron(child)
            side = "lower" if tet.vertex(2) == midpoint else "upper"
            tet.setDescription(f"{side}{i}")
    poles = [("lower0", corner) for corner in range(3)]
    sites = [(f"lower{2*i}", 3) for i in range(n)]
    rail = []
    for i in range(n):
        boundary = next(tet for tet in table.tetrahedra() if tet.description() == f"upper{2*i+1}")
        assert table.pachner(boundary.triangle(3))
        new = table.tetrahedron(table.size() - 1)
        new.setDescription(f"rail{i}")
        positions = vertices(table, sites)
        corners = [j for j in range(4) if new.vertex(j).index() in
                   {positions[i], positions[(i + 1) % n]}]
        assert len(corners) == 2
        rail.append((f"rail{i}", corners))

    for j in range(n - 1):
        q, x, midpoint = vertices(table, poles)
        positions = vertices(table, sites)
        for axis in table.edges():
            if {axis.vertex(i).index() for i in (0, 1)} != {q, x}:
                continue
            word = rotation(axis)
            if positions[j] not in word or sum(v in positions for v in word) < 2:
                continue
            index = word.index(positions[j])
            a, b = (index - 1) % len(word), (index + 1) % len(word)
            start = table.size()
            assert word[a] == word[b] == midpoint and table.move02(axis, a, b)
            table.tetrahedron(start).setDescription(f"gate{j}")
            table.tetrahedron(start + 1).setDescription(f"mate{j}")
            break
        else:
            raise AssertionError("Missing isolated site")
    assert table.size() == 7 * n - 2 and table.isValid() and table.isSphere()
    return table, poles, sites, rail


def check_marks(table, sites, rail, chords):
    positions = vertices(table, sites)
    assert len(set(positions)) == len(positions)
    by_name = {tet.description(): tet for tet in table.tetrahedra() if tet.description()}
    rail_edges = []
    for i, (name, corners) in enumerate(rail):
        edge = by_name[name].edge(*corners)
        assert {edge.vertex(j).index() for j in (0, 1)} == {
            positions[i], positions[(i + 1) % len(positions)]
        }
        rail_edges.append(edge.index())
    assert len(set(rail_edges)) == len(positions)
    for index, (a, b) in chords:
        edge = table.tetrahedron(index).edge(2, 3)
        assert {edge.vertex(j).index() for j in (0, 1)} == {positions[a], positions[b]}
        assert edge.index() not in rail_edges


def check_virgin_gap(closed, poles, sites, rail):
    """Expose the two-triangle page separator after the first write."""
    table = R.Triangulation3(closed)
    for j in (4, 3):
        names = {f"gate{j}", f"mate{j}"}
        axis, = [edge for edge in table.edges() if edge.degree() == 2
                 and {em.simplex().description() for em in edge.embeddings()} == names]
        assert table.move20(axis)
    tag, corners = rail[3]
    cell = next(tet for tet in table.tetrahedra() if tet.description() == tag)
    assert cell.edge(*corners).degree() == 3 and table.pachner(cell.edge(*corners))
    positions = vertices(table, sites)
    q, x, midpoint = vertices(table, poles)
    faces = [f for f in table.triangles() if {em.simplex().vertex(em.face()).index()
             for em in f.embeddings()} == {positions[3], positions[4]}]
    assert len(faces) == 2
    corners = [{face.vertex(c).index() for c in range(3)} for face in faces]
    edges = [{face.edge(i).index() for i in range(3)} for face in faces]
    assert len(corners[0] | corners[1]) == 4 and len(edges[0] | edges[1]) == 5
    assert {q, x, midpoint} in corners and corners[0] & corners[1] == {x, midpoint}
    for face in faces:
        for em in face.embeddings():
            assert em.simplex().vertex(em.face()).index() in {positions[3], positions[4]}
    assert table.isSphere()


def verify():
    path = Path(__file__).with_name("fixtures") / "numbered-book-matching.json"
    data = json.loads(path.read_text())
    table, poles, sites, rail = make_book(data["sites"])
    chords = []
    check_marks(table, sites, rail, chords)
    for row in data["writes"]:
        a, b = row["pair"]
        start = table.size()
        positions = vertices(table, sites)
        q, x, _ = vertices(table, poles)
        axes = []
        for (i, (c0, c1, c2, _)), site in zip(row["flags"], (a, b), strict=True):
            tet = table.tetrahedron(i)
            assert [tet.vertex(j).index() for j in (c0, c1, c2)] == [q, x, positions[site]]
            axes.append(tet.edge(c0, c1).index())
        assert axes[0] != axes[1]
        mixed_pillow(table, row["flags"])
        for trace, expected in ((None, [0, 0]), (row["q_cap"], [0]), (row["x_cap"], [])):
            if trace is not None:
                fill_cycle(table, trace)
            assert table.isValid() and table.isOrientable()
            assert [v.linkEulerChar() for v in table.vertices() if v.linkEulerChar() != 2] == expected
        chords.append((start, (a, b)))
        check_marks(table, sites, rail, chords)
        assert table.isClosed() and table.isConnected() and table.isSphere()
        if len(chords) == 1:
            check_virgin_gap(table, poles, sites, rail)
    assert table.size() == data["final_size"]
    print(f"Five writes on the ten-site numerical cycle end in a {table.size()}-tetrahedron sphere.")
    print("Recovered matching", [pair for _, pair in chords])


if __name__ == "__main__":
    verify()
