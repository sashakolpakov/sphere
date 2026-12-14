"""Add a second true source-to-target edge, with both ends read on a numbered register."""

import json
from pathlib import Path

from regina import engine as R


def register_word(table, root):
    tetrahedron = next(tet for tet in table.tetrahedra() if tet.description() == "register")
    a, b, first, second = root
    edge = tetrahedron.edge(a, b)
    sectors = list(edge.embeddings())
    start = next(i for i, emb in enumerate(sectors)
                 if emb.simplex() == tetrahedron and {emb.vertices()[0], emb.vertices()[1]} == {a, b})
    forward = sectors[start].vertices()[2] == first
    assert sectors[start].vertices()[2 if forward else 3] == first
    assert sectors[start].vertices()[3 if forward else 2] == second
    order = [sectors[(start + j if forward else start - j) % len(sectors)] for j in range(len(sectors))]
    return [emb.simplex().vertex(emb.vertices()[2 if forward else 3]).index() for emb in order]


def anchored_vertex(table, name, corner):
    return next(tet for tet in table.tetrahedra() if tet.description() == name).vertex(corner).index()


def edge_count(table, first, second):
    return sum({e.vertex(0).index(), e.vertex(1).index()} == {first, second} for e in table.edges())


def shortcut(table, pole, middle, left, right):
    """Find the two consecutive sectors (left,middle),(middle,right) and flip their face."""
    faces = set()
    for e in table.edges():
        if e.vertex(0).index() != pole or e.vertex(1).index() != pole:
            continue
        for emb in e.embeddings():
            tet, p = emb.simplex(), emb.vertices()
            if tet.vertex(p[2]).index() != middle:
                continue
            face = tet.triangle(p[3])
            opposite = {side.simplex().vertex(side.face()).index() for side in face.embeddings()}
            if opposite == {left, right} and table.hasPachner(face):
                faces.add(face.index())
    (face,) = faces
    assert table.pachner(table.triangle(face))


def verify():
    path = Path(__file__).with_name("fixtures") / "two-numbered-receipts-at-one-source.json"
    data = json.loads(path.read_text())
    table = R.Triangulation3.tightDecoding(data["face_table"])
    tet, *chart = data["register"]
    table.tetrahedron(tet).setDescription("register")
    for name in ("q", "X"):
        table.tetrahedron(data[name][0]).setDescription(name)
    assert table.isValid() and table.isClosed() and table.isOrientable() and table.isSphere()
    size = table.size()
    assert size == data["expected_size"]
    positions = data["positions"]
    assert len(set(positions.values())) == 4
    degree = len(register_word(table, chart))

    def reading():
        word = register_word(table, chart)
        assert len(word) == degree
        return {name: word[i] for name, i in positions.items()}

    before = reading()
    assert edge_count(table, before["source"], before["first_target"]) == 1
    assert edge_count(table, before["source"], before["second_target"]) == 0
    for middle, left in (("q", "source_guard"), ("source_guard", "source")):
        row = reading()
        central = anchored_vertex(table, "q", data["q"][1]) if middle == "q" else row[middle]
        shortcut(table, anchored_vertex(table, "X", data["X"][1]), central, row[left], row["second_target"])
        assert edge_count(table, reading()["source"], reading()["first_target"]) == 1

    after = reading()
    assert edge_count(table, after["source"], after["second_target"]) == 1
    pole = anchored_vertex(table, "X", data["X"][1])
    sector = sorted([pole, pole, after["source"], after["second_target"]])
    assert any(sorted(tet.vertex(i).index() for i in range(4)) == sector for tet in table.tetrahedra())
    assert table.size() == size + 2
    assert table.isValid() and table.isClosed() and table.isOrientable() and table.isSphere()
    print(f"S^3, {size} -> {table.size()} tetrahedra, register degree {degree}. "
          f"Position {positions['source']} is joined to both "
          f"{positions['first_target']} and {positions['second_target']}.")


if __name__ == "__main__":
    verify()
