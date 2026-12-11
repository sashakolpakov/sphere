"""Compare separate red disks and green intervals with the corner table after paired repairs."""

from verify_paired_hole_cap_union import support
from verify_two_successive_paired_meridian_clocks import (
    CUFFS, R, coords, crush, edge_ref, initial, reconnect, run,
)


def paired_table(height, schedule, original_size, **layout):
    src = run(height, *schedule, **layout)
    tri, old = crush(src, height, schedule)
    tri, joins = reconnect(tri, old, src, schedule, height)
    main = joins[0][0][0].component()
    ancestry = {}
    for j, new in old.items():
        if new.component() != main:
            continue
        labels = src.tetrahedron(j).description().split()
        assert labels[:1] == labels[2:3] == ["outside"]
        i = int(labels[3])
        assert i < original_size and i not in ancestry
        ancestry[i] = new
    assert len(ancestry) == main.size()
    return corners(ancestry)


def corners(ancestry):
    reverse = {tet.index(): i for i, tet in ancestry.items()}
    table = {}
    for i, tet in ancestry.items():
        for j in range(4):
            mate = tet.adjacentTetrahedron(j)
            gl = tet.adjacentGluing(j)
            table[i, j] = reverse[mate.index()], tuple(gl[k] for k in range(4))
    return table


def marks(tri, height, index, green):
    offset = 23 * index
    rows = {}
    caps = {}
    cuff_rows = set().union(*CUFFS[2 * index : 2 * index + 2])
    for tet in tri.tetrahedra():
        fields = tet.description().split()
        if "private-cap" in fields:
            j = fields.index("private-cap")
            sign, row = map(int, fields[j + 1 :])
            if sign == 1 and row in cuff_rows:
                caps[row] = tet.triangle(3)
        if "on" in fields:
            continue
        if index == 0 and "material" in fields:
            j = fields.index("material")
            row, pole, left, right, other = map(int, fields[j + 1 :])
            rows[row] = tet, left, right, other
        elif index == 1 and "deep" in fields:
            j = fields.index("deep")
            level, row, pole, other, left, right = map(int, fields[j + 1 :])
            if level == height - 1:
                rows[row] = tet, left, right, other
    faces = {face.index(): face for face in caps.values()}
    for row in range(offset + 2, offset + 20):
        tet, _, _, other = rows[row]
        face = tet.triangle(other)
        faces[face.index()] = face
    v, e, f, incident = support(faces)
    assert len(f) == 34 and len(v) - len(e) + len(f) == 1
    assert sum(n == 1 for n in incident.values()) == 2
    green_edges = set()
    green_vertices = set()
    for row in range(green, green + 3):
        tet, a, b, _ = rows[row]
        green_edges.add(edge_ref((tet, a, b)).index())
        green_vertices.update((tet.vertex(a).index(), tet.vertex(b).index()))
    return (v, e, f), (green_vertices, green_edges, set())


def separated_table(source, height):
    vertices, edges, faces = set(), set(), set()
    # There is no pairing input. These fixed sets can be formed in either order.
    for index, green in enumerate((50, 55)):
        for v, e, f in marks(source, height, index, green):
            assert vertices.isdisjoint(v)
            vertices.update(v)
            edges.update(e)
            faces.update(f)
    normal, retained = coords(source, vertices, edges, faces)
    surface = R.NormalSurface(source, R.NormalCoords.Standard, normal)
    assert surface.embedded() and len(surface.components()) == 4
    assert all(s.eulerChar() == 2 for s in surface.components())
    target = surface.crush()
    main = max(target.components(), key=lambda c: c.size())
    live = {
        i: target.tetrahedron(k)
        for i, k in retained.items() if target.tetrahedron(k).component() == main
    }
    removed = 0
    for height_here, bank in ((height, 1), (height - 1, 24)):
        # Begin at the exterior two-cell pair. Removing it exposes the next
        # two-cell edge in the front fan, then one at each remaining level.
        n = 0
        while n < height_here:
            candidates = []
            for i, tet in live.items():
                labels = source.tetrahedron(i).description().split()
                if "front" in labels:
                    j = labels.index("front")
                    belongs = int(labels[j + 1]) == bank
                elif "deep" in labels:
                    j = labels.index("deep")
                    belongs = int(labels[j + 2]) == bank
                else:
                    belongs = False
                if not belongs:
                    continue
                for k in range(6):
                    edge = tet.edge(k)
                    if edge.degree() == 2 and target.has20(edge):
                        candidates.append(edge)
            assert len(candidates) == 1
            edge = candidates[0]
            ids = {em.tetrahedron().index() for em in edge.embeddings()}
            old = [i for i, tet in live.items() if tet.index() in ids]
            assert len(old) == 2
            for i in old:
                del live[i]
            assert target.move20(edge)
            n += 1
            removed += 2
    return corners(live), removed


if __name__ == "__main__":
    for h in (3, 4):
        original = initial(h)
        canonical, removed = separated_table(original, h)
        for schedule in ((50, 55), (55, 50)):
            assert paired_table(h, schedule, original.size()) == canonical
        print(h, removed, len(canonical) // 4, "identical original tetrahedron corner tables")
