"""Audit the forest cutoff, chamber labels, and a relative annular grid replacement."""

from collections import defaultdict
from itertools import product

from verify_interleaved_two_hub_reset import R
from fan_archive_compression import Certificate, recone_certificate
from slit_boundary_tools import extract
from verify_paired_block_annular_normalization import compile_diagram, repaired_fixture


def cycle(order, start):
    result = [start]
    pos = order[start]
    while pos != start:
        result.append(pos)
        pos = order[pos]
    return result


def circular_equal(first, second):
    if len(first) != len(second) or not first:
        return first == second
    j = second.index(first[0])
    aligned = second[j:] + second[:j]
    return first == aligned or first == aligned[:1] + list(reversed(aligned[1:]))


def pure_edge(tet, first):
    return tet.edge(R.Edge3.edgeNumber[first][first + 1]).index()


def annular_index(red_order, green_order, signs):
    _, _, table = compile_diagram(red_order, green_order, signs)
    states = list(product(range(len(signs)), (-1, 1), (-1, 1)))
    states.sort(key=lambda s: -(signs[s[0]] * s[1] * s[2]))
    state_tet = {state: i for i, state in enumerate(states)}
    blue_core = pure_edge(table.tetrahedron(state_tet[0, 1, 1]), 2)
    red_core = pure_edge(table.tetrahedron(state_tet[0, 1, 1]), 0)
    r = cycle(red_order, 0)
    g = cycle(green_order, 0)
    joint = set(r) & set(g)
    tets = {state_tet[x, 1, 1] for x in joint}
    assert tets == {t.index() for t in table.tetrahedra()
                    if (pure_edge(t, 0), pure_edge(t, 2)) == (red_core, blue_core)}
    for axis, order in [(blue_core, r), (red_core, g)]:
        actual = [e.simplex().index() for e in table.edge(axis).embeddings()
                  if e.simplex().index() in tets]
        assert circular_equal(actual, [state_tet[x, 1, 1] for x in order if x in joint])
    # Original G crossings are permanently hard, including its fixed red repairs.
    hard = {state_tet[x, a, b] for x, a, b in states if x in g}
    return table, (red_core, blue_core), tets, hard


def forest_cut(table, hard):
    hard = set(hard)
    red_faces = defaultdict(dict)
    blue_dirs = defaultdict(set)
    for tet in table.tetrahedra():
        for u in (2, 3):
            vertex = tet.vertex(u).index()
            opposite = 5 - u
            link_face = tet.triangle(opposite).index()
            radials = [tet.edge(R.Edge3.edgeNumber[u][j]).index() for j in (0, 1)]
            red_faces[vertex][link_face] = (*radials, tet.index(), opposite)
            blue_dirs[vertex].add(pure_edge(tet, 2))
    for u, faces in red_faces.items():
        parent = {v: v for a, b, _, _ in faces.values() for v in (a, b)}

        def root(v):
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            return v

        removed = 0
        for a, b, i, f in faces.values():
            a, b = root(a), root(b)
            if a == b:
                hard.add(i)
                hard.add(table.tetrahedron(i).adjacentTetrahedron(f).index())
                removed += 1
            else:
                parent[a] = b
        assert removed == len(blue_dirs[u]) - 1
    blue_edges = {pure_edge(tet, 2) for tet in table.tetrahedra()}
    red_edges = {pure_edge(tet, 0) for tet in table.tetrahedra()}
    for axis in red_edges | blue_edges:
        hard.add(table.edge(axis).front().simplex().index())
    for axis in blue_edges:
        ring = [emb.simplex().index() for emb in table.edge(axis).embeddings()]
        start = next(i for i, tet in enumerate(ring) if tet in hard)
        segment = []
        for i in ring[start + 1:] + ring[:start + 1]:
            if i not in hard:
                segment.append(table.tetrahedron(i))
                continue
            for u in (2, 3):
                faces = {tet.triangle(5 - u).index() for tet in segment}
                vertices = {tet.edge(R.Edge3.edgeNumber[u][r]).index()
                            for tet in segment for r in (0, 1)}
                assert len(faces) == len(segment)
                if segment:
                    assert len(vertices) == len(faces) + 1
            segment = []
    return hard


def grid_replacement():
    rows, cols = 7, 8
    red = tuple(i * cols + (j + 1) % cols for i in range(rows) for j in range(cols))
    green = tuple(((i + 1) % rows) * cols + j for i in range(rows) for j in range(cols))
    table, (red_core, blue_core), kept_joint, hard = annular_index(red, green, (1,) * len(red))
    assert table.isSphere()
    forest_cut(table, hard)

    def consecutive(axis, opposite, avoid, length):
        word = [pure_edge(emb.simplex(), opposite) for emb in table.edge(axis).embeddings()]
        assert len(set(word)) == len(word)
        j = word.index(avoid)
        return set((word[j + 1:] + word[:j])[:length])

    widths = 9, 8
    reds = consecutive(blue_core, 0, red_core, widths[0])
    blues = consecutive(red_core, 2, blue_core, widths[1])
    cells = {tet.index() for tet in table.tetrahedra()
             if pure_edge(tet, 0) in reds and pure_edge(tet, 2) in blues}
    assert len(cells) == widths[0] * widths[1]
    piece, _ = extract(table, cells, set())
    assert piece.isBall() and piece.countBoundaryTriangles() == 2 * sum(widths)
    size = piece.countBoundaryTriangles()
    cert = Certificate(cells, set(), [], True, "two proper grid intervals", size, size)
    new_table, kept = recone_certificate(table, cert)
    assert new_table.isSphere() and new_table.size() == table.size() - len(cells) + size
    old_ref, = kept_joint
    new_ref = kept[old_ref]
    wanted = pure_edge(new_ref, 0), pure_edge(new_ref, 2)
    hits = [tet.index() for tet in new_table.tetrahedra()
            if set(wanted) <= {tet.edge(j).index() for j in range(6)}]
    assert hits == [new_ref.index()]
    return table.size(), new_table.size()


if __name__ == "__main__":
    r, g, signs = repaired_fixture(return_diagram=True)
    table, _, common, hard = annular_index(r, g, signs)
    assert table.isSphere() and len(common) == 10
    forest_cut(table, hard)
    print("native paired register,", len(common), "lifted original crossings")
    print("native annular grid before and after,", grid_replacement())
