"""Close the star tower in S^3; contract its tree and crush individually pierced caps."""

from collections import defaultdict, deque
from itertools import combinations

from verify_distinct_pole_seam import endpoints
from verify_local_meridian_fan_edits import R, join
from verify_star_tower_boundary_paths import original_handlebody


def boundary_face(tetra, omit):
    vertices = [tetra.vertex(i).index() for i in range(4)]
    indices = [i for i in range(4) if i != omit]
    face = [vertices[i] for i in indices]
    edges = {
        frozenset((vertices[i], vertices[j])): (
            "old",
            tetra.edge(R.Edge3.edgeNumber[i][j]).index(),
        )
        for i, j in combinations(indices, 2)
    }
    vertices[omit] = ("interior", tetra.index(), omit)
    return face, edges, (tetra, vertices, omit)


def cone_cell(tri, labels, collar, tip):
    """Keep adjacent inner front triangles behind both marked ends of a pierced cap."""
    base, apex = labels[:3], labels[3]
    witness = None
    if collar:
        a, b, c = sorted(base, key=lambda v: (isinstance(v, int), str(v)))
        inside = {v: ("inner", apex, v) for v in base}
        aa, bb, cc = (inside[v] for v in (a, b, c))
        cells = [(a, b, c, cc), (a, b, bb, cc), (a, aa, bb, cc), (aa, bb, cc, apex)]
    else:
        inside = {}
        cells = [tuple(labels)]
    faces = {}
    for corners in cells:
        tetra = tri.newTetrahedron()
        if tip is not None and a == base[0] and corners == (a, aa, bb, cc):
            witness = tetra, 0, 1
        for i in range(4):
            face = frozenset(corners[:i] + corners[i + 1 :])
            port = tetra, corners, i
            if face in faces:
                join(faces.pop(face), port)
            else:
                faces[face] = port
    outside = faces.pop(frozenset(base))
    sides = []
    for i in range(3):
        old = [base[(i + 1) % 3], base[(i + 2) % 3]]
        vertices = {apex, *old, *(inside[v] for v in old if v in inside)}
        side = {face: port for face, port in faces.items() if face <= vertices}
        assert len(side) == (3 if collar else 1)
        sides.append(side)
    return outside, sides, witness


def closed_star(n, height, marked):
    tri, table, top, bottom, pole = original_handlebody(n, height)
    length = len(top)
    blocks, paired = defaultdict(list), defaultdict(list)
    for j in range(length):
        a, b = j, (j + 1) % length
        upper = boundary_face(table[str((top[a], top[b], pole[0], pole[1]))], 3)
        lower = boundary_face(table[str(("rear", "lower", bottom[a], bottom[b]))], 0)
        for end, data in (("upper", upper), ("lower", lower)):
            blocks[end].append((*data, None, None))
        if j % 6 in (0, 4):
            continue
        cuff = 0 if j % 6 == 5 else j // 6 + 1
        plug = ("tube", cuff)
        for face in ((top[a], top[b], bottom[b]), (top[a], bottom[b], bottom[a])):
            wall = boundary_face(table[str(("rear", *face))], 0)
            blocks[plug].append((*wall, None, None))
        for end, (face, edges, _) in (("upper", upper), ("lower", lower)):
            u, v = face[:2] if end == "upper" else face[1:]
            centre = ("disk", end, cuff)
            cap = [centre, u, v]
            keys = {
                frozenset((u, v)): edges[frozenset((u, v))],
                frozenset((centre, u)): (centre, u),
                frozenset((centre, v)): (centre, v),
            }
            for block in (end, plug):
                protected = marked and end == "upper" and j % 6 == 1
                tip = (block, cuff) if protected else None
                blocks[block].append((cap, keys, None, ("cap", end, j), tip))
    witnesses = defaultdict(list)
    for block, faces in blocks.items():
        sides = defaultdict(list)
        for f, key, old, mate, tip in faces:
            outer, ports, witness = cone_cell(tri, [*f, ("apex", block)], marked, tip)
            if witness:
                witnesses[tip[1]].append(witness)
            if old:
                join(outer, old)
            else:
                paired[mate].append(outer)
            for i in range(3):
                side = frozenset((f[(i + 1) % 3], f[(i + 2) % 3]))
                for triangle, port in ports[i].items():
                    sides[key[side], triangle].append(port)
        for ports in sides.values():
            assert len(ports) == 2
            join(*ports)
    for ports in paired.values():
        assert len(ports) == 2
        join(*ports)
    assert tri.isClosed() and tri.isValid() and tri.isOrientable() and tri.isSphere()
    return tri, table, top, pole, witnesses


def material_forest(n, height):
    tri, _, top, pole, _ = closed_star(n, height, False)
    assert tri.size() == 6 * n * height + 60 * n
    bank = [6 * i + 5 for i in range(n - 1)]
    spokes = [6 * i for i in range(n)]
    leaves = [6 * i + q for i in range(n) for q in (1, 2)]
    for j in [*bank, *spokes, *leaves]:
        name = str((top[j], top[(j + 1) % len(top)], pole[0], pole[1]))
        (tetra,) = (tet for tet in tri.tetrahedra() if tet.description() == name)
        edge = tetra.edge(0)
        assert edge.degree() == (2 * height + 6 if j % 6 == 0 else height + 6)
        assert tri.collapseEdge(edge)
    assert tri.isSphere() and tri.size() == (n + 1) * height + 36 * n + 6


def crush_private_caps(n, height, report=True):
    tri, table, top, pole, witnesses = closed_star(n, height, True)
    marked = set()
    for i in range(n):
        for j in range(6 * i + 1, 6 * i + 4):
            tet = table[str((top[j], top[j + 1], pole[0], pole[1]))]
            marked.add(tet.vertex(0).index())
        first, second = witnesses[i + 1]
        assert first[0].vertex(first[1]) == second[0].vertex(second[1])
        marked.add(first[0].vertex(first[1]).index())
    coords, survivors = [], {}
    for tetra in tri.tetrahedra():
        inside = [j for j in range(4) if tetra.vertex(j).index() in marked]
        vector = [0] * 7
        if len(inside) == 2:
            vector[4 + R.quadSeparating[inside[0]][inside[1]]] = 1
        else:
            survivors[tetra.index()] = len(survivors)
            if len(inside) == 1:
                vector[inside[0]] = 1
            elif len(inside) == 3:
                vector[next(j for j in range(4) if j not in inside)] = 1
        coords.extend(vector)
    surface = R.NormalSurface(tri, R.NormalCoords.Standard, coords)
    assert surface.embedded() and surface.eulerChar() == 2 * n
    assert len(surface.components()) == n
    crushed = surface.crush()
    parts = crushed.triangulateComponents()
    assert len(parts) == n + 1 and all(c.isSphere() for c in parts)
    assert crushed.size() == len(survivors)
    locations = set()
    private_vertices = set()
    path_edges = []
    for pairs in witnesses.values():
        ends = []
        edges = []
        for original, centre, tip in pairs:
            tet = crushed.tetrahedron(survivors[original.index()])
            e = tet.edge(R.Edge3.edgeNumber[centre][tip])
            edges.append(e.index())
            assert len(endpoints(e)) == 2
            locations.add(tet.component().index())
            ends.append(tet.vertex(centre).index())
            ends.append(tet.vertex(tip).index())
        assert ends[0] == ends[2] and len(set(ends)) == 3
        assert not (set(ends) & private_vertices)
        private_vertices.update(ends)
        path_edges.append((ends[0], *edges))
    assert len(locations) == 1
    main = crushed.component(locations.pop())
    assert main.size() == max(c.size() for c in parts)
    if report:
        print(
            f"{n} pierced caps, height {height}: {tri.size()} tetrahedra to {main.size()}"
        )
    def material(j):
        tetra = table[str((top[j], top[(j + 1) % len(top)], pole[0], pole[1]))]
        return crushed.tetrahedron(survivors[tetra.index()]).edge(0).index()

    spokes = [material(6 * k) for k in range(n)]
    bank = [material(6 * k + 5) for k in range(n)]
    pole_rows = []
    for i in range(height):
        row = table[str((top[0], top[1], pole[i], pole[i + 1]))]
        pole_rows.append(crushed.tetrahedron(survivors[row.index()]).edge(5).index())
    return crushed, path_edges, spokes, bank, pole_rows


def witness_link_distances(n, height):
    crushed, paths, spokes, _, _ = crush_private_caps(n, height, report=False)
    results = []
    for (centre, first, second), spoke in zip(paths, spokes, strict=True):
        cap = crushed.vertex(centre)
        link, inclusion = cap.buildLink(), cap.buildLinkInclusion()
        directions = {}
        for triangle in link.triangles():
            j = triangle.index()
            tet = crushed.tetrahedron(inclusion.tetImage(j))
            perm = inclusion.facePerm(j)
            for i in range(3):
                edge = tet.edge(R.Edge3.edgeNumber[perm[3]][perm[i]])
                if edge.index() in (first, second, spoke):
                    direction = triangle.vertex(i).index()
                    assert directions.setdefault(edge.index(), direction) == direction
        graph = defaultdict(set)
        for e in link.edges():
            x, y = (e.vertex(i).index() for i in range(2))
            graph[x].add(y)
            graph[y].add(x)
        pair = []
        for forbidden in (set(), {directions[spoke]}):
            distance = {directions[first]: 0}
            queue = deque(distance)
            while queue:
                x = queue.popleft()
                for y in graph[x] - forbidden - distance.keys():
                    distance[y] = distance[x] + 1
                    queue.append(y)
            pair.append(distance[directions[second]])
        results.append(tuple(pair))
    return results


if __name__ == "__main__":
    for k, h in ((3, 2), (4, 3), (6, 5)):
        material_forest(k, h)
        crush_private_caps(k, h)
    for h in (1, 2, 5, 12, 25):
        costs = witness_link_distances(3, h)
        assert all(through <= 6 and around >= h for through, around in costs)
        print(f"Height {h}, through-spoke permitted and forbidden: {costs}")
