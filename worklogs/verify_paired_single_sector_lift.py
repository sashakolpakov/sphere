"""Check adjacent passive-sector lifts and their actual paired placeholders."""

from collections import defaultdict

import regina

from verify_doubled_fan_pair_merger import join_named


def verify(size=7):
    rim = list(range(5, 5 + size))
    rows = [[pole, (pole + 1) % 5, x, y] for pole in range(5)
            for x, y in zip(rim, rim[1:] + rim[:1])]
    tri = regina.Triangulation3()
    facets = defaultdict(list)
    for i, row in enumerate(rows):
        tri.newTetrahedron()
        for f in range(4):
            facets[frozenset(row[:f] + row[f + 1:])].append((i, f))
    for pair in facets.values():
        assert len(pair) == 2
        join_named(tri, rows, *pair)
    assert tri.isSphere()

    def edge(cell, x, y):
        i, j = rows[cell].index(x), rows[cell].index(y)
        return tri.tetrahedron(cell).edge(regina.Edge3.edgeNumber[i][j])

    def sectors(e):
        return [emb.simplex().index() for emb in e.embeddings()]

    def same_circle(first, second):
        return len(first) == len(second) and any(
            first == seq[j:] + seq[:j]
            for seq in (second, second[::-1]) for j in range(len(seq)))

    a, c = 0, 1
    expected = sectors(edge(0, a, c))
    archive = []
    for old in range(size):
        x, y = rows[old][2:]
        large = edge(old, a, c)
        directions = [rows[e.simplex().index()][e.vertices()[2]]
                      for e in large.embeddings()]
        vertices = {tri.tetrahedron(old).vertex(i).index(): name
                    for i, name in enumerate(rows[old])}
        before = tri.size()
        assert tri.zeroTwoMove(large, directions.index(x), directions.index(y))
        new = range(before, before + 2)
        for i in new:
            rows.append([vertices[tri.tetrahedron(i).vertex(k).index()] for k in range(4)])
        inner = edge(old, a, c)
        shelved, = [i for i in new if edge(i, a, c) == inner]
        placeholder, = [i for i in new if i != shelved]
        assert set(sectors(inner)) == {old, shelved}
        assert edge(shelved, x, y) == edge(placeholder, x, y) != edge(old, x, y)
        assert set(sectors(edge(placeholder, x, y))) == {shelved, placeholder}
        expected[expected.index(old)] = placeholder
        assert same_circle(expected, sectors(edge(placeholder, a, c)))
        archive.append((old, shelved, placeholder, x, y))
    assert tri.isSphere() and tri.size() == 7 * size
    for old, shelved, placeholder, x, y in archive:
        assert set(sectors(edge(old, a, c))) == {old, shelved}
        assert set(sectors(edge(placeholder, x, y))) == {shelved, placeholder}
    print(dict(initial=5 * size, final=tri.size(), private_rails=len(archive),
               placeholders_in_saved_order=len(expected)))


if __name__ == '__main__':
    verify()
