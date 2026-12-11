"""Install a unit clasp in the actual detached sparse chart, relative to its front."""

from collections import defaultdict, deque
from itertools import combinations, count, pairwise

from verify_detached_cuff_corridor import detached_cuff_corridor, next_detached_lookup
from verify_green_gap_limb_linking import (
    boundary_vertices,
    is_closed,
    linking_cochain,
    signed_edge,
)
from verify_local_meridian_fan_edits import R, join


def edge_split(simplices, u, v, midpoint):
    result = []
    for simplex in simplices:
        if u in simplex and v in simplex:
            for endpoint in (u, v):
                result.append(tuple(midpoint if x == endpoint else x for x in simplex))
        else:
            result.append(simplex)
    return result


def walk(triangles, start, end, avoid=()):
    graph = defaultdict(set)
    for triangle in triangles:
        for u, v in combinations(triangle, 2):
            graph[u].add(v)
            graph[v].add(u)
    previous = {start: None}
    todo = deque([start])
    while end not in previous:
        u = todo.popleft()
        for v in sorted(graph[u] - set(avoid) - previous.keys()):
            previous[v] = u
            todo.append(v)
    result = [end]
    while result[-1] != start:
        result.append(previous[result[-1]])
    return result[::-1]


def chamber(surface, ends, fresh, terminal=False):
    """A relative collar and cone with two disjoint passages or a meridian switch."""
    outer = [face for patch in surface for face in patch]
    inner = {v: next(fresh) for v in sorted(set().union(*outer))}
    apex = next(fresh)
    cells = []
    for face in outer:
        i, j, k = sorted(face)
        cells.extend(
            [
                (i, j, k, inner[k]),
                (i, j, inner[j], inner[k]),
                (i, inner[i], inner[j], inner[k]),
                (inner[i], inner[j], inner[k], apex),
            ]
        )
    (a, b), (c, d) = ends
    if not terminal:
        second = walk(outer, b, d, (a, c))
        paths = ([a, inner[a], apex, inner[c], c], [b, *(inner[v] for v in second), d])
        return cells, paths

    # a,b are ports in a triangle with red endpoint c.  Isolate c from d
    # on the inner sphere without subdividing their original material edge.
    midpoint = next(fresh)
    cells = edge_split(cells, inner[c], inner[d], midpoint)
    inside = edge_split(
        [tuple(inner[v] for v in face) for face in outer], inner[c], inner[d], midpoint
    )
    ring_edges = [
        tuple(v for v in face if v != inner[c]) for face in inside if inner[c] in face
    ]
    assert tuple(sorted((inner[a], inner[b]))) in {tuple(sorted(e)) for e in ring_edges}
    assert all(inner[d] not in e for e in ring_edges)
    long_way = walk(
        [e for e in ring_edges if set(e) != {inner[a], inner[b]}], inner[a], inner[b]
    )
    return cells, (
        [a, inner[a], inner[b], b],
        [a, *long_way, b],
        [c, inner[c], apex, inner[d], d],
    )


def clasp_detached_state(
    mesh, rows, cuffs, dormant, *, watch=(), centre=None, exclude=(), restore_ports=True
):
    """Insert a clasp into an existing connected detached sphere, carrying old marked edges.

    rows maps original names to tetrahedron indices; all extra nonmaterial named
    cells are protected. Each ordered watch is a (tetrahedron index, from, to)
    occurrence. Return (restoration state, transported watches, map of untouched
    source tetrahedra). The state begins with the new sphere and ends with the
    translated rows. Two selectable oriented green closures are its item 4.
    """
    from verify_detached_cuff_corridor import find_cuff_corridor

    dormant = set(dormant)
    keep = {
        i for k, i in rows.items() if not k.startswith(("front ", "rear ", "mount "))
    }
    data = find_cuff_corridor(mesh, rows, cuffs, dormant, exclude=keep | set(exclude))
    return build(
        None,
        None,
        return_chart=True,
        registered=(data, min(dormant), centre, watch, restore_ports),
    )


def build(n, green, *, return_chart=False, registered=None):
    if registered is None:
        mesh, corridor, folds, cuffs, positions, rows = detached_cuff_corridor(n, green)
        station, centre, incoming, restore_ports = 8, None, (), True
    else:
        (
            (mesh, corridor, folds, cuffs, positions, rows),
            station,
            centre,
            incoming,
            restore_ports,
        ) = registered
    result = R.Triangulation3()
    fresh = count(mesh.countVertices())
    if (n, green) == (24, 12):
        # Two independent stellar extensions, on opposite sides of the active slot.
        stars = []
        for extension_slot in (9, 17):
            row = mesh.tetrahedron(rows[f"front {extension_slot}"])
            edge = row.edge(R.Edge3.edgeNumber[2][3])
            star = {em.tetrahedron().index() for em in edge.embeddings()}
            assert len(star) == edge.degree() == 8 and not star.intersection(corridor)
            assert all(
                len({mesh.tetrahedron(i).vertex(j).index() for j in range(4)}) == 4
                for i in star
            )
            assert {
                rows[f"{kind} {extension_slot}"] for kind in ("front", "rear", "mount")
            } <= star
            stars.append(star)
        assert stars[0].isdisjoint(stars[1])
    directed = [
        boundary_vertices(mesh, cuff)[pos] for cuff, pos in zip(cuffs, positions)
    ]
    ports = {f: (next(fresh), next(fresh)) for f in folds}
    boundary = {}
    for f in folds:
        face = mesh.triangle(f)
        verts = [face.vertex(j).index() for j in range(3)]
        near = min(verts)
        if f == folds[-1]:
            near = next(v for v in directed[1] if v in verts)
            other = next(v for v in directed[1] if v != near)
            red = near, other
        u, v = sorted(set(verts) - {near})
        a, b = ports[f]
        boundary[f] = [(near, a, b), (u, a, b), (near, u, b), (u, v, a), (v, near, a)]

    outside = {
        t.index(): result.newTetrahedron()
        for t in mesh.tetrahedra()
        if t.index() not in corridor
    }
    regions, edge_tables, route_tables = {}, {}, []
    for index, cell_id in enumerate(corridor):
        t = mesh.tetrahedron(cell_id)
        corners = [t.vertex(j).index() for j in range(4)]
        assert len(set(corners)) == 4
        patches = [
            boundary.get(t.triangle(j).index(), [tuple(corners[:j] + corners[j + 1 :])])
            for j in range(4)
        ]
        ends = (
            directed[0] if index == 0 else ports[folds[index - 1]],
            red if index == len(folds) else ports[folds[index]],
        )
        cells, paths = chamber(patches, ends, fresh, index == len(folds))
        route_tables.append(paths)
        wall, edges = {}, {}
        for labels in cells:
            new = result.newTetrahedron()
            for i, j in combinations(range(4), 2):
                edges[labels[i], labels[j]] = new, i, j
                edges[labels[j], labels[i]] = new, j, i
            for j in range(4):
                key = frozenset(labels[:j] + labels[j + 1 :])
                slot = new, labels, j
                if key in wall:
                    join(slot, wall.pop(key))
                else:
                    wall[key] = slot
        edge_tables[cell_id] = edges
        for k, patch in enumerate(patches):
            regions[cell_id, k] = {frozenset(f): wall.pop(frozenset(f)) for f in patch}
        assert not wall

    for t in mesh.tetrahedra():
        i = t.index()
        for k in range(4):
            p = t.adjacentGluing(k)
            other, j = t.adjacentTetrahedron(k), p[k]
            h = other.index()
            if (i, k) > (h, j):
                continue
            if i in outside and h in outside:
                outside[i].join(k, outside[h], p)
                continue
            patches = []
            for te, idx, side in ((t, i, k), (other, h, j)):
                if idx in outside:
                    labels = [
                        te.vertex(l).index() if l != side else -1 for l in range(4)
                    ]
                    key = frozenset(x for x in labels if x >= 0)
                    patches.append({key: (outside[idx], labels, side)})
                else:
                    patches.append(regions[idx, side])
            left, right = patches
            assert left.keys() == right.keys()
            for key in left:
                join(left[key], right[key])

    assert (
        result.isValid()
        and result.isClosed()
        and result.isConnected()
        and result.isOrientable()
    )
    assert result.isSphere()
    # The actual dormant rows are outside; even their common faces and corner
    # permutations have the original gluings.
    for name, i in rows.items():
        if not name.startswith("front ") or i not in outside:
            continue
        t = mesh.tetrahedron(i)
        h = t.adjacentTetrahedron(0).index()
        if h in outside:
            assert outside[i].adjacentTetrahedron(0) == outside[h]
            assert outside[i].adjacentGluing(0) == t.adjacentGluing(0)

    def trace(cell_id, vertices):
        return [signed_edge(*edge_tables[cell_id][u, v]) for u, v in pairwise(vertices)]

    def transport(cuff):
        updated = []
        for edge, sign in cuff:
            emb = mesh.edge(edge).embedding(0)
            source = emb.tetrahedron()
            a, b = emb.vertices()[int(sign < 0)], emb.vertices()[int(sign > 0)]
            old = source.index()
            if old in outside:
                updated.append(signed_edge(outside[old], a, b))
            else:
                updated.extend(trace(old, [source.vertex(j).index() for j in (a, b)]))
        return updated

    def reverse(path):
        return [(i, -s) for i, s in reversed(path)]

    head, tail = [], []
    for i, (first, second) in zip(corridor[:-1], route_tables[:-1]):
        head.extend(trace(i, first))
        tail.extend(trace(i, second))
    first, second, red_arc = [trace(corridor[-1], path) for path in route_tables[-1]]
    if tuple(red) != directed[1]:
        red_arc = reverse(red_arc)
    red_pos, green_pos = positions[1], positions[0]
    red_cuff = transport(cuffs[1])
    red_cuff[red_pos : red_pos + 1] = red_arc
    red_vertices = boundary_vertices(result, red_cuff)
    assert is_closed(red_vertices) and len(red_vertices) == len(
        {u for u, v in red_vertices}
    )
    green_curves = []
    for cap in (first, second):
        curve = transport(cuffs[0])
        curve[green_pos : green_pos + 1] = [*head, *cap, *reverse(tail)]
        green_curves.append(curve)

    def readings(red_walk, green_walks):
        cochain = linking_cochain(result, red_walk)
        red_nodes = {u for u, v in boundary_vertices(result, red_walk)}
        values = []
        for curve in green_walks:
            vertices = boundary_vertices(result, curve)
            assert is_closed(vertices) and len(vertices) == len(
                {u for u, v in vertices}
            )
            assert not {u for u, v in vertices} & red_nodes
            values.append(int(sum(cochain.get(i, 0) * s for i, s in curve)))
        return tuple(values)

    def occurrences(curve):
        saved = []
        for i, s in curve:
            emb = result.edge(i).embedding(0)
            saved.append(
                (
                    emb.tetrahedron(),
                    emb.vertices()[int(s < 0)],
                    emb.vertices()[int(s > 0)],
                )
            )
        return saved

    values = readings(red_cuff, green_curves)
    assert abs(values[1] - values[0]) == 1, values
    if registered is None:
        assert values[0] == 0
    saved_red = occurrences(red_cuff)
    saved_green = [occurrences(c) for c in green_curves]
    old_size = result.size()
    surviving_rows = {
        name: outside[i].index() for name, i in rows.items() if i in outside
    }
    if return_chart:
        from verify_detached_cuff_corridor import rear_pillow_faces

        poles, old = {}, []
        if restore_ports:
            faces, wb, _ = rear_pillow_faces(mesh, rows, station=station, centre=centre)
            (gate,) = set(folds) & faces
            mount = mesh.tetrahedron(rows[f"mount {station}"])
            w, m = (mount.vertex(i).index() for i in (1, 0))
            (b,) = {mesh.edge(wb).vertex(i).index() for i in (0, 1)} - {w}
            old = [
                e.index()
                for e in mesh.edges()
                if {e.vertex(i).index() for i in (0, 1)} == {w, m}
            ]

            def vertex_image(label):
                for table in edge_tables.values():
                    for edge, (tet, a, _) in table.items():
                        if edge[0] == label:
                            return tet.vertex(a).index()
                raise ValueError("Missing corridor vertex")

            a, k = ports[gate]
            poles = {
                key: vertex_image(v)
                for key, v in {"w": w, "m": m, "b": b, "a": a, "k": k}.items()
            }
            poles["z"] = (
                result.tetrahedron(surviving_rows[f"rear {station}"]).vertex(0).index()
            )
        state = (
            result,
            poles,
            [e for e, _ in transport([(i, 1) for i in old])],
            red_cuff,
            green_curves,
            [transport(c) for c in cuffs],
            surviving_rows,
        )
        if registered is None:
            return state
        translated = []
        for i, a, k in incoming:
            ((eid, s),) = transport([signed_edge(mesh.tetrahedron(i), a, k)])
            e = result.edge(eid).embedding(0)
            translated.append(
                (
                    e.tetrahedron().index(),
                    e.vertices()[int(s < 0)],
                    e.vertices()[int(s > 0)],
                )
            )
        return state, translated, {i: t.index() for i, t in outside.items()}
    next_detached_lookup(result, n, green, surviving_rows)
    after_red = [signed_edge(*entry) for entry in saved_red]
    after_green = [[signed_edge(*entry) for entry in c] for c in saved_green]
    assert readings(after_red, after_green) == values
    return mesh.size(), old_size, result.size(), values


if __name__ == "__main__":
    for n, green in ((24, 12), (40, 27), (64, 32), (128, 64)):
        print(n, green, build(n, green), flush=True)
