"""Send the actual exterior crossing through a tagged closed fold at its two face ports."""

from collections import defaultdict, deque
from itertools import combinations, pairwise

from verify_closed_double_sided_meridian_exchange import (
    cap_exterior,
    old_chart,
    refill_closed,
)
from verify_folded_rear_meridian_seam import fixture
from verify_local_meridian_fan_edits import R, join
from verify_short_middle_meridian_pillow import short_middle
from verify_sparse_rear_hub_reset import contract, path_pillow


def open_ports(old, faces):
    """Star two triangular ports, each incident chamber having at most one of them."""
    mesh = R.Triangulation3()
    vertices, edges, port_vertices, boundary = {}, {}, {}, {}
    for t in old.tetrahedra():
        chosen = [k for k in range(4) if t.triangle(k).index() in faces]
        if chosen:
            (k,) = chosen
            cells = [
                (k, 4, a, b)
                for a, b in combinations([i for i in range(4) if i != k], 2)
            ]
        else:
            cells = [(0, 1, 2, 3)]
        sides = {}
        for cell in cells:
            new = mesh.newTetrahedron()
            new.setDescription(t.description())
            for i, j in enumerate(cell):
                if j == 4:
                    port_vertices[t.triangle(k).index()] = new, i
                else:
                    vertices[t.vertex(j).index()] = new, i
            for i, j in combinations(range(4), 2):
                u, v = cell[i], cell[j]
                if max(u, v) < 4:
                    edges[t.edge(R.Edge3.edgeNumber[u][v]).index()] = new, i, j
            for i in range(4):
                key = frozenset(cell[:i] + cell[i + 1 :])
                if key in sides:
                    join(sides.pop(key), (new, cell, i))
                else:
                    sides[key] = new, cell, i
        for key, side in sides.items():
            (o,) = [i for i in range(4) if i not in key and (4 not in key or i == k)]
            boundary[t.index(), o, key] = side
    for (i, k, key), side in boundary.items():
        t = old.tetrahedron(i)
        p = t.adjacentGluing(k)
        j = t.adjacentTetrahedron(k).index()
        if (i, k) < (j, p[k]):
            mate = boundary[j, p[k], frozenset(p[v] if v < 4 else 4 for v in key)]
            nt, lab, omit = side
            converted = [p[u] if u < 4 else 4 for u in lab]
            join((nt, converted, omit), mate)
    assert mesh.isValid() and mesh.isSphere()
    return (
        mesh,
        {v: t.vertex(k).index() for v, (t, k) in vertices.items()},
        edges,
        {f: t.vertex(k).index() for f, (t, k) in port_vertices.items()},
    )


def pole_turn(mesh, pole, original_edges, forbidden):
    vertex = mesh.vertex(pole)
    link = vertex.buildLink()
    inclusion = vertex.buildLinkInclusion()
    loc, physical, adj, face_at = {}, {}, defaultdict(set), {}
    for triangle in link.triangles():
        t = mesh.tetrahedron(inclusion.tetImage(triangle.index()))
        p = inclusion.facetPerm(triangle.index())
        for i in range(3):
            u = triangle.vertex(i).index()
            loc[t.edge(R.Edge3.edgeNumber[p[i]][p[3]]).index()] = u
            physical[u] = t.vertex(p[i]).index()
            for j in range(i):
                v = triangle.vertex(j).index()
                adj[u].add(v)
                adj[v].add(u)
                face_at[frozenset((u, v))] = t.triangle(p[3 - i - j])
    start, goal = [loc[e.index()] for e in original_edges]
    prev = {start: None}
    queue = deque([start])
    while goal not in prev:
        here = queue.popleft()
        for v in sorted(adj[here]):
            if v not in prev and physical[v] not in forbidden:
                prev[v] = here
                queue.append(v)
    points = [goal]
    while points[-1] != start:
        points.append(prev[points[-1]])
    points.reverse()
    return [physical[v] for v in points], [
        face_at[frozenset(pair)] for pair in pairwise(points)
    ]


def transport(n, green, h=2, depth=0):
    hbody, old_edge = fixture(
        h, archive_depth=depth, mark_terminal_rim=True, rim_size=n, remote=green
    )
    bottom_tet = hbody.size() - 1
    middle = short_middle(hbody, old_edge, h + 1)
    tri, edge, X = cap_exterior(hbody, middle)
    before = tri.size()
    chart, positions = old_chart(edge, X)
    last = len(positions) - 1
    K = next(
        t
        for t in tri.tetrahedra()
        if t.index() in chart and {last - 1, last} <= set(chart[t.index()])
    )
    ids = chart[K.index()]
    # Store two exterior ports by their neighbours, as K itself will be subdivided.
    preserved = []
    for s in ("c", "d"):
        k = ids.index(s)
        preserved.append((K.adjacentTetrahedron(k), K.adjacentGluing(k)[k]))
    anchor = next(em for em in edge.embeddings() if em.tetrahedron() != K)
    bank = anchor.tetrahedron()
    u, v = anchor.vertices()[0], anchor.vertices()[1]
    xrow, xi = next(
        (t, j)
        for t in tri.tetrahedra()
        if t != K
        for j in range(4)
        if t.vertex(j).index() == X
    )
    assert tri.pachner(K)
    newcells = {t.index() for t in list(tri.tetrahedra())[-4:]}
    (b,) = [
        z.index()
        for z in tri.vertices()
        if {em.tetrahedron().index() for em in z.embeddings()} == newcells
    ]
    face_ids = [t.triangle(k).index() for t, k in preserved]
    mesh, vertices, edges, ports = open_ports(tri, face_ids)
    t1, a1, b1 = edges[bank.edge(R.Edge3.edgeNumber[u][v]).index()]
    cd = t1.edge(R.Edge3.edgeNumber[a1][b1])
    B, axis = vertices[b], vertices[xrow.vertex(xi).index()]
    positions = {i: ports[j] for i, j in enumerate(face_ids)}
    positions.update(
        {
            "b": B,
            "X": axis,
            "bottom": vertices[tri.tetrahedron(bottom_tet).vertex(3).index()],
        }
    )
    # The arbitrary tetrahedron anchors are taken outside the bank shell.
    star = {em.tetrahedron().index() for em in cd.embeddings()}
    for i in (0, 1):
        side_edges = [
            e
            for e in mesh.edges()
            if {e.vertex(k).index() for k in range(2)} == {B, positions[i]}
        ]
        assert len(side_edges) == 1
        assert all(
            em.tetrahedron().index() not in star for em in side_edges[0].embeddings()
        )
    sources = {
        v: (t.index(), k)
        for t in mesh.tetrahedra()
        if t.index() not in star
        for k in range(4)
        if (v := t.vertex(k).index()) in positions.values()
    }
    result, oldfx = refill_closed(mesh, cd, axis, h, B, return_mesh=True)
    by_old = {
        int(t.description().split()[1]): t
        for t in result.tetrahedra()
        if t.description().startswith("outside ")
    }
    p = {
        s: by_old[sources[v][0]].vertex(sources[v][1]).index()
        for s, v in positions.items()
    }

    def between(a, b):
        return [
            e for e in result.edges() if {e.vertex(j).index() for j in (0, 1)} == {a, b}
        ]

    arc = [between(p[i], p["b"])[0] for i in (0, 1)]
    (weld,) = [e for e in between(p["b"], p["X"]) if result.hasCollapseEdge(e)]
    degree = weld.degree()
    gone = {em.tetrahedron().index() for em in weld.embeddings()}
    save = {
        v: (t, k)
        for t in result.tetrahedra()
        if t.index() not in gone
        for k in range(4)
        if (v := t.vertex(k).index()) in p.values()
    }
    tracked = [*(result.edge(i) for i in oldfx), *arc]
    kept, _ = contract(result, weld, tracked, {})
    assert kept[0] == kept[1]
    x = save[p["X"]][0].vertex(save[p["X"]][1]).index()
    (F,) = {kept[0].vertex(k).index() for k in range(2)} - {x}
    tips = [save[p[i]][0].vertex(save[p[i]][1]).index() for i in (0, 1)]
    for e, i in zip(kept[2:], tips):
        assert {e.vertex(k).index() for k in range(2)} == {x, i}
    path, faces = pole_turn(result, x, kept[2:], {F})
    lower = save[p["bottom"]][0].vertex(save[p["bottom"]][1]).index()
    assert lower in path[1:-1]
    cheap, expensive = pole_turn(result, x, kept[2:], {F, lower})
    assert lower not in cheap
    assert path[0] == tips[0] and path[-1] == tips[1]
    assert len(set(path)) == len(path)
    axis_carrier = kept[0].embedding(0)
    tet = axis_carrier.tetrahedron()
    q = axis_carrier.vertices()
    pane = path_pillow(result, x, path, faces)
    assert result.isSphere()
    apex = tet.edge(R.Edge3.edgeNumber[q[0]][q[1]])
    assert len(between(apex.vertex(0).index(), apex.vertex(1).index())) == 1
    shared = {pane[0].vertex(k).index() for k in range(2)} & {
        pane[1].vertex(k).index() for k in range(2)
    }
    assert len(shared) == 1
    return degree, len(faces), len(expensive), result.size() - before


if __name__ == "__main__":
    for n, g, guarded in ((24, 12, 7), (40, 27, 17), (64, 32, 27), (128, 64, 59)):
        result = transport(n, g)
        assert result == (6, 5, guarded, 12), result
        print(n, g, result, flush=True)
