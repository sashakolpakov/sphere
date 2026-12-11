"""Bypass the full owner disk, crush its inner copy and trace the original support edges."""

from collections import defaultdict, deque
from itertools import combinations, pairwise

from verify_active_released_loop_caps import filled
from verify_folded_forest_contractions import refine
from verify_local_meridian_fan_edits import R


def petals(tri, faces):
    """Cone both sides of each of two lenses on a folded parameter disk."""
    incidences, boundary, old, neighbours = (
        defaultdict(list),
        set(),
        {},
        defaultdict(list),
    )
    for face in faces:
        f = tri.triangle(face)
        old[face] = [(e.tetrahedron(), e.vertices()) for e in f.embeddings()]
        assert len(old[face]) == 2
        for j in range(3):
            edge = f.edge(j).index()
            p = f.edgeMapping(j)
            sign = 1 if p[0] == (j + 1) % 3 else -1
            incidences[edge].append((face, j, p[0], p[1], sign))
    for e, pair in incidences.items():
        if len(pair) == 1:
            boundary.add(e)
        else:
            (f, _, _, _, s), (g, _, _, _, t) = pair
            neighbours[f].append((g, -s * t))
            neighbours[g].append((f, -s * t))
    assert len(boundary) == 2
    signs = {faces[0]: 1}
    todo = list(signs)
    while todo:
        f = todo.pop()
        for g, p in neighbours[f]:
            expected = signs[f] * p
            if g not in signs:
                signs[g] = expected
                todo.append(g)
            assert signs[g] == expected
    assert len(signs) == len(faces)
    attaches = {}
    for f in faces:
        for t, p in old[f]:
            s = t.orientation() * p.sign() * signs[f]
            attaches[t.index(), p[3]] = (f, s)
        t, p = old[f][0]
        t.unjoin(p[3])
    cells = {}
    for s in (-1, 1):
        for l in (0, s):
            for f in faces:
                cells[s, l, f] = tri.newTetrahedron()
    for pair in incidences.values():
        for s in (-1, 1):
            joins = (
                [(s, s, pair[0], 0, pair[0])]
                if len(pair) == 1
                else [(s, l, pair[0], l, pair[1]) for l in (0, s)]
            )
            for side, l, first, u, second in joins:
                f, i, a, b, _ = first
                g, j, c, d, _ = second
                p = [None] * 4
                p[3] = 3
                p[i] = j
                p[a] = c
                p[b] = d
                cells[side, l, f].join(i, cells[side, u, g], R.Perm4(*p))
    for f in faces:
        cells[-1, 0, f].join(3, cells[1, 0, f], R.Perm4())
        for t, p in old[f]:
            _, s = attaches[t.index(), p[3]]
            cells[s, s, f].join(3, t, p)
    assert tri.isValid() and tri.isSphere()
    return cells, attaches


def angular_corridor(edge, start, finish, avoid_face):
    """Go round the boundary edge on the outside of the full disk."""
    adj = defaultdict(list)
    for em in edge.embeddings():
        t = em.tetrahedron()
        for k in (2, 3):
            i = em.vertices()[k]
            f = t.triangle(i).index()
            if f != avoid_face:
                adj[t.index()].append((t.adjacentTetrahedron(i).index(), f))
    previous = {start: None}
    queue = deque([start])
    while queue:
        v = queue.popleft()
        if v == finish:
            break
        for w, f in adj[v]:
            if w not in previous:
                queue.append(w)
                previous[w] = v, f
    assert finish in previous
    tets, faces = [finish], []
    while previous[tets[-1]] is not None:
        t, f = previous[tets[-1]]
        tets.append(t)
        faces.append(f)
    return tets[::-1], faces[::-1]


def rear_angular_pillow(tri, edge, owner, chamber_path, crossed):
    """Add a private path outside the owner flank, leaving every old row intact."""
    tabs = {}
    for j, t in enumerate(chamber_path[1:-1]):
        tet = tri.tetrahedron(t)
        (emb,) = (em for em in edge.embeddings() if em.tetrahedron() == tet)
        ep = emb.vertices()
        i, k = ep[0], ep[1]
        if tet.vertex(i).index() != owner:
            i, k = k, i
        assert tet.vertex(i).index() == owner
        (first,) = (
            a for a in (ep[2], ep[3]) if tet.triangle(a).index() == crossed[j + 1]
        )
        (last,) = (a for a in (ep[2], ep[3]) if tet.triangle(a).index() == crossed[j])
        perm = R.Perm4(i, first, last, k)
        mate, glue = tet.adjacentTetrahedron(k).index(), tet.adjacentGluing(k)
        tabs[t, k] = perm, (mate, glue[k]), glue
    keys = list(tabs)
    for t, k in keys:
        if tri.tetrahedron(t).adjacentTetrahedron(k) is not None:
            tri.tetrahedron(t).unjoin(k)
    inside = {key: tri.newTetrahedron() for key in keys}
    outside = {key: tri.newTetrahedron() for key in keys}
    for table in (inside, outside):
        for x, y in pairwise(keys):
            table[x].join(1, table[y], R.Perm4(1, 2))
    for key in keys:
        inside[key].join(0, outside[key], R.Perm4())
    for key, k in ((keys[0], 2), (keys[-1], 1)):
        inside[key].join(k, outside[key], R.Perm4())
    for key in keys:
        t, k = key
        perm, mate, glue = tabs[key]
        inside[key].join(3, tri.tetrahedron(t), perm)
        if mate not in tabs:
            outside[key].join(3, tri.tetrahedron(mate[0]), glue * perm)
        elif key < mate:
            outside[key].join(3, outside[mate], tabs[mate][0].inverse() * glue * perm)
    assert tri.isValid() and tri.isSphere()
    tip = inside[keys[0]].vertex(3)
    assert all(
        t.vertex(3) == tip for t in list(inside.values()) + list(outside.values())
    )
    return tip.index()


def mark_tuple_path(tri, raw_path, face_cuts, tet_cuts):
    records = []
    target, _, _ = refine(tri, set(), set(), face_cuts, tet_cuts, records=records)
    vertices, face_image, edge_image, pristine = {}, {}, {}, {}
    for old, new, cell in records:
        if cell == (0, 1, 2, 3):
            pristine[old.index()] = new.index()
        for i, a in enumerate(cell):
            v = (
                ("v", old.vertex(a).index())
                if a < 4
                else ("t", old.index())
                if a == 4
                else ("f", old.triangle(a - 5).index())
            )
            at = new.vertex(i).index()
            assert vertices.setdefault(v, at) == at
        for i, j in combinations(range(4), 2):
            a, b = cell[i], cell[j]
            if max(a, b) < 4:
                e = old.edge(R.Edge3.edgeNumber[a][b]).index()
                d = new.edge(R.Edge3.edgeNumber[i][j]).index()
                assert edge_image.setdefault(e, d) == d
        for omit in range(4):
            ids = set(cell[:omit] + cell[omit + 1 :])
            if ids <= {0, 1, 2, 3}:
                (i,) = {0, 1, 2, 3} - ids
                f = old.triangle(i).index()
                d = new.triangle(omit).index()
                assert face_image.setdefault(f, d) == d
    path = [vertices[v] for v in raw_path]
    assert len(path) == len(set(path))
    by_ends = defaultdict(list)
    for e in target.edges():
        by_ends[frozenset(e.vertex(k).index() for k in range(2))].append(e.index())
    edges = []
    for a, b in pairwise(path):
        (e,) = by_ends[frozenset((a, b))]
        edges.append(e)
    return target, edges, face_image, edge_image, pristine


def disk_crush(tri, faces, watched):
    """The normal boundary of the specified disk, allowing other loops at its vertices."""
    selected_vertices = set()
    selected_edges = set()
    for f in faces:
        tri2 = tri.triangle(f)
        selected_vertices.update(tri2.vertex(j).index() for j in range(3))
        selected_edges.update(tri2.edge(j).index() for j in range(3))
    coords = []
    survivors = {}
    for tet in tri.tetrahedra():
        nodes = {j for j in range(4) if tet.vertex(j).index() in selected_vertices}
        adj = {j: set() for j in nodes}
        for i, j in combinations(nodes, 2):
            if tet.edge(R.Edge3.edgeNumber[i][j]).index() in selected_edges:
                adj[i].add(j)
                adj[j].add(i)
        v = [0] * 7
        while nodes:
            x = nodes.pop()
            part = {x}
            q = [x]
            while q:
                y = q.pop()
                for z in adj[y] & nodes:
                    nodes.remove(z)
                    part.add(z)
                    q.append(z)
            assert all(b in adj[a] for a, b in combinations(part, 2))
            if len(part) == 1:
                v[x] += 1
            elif len(part) == 2:
                a, b = part
                v[4 + R.quadSeparating[a][b]] += 1
            else:
                (omit,) = set(range(4)) - part
                assert tet.triangle(omit).index() in faces
                v[omit] += 1
        coords.extend(v)
        if sum(v[4:]) == 0:
            survivors[tet.index()] = len(survivors)
    surface = R.NormalSurface(tri, R.NormalCoords.Standard, coords)
    assert (
        surface.embedded()
        and surface.eulerChar() == 2
        and len(surface.components()) == 1
    )
    crushed = surface.crush()
    assert crushed.isValid() and all(
        c.isSphere() for c in crushed.triangulateComponents()
    )
    images = []
    for e in watched:
        out = {
            crushed.tetrahedron(survivors[p.tetrahedron().index()])
            .edge(p.edge())
            .index()
            for p in tri.edge(e).embeddings()
            if p.tetrahedron().index() in survivors
        }
        assert len(out) == 1, (e, out)
        images.append(out.pop())
    return crushed, images, survivors


def bypass(
    tri, disk, fixed, arms, exit_index=None, *, rear_pillow=True, pole_passage=False
):
    """Return the sphere table, restored edge, private path and surviving old rows."""
    old_size = tri.size()
    cell = tri.tetrahedron(fixed[0])
    c, l, r, z = fixed[1:]
    face_list = [tri.tetrahedron(t).triangle(i).index() for t, i in disk]
    fixed_face = cell.triangle(c).index()
    # The two true old Z--t edges belong to the parameter boundary of the full disk.
    support = [cell.edge(R.Edge3.edgeNumber[z][i]).index() for i in (l, r)]
    value = [edge.degree() for edge in (tri.edge(e) for e in support)]
    if exit_index is None:
        exit_index = value.index(min(value))
    original_rows = []
    for e in support:
        for p in tri.edge(e).embeddings():
            tet = p.tetrahedron()
            if len({tet.vertex(i).index() for i in range(4)}) == 4:
                original_rows.append(
                    (
                        tet.index(),
                        p.edge(),
                        [
                            (i, tet.triangle(i).index())
                            for i in (p.vertices()[2], p.vertices()[3])
                        ],
                    )
                )
    cells, attaches = petals(tri, face_list + [fixed_face])
    support = [cell.edge(R.Edge3.edgeNumber[z][i]).index() for i in (l, r)]
    central = [cells[-1, 0, f].triangle(3).index() for f in face_list]
    avoid = cells[-1, 0, fixed_face].triangle(3).index()
    exits = []
    face_cuts = set()
    tet_cuts = set()
    for tin, centre, tip in arms:
        old = tri.tetrahedron(tin)
        end = old.vertex(tip).index()
        start = old.vertex(centre).index()
        candidates = {
            (j, k): data
            for (j, k), data in attaches.items()
            if start
            in {tri.tetrahedron(j).vertex(x).index() for x in range(4) if x != k}
        }
        step = {tin: None}
        queue = deque([tin])
        while queue:
            j = queue.popleft()
            t = tri.tetrahedron(j)
            ports = [k for k in range(4) if (j, k) in candidates]
            if ports:
                k = ports[0]
                break
            for k in range(4):
                if (j, k) in attaches or start not in {
                    t.vertex(x).index() for x in range(4) if x != k
                }:
                    continue
                follow = t.adjacentTetrahedron(k).index()
                if follow not in step:
                    step[follow] = j, t.triangle(k).index()
                    queue.append(follow)
        else:
            raise AssertionError("The tip is outside the original cap-side collar")
        f, s = candidates[j, k]
        coat = cells[s, s, f]
        path = [
            ("v", coat.vertex(3).index()),
            ("t", coat.index()),
            ("f", tri.tetrahedron(j).triangle(k).index()),
            ("t", j),
        ]
        while step[j] is not None:
            j, crossing = step[j]
            path.extend((("f", crossing), ("t", j)))
        path.append(("v", end))
        path.reverse()
        exits.append((s, path))
        tet_cuts.update(key for kind, key in path if kind == "t")
        face_cuts.update(key for kind, key in path if kind == "f")
    exits.sort()
    assert [s for s, _ in exits] == [-1, 1]
    chord_tets, chord_faces = angular_corridor(
        tri.edge(support[exit_index]),
        cells[-1, 0, fixed_face].index(),
        cells[1, 0, fixed_face].index(),
        avoid,
    )

    if pole_passage:
        raw = exits[0][1] + [("v", cell.vertex(z).index())] + exits[1][1][::-1]
    elif rear_pillow:
        # Store the physical labels at the old two support edges before the new pillow
        # changes native simplex indices. Every original edge/tetrahedron remains present.
        def native_marks():
            ring = [cell.edge(R.Edge3.edgeNumber[z][i]).index() for i in (l, r)]
            faces = [cells[-1, 0, f].triangle(3).index() for f in face_list]
            return ring, faces, cells[-1, 0, fixed_face].triangle(3).index()

        old_vertices = {}
        old_faces = {}
        for tet in tri.tetrahedra():
            for i in range(4):
                old_vertices.setdefault(tet.vertex(i).index(), (tet.index(), i))
                old_faces.setdefault(tet.triangle(i).index(), (tet.index(), i))
        tip = rear_angular_pillow(
            tri,
            tri.edge(support[exit_index]),
            cell.vertex(l).index(),
            chord_tets,
            chord_faces,
        )
        support, central, avoid = native_marks()

        def translate(mark):
            kind, key = mark
            if kind == "v":
                t, i = old_vertices[key]
                return kind, tri.tetrahedron(t).vertex(i).index()
            if kind == "f":
                t, i = old_faces[key]
                return kind, tri.tetrahedron(t).triangle(i).index()
            return mark

        face_cuts = {translate(("f", f))[1] for f in face_cuts}
        raw = (
            [translate(x) for x in exits[0][1]]
            + [("v", tip)]
            + [translate(x) for x in exits[1][1][::-1]]
        )
    else:
        tet_cuts.update(chord_tets)
        face_cuts.update(chord_faces)
        bridge = []
        for j, chamber in enumerate(chord_tets):
            bridge.append(("t", chamber))
            if j < len(chord_faces):
                bridge.append(("f", chord_faces[j]))
        raw = exits[0][1] + bridge + exits[1][1][::-1]
    tri, marked, face_map, edge_map, pristine = mark_tuple_path(
        tri, raw, face_cuts, tet_cuts
    )
    assert avoid in face_map
    crushed, images, surviving = disk_crush(
        tri, {face_map[f] for f in central}, [edge_map[e] for e in support] + marked
    )
    assert images[0] == images[1]
    unified = crushed.edge(images[0])
    protected = [crushed.edge(e) for e in images[2:]]
    vertices = [{e.vertex(j).index() for j in range(2)} for e in protected]
    assert all(len(v) == 2 for v in vertices)
    assert all(len(a & b) == 1 for a, b in pairwise(vertices))
    assert len(set.union(*vertices)) == len(vertices) + 1
    common = set.union(*vertices) & {unified.vertex(j).index() for j in range(2)}
    assert len(common) == int(pole_passage)
    assert all(e.component().index() == unified.component().index() for e in protected)
    largest = max(c.size() for c in crushed.triangulateComponents())
    assert unified.component().size() == largest
    kept = {
        i: surviving[j] for i, j in pristine.items() if i < old_size and j in surviving
    }
    sheet_images = {}
    for t, slot, sheets in original_rows:
        if t not in kept and not rear_pillow:
            assert t in tet_cuts
            continue
        row = crushed.tetrahedron(kept[t])
        assert row.edge(slot) == unified
        for i, old_face in sheets:
            new_face = row.triangle(i).index()
            assert sheet_images.setdefault(old_face, new_face) == new_face
    return crushed, unified, images[2:], kept


def check(height, depth):
    tri, disk, fixed, arms = filled(height, depth)
    old_size = tri.size()
    _crushed, unified, path, kept = bypass(tri, disk, fixed, arms)
    print(
        f"height {height}, rear {depth}, original {old_size}, "
        f"main sphere {unified.component().size()}, {len(kept)} original cells "
        f"survive, {len(path)} private detour edges"
    )


if __name__ == "__main__":
    for h, d in ((1, 0), (2, 5), (3, 20), (5, 50)):
        check(h, d)
