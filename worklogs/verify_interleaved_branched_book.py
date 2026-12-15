"""A cyclic cover with all writing poles and numbered stations fully ramified."""

from verify_numbered_book_matching import R, make_book, rotation, vertices

# isort: split
from verify_arbitrary_length_pole_routes import lift_banks


def glue_sheets(table, disks, sheet_count):
    """Slit each flagged oriented disk and reglue its banks by a sheet permutation."""
    result = R.Triangulation3()
    size = table.size()
    for _ in range(sheet_count):
        result.insertTriangulation(table)
    cuts = [(lift_banks(table, flags), permutation) for flags, permutation in disks]
    for banks, _ in cuts:
        for sheet in range(sheet_count):
            for (i, order), _ in banks:
                result.tetrahedron(sheet * size + i).unjoin(order[3])
    for banks, permutation in cuts:
        for sheet, other in enumerate(permutation):
            for (i, start), (j, end) in banks:
                gluing = R.Perm4(*(end[start.index(c)] for c in range(4)))
                result.tetrahedron(sheet * size + i).join(
                    start[3], result.tetrahedron(other * size + j), gluing)
    return result


def interleaved_book(n, degree):
    table, poles, sites, _ = make_book(n)
    q, x, r = vertices(table, poles)
    z = vertices(table, sites)
    s, = (v.index() for v in table.vertices() if v.index() not in {q, x, r, *z})
    hub, = (e for e in table.edges() if {e.vertex(j).index() for j in (0, 1)} == {s, x})
    fan = [None] * (n - 1)
    terminal = None
    for em in hub.embeddings():
        tet = em.simplex()
        corner = {tet.vertex(c).index(): c for c in range(4)}
        i, j = (k for k in range(n) if z[k] in corner)
        if j == i + 1:
            fan[i] = (tet.index(), corner[x], (corner[s], corner[z[i]], corner[z[j]]))
        if j == n - 1:
            terminal = (tet.index(), corner[z[i]], (corner[x], corner[s], corner[z[j]]))
    assert terminal is not None and all(f is not None for f in fan)
    flags = [*fan, terminal]
    tet = table.tetrahedron(terminal[0])
    shared = tet.edge(terminal[2][0], terminal[2][2])
    for a, b, c in ((x, z[-1], q), (q, z[-1], r)):
        for face in table.triangles():
            em = face.embedding(0)
            tet = em.simplex()
            corner = {tet.vertex(j).index(): j for j in range(4) if j != em.face()}
            if set(corner) == {a, b, c} and tet.edge(corner[a], corner[b]) == shared:
                flags.append((tet.index(), em.face(), (corner[a], corner[b], corner[c])))
                shared = tet.edge(corner[b], corner[c])
                break
        else:
            raise AssertionError("The terminal flap does not use the shared true edge")
    cycle = [(i + 1) % degree for i in range(degree)]
    cover = glue_sheets(table, [(flags, cycle)], degree)
    assert cover.isValid() and cover.isOrientable() and cover.isConnected() and cover.isSphere()
    assert cover.size() == degree * table.size() and cover.countVertices() == table.countVertices()
    sizes = range(degree)

    def lifts(i, c):
        return {cover.tetrahedron(sheet * table.size() + i).vertex(c).index() for sheet in sizes}

    names = {tet.description(): tet for tet in table.tetrahedra() if tet.description()}
    numbers = []
    for name, c in sites:
        values = lifts(names[name].index(), c)
        assert len(values) == 1
        numbers.append(values.pop())
    em = hub.embedding(0)
    i, p = em.simplex().index(), em.vertices()
    hubs = {cover.tetrahedron(sheet * table.size() + i).edge(p[0], p[1]).index() for sheet in sizes}
    assert len(hubs) == 1
    word = rotation(cover.edge(hubs.pop()))
    start = word.index(numbers[0])
    numbered = [numbers.index(value) for value in word[start:] + word[:start]]
    assert numbered in (list(range(n)) * degree, ([0] + list(range(n-1, 0, -1))) * degree)

    for j in range(n - 1):
        i = names[f"lower{2*j+1}"].index()
        cells = [cover.tetrahedron(sheet * table.size() + i) for sheet in sizes]
        for a, b in ((0, 1), (0, 3), (1, 3)):
            assert len({cell.edge(a, b).index() for cell in cells}) == degree
        for cell in cells:
            midpoint = cell.vertex(2).index()
            assert sorted(rotation(cell.edge(0, 1))) == sorted((midpoint, numbers[j], midpoint))
    return cover, numbered


if __name__ == "__main__":
    for degree in (2, 3, 5):
        triangulation, word = interleaved_book(7, degree)
        print(f"Degree {degree}, {triangulation.size()} tetrahedra, numbered XS link {word}.")
