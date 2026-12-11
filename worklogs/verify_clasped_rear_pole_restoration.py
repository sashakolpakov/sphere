"""Restore the true rear mount edge while keeping the two closed cuff readings."""

from collections import deque
from itertools import pairwise

from verify_detached_cuff_clasp import build
from verify_green_gap_limb_linking import (
    boundary_vertices,
    is_closed,
    linking_cochain,
    signed_edge,
)
from verify_sparse_rear_hub_reset import R, contract, path_pillow


def ordered_walk(edges):
    out = []
    for i, edge in enumerate(edges):
        before = edges[i - 1]
        (at,) = {before.vertex(j).index() for j in (0, 1)} & {
            edge.vertex(j).index() for j in (0, 1)
        }
        out.append((edge.index(), 1 if edge.vertex(0).index() == at else -1))
    return out


def directions(mesh, pole, exclude, green_walk):
    vertices = boundary_vertices(mesh, green_walk)
    (passage,) = [i for i, (u, v) in enumerate(vertices) if u == pole]
    old = [green_walk[(passage + i) % len(green_walk)][0] for i in (-1, 0)]
    vertex = mesh.vertex(pole)
    link = vertex.buildLink()
    inc = vertex.buildLinkInclusion()
    adj, dmap, physical, faces = {}, {}, {}, {}
    for triangle in link.triangles():
        tet = mesh.tetrahedron(inc.tetImage(triangle.index()))
        p = inc.facetPerm(triangle.index())
        for i in range(3):
            here = triangle.vertex(i).index()
            dmap[tet.edge(R.Edge3.edgeNumber[p[3]][p[i]]).index()] = here
            physical[here] = tet.vertex(p[i]).index()
            for j in range(3):
                if j == i:
                    continue
                other = triangle.vertex(j).index()
                adj.setdefault(here, set()).add(other)
                faces[here, other] = tet.triangle(p[3 - i - j])
    start, goal = [dmap[i] for i in old]
    prev = {start: None}
    todo = deque([start])
    while goal not in prev:
        cur = todo.popleft()
        for nxt in sorted(adj[cur]):
            if nxt not in prev and physical[nxt] not in exclude:
                prev[nxt] = cur
                todo.append(nxt)
    chain = [goal]
    while chain[-1] != start:
        chain.append(prev[chain[-1]])
    chain.reverse()
    return (
        passage,
        [physical[k] for k in chain],
        [faces[a, b] for a, b in pairwise(chain)],
    )


def original_distance(mesh, rows, dormant, cuffs, z):
    excluded = {
        rows[f"{kind} {i}"] for i in dormant for kind in ("front", "rear", "mount")
    }
    f = mesh.tetrahedron(rows[f"front {min(dormant)}"]).vertex(0).index()
    front = {
        t.index()
        for t in mesh.tetrahedra()
        if any(t.vertex(k).index() in {f, z} for k in range(4))
    }
    stars = [
        {em.tetrahedron().index() for e in group for em in e.embeddings()}
        for group in cuffs
    ]

    def distance(banned):
        queue = deque(stars[0] - banned)
        ds = {i: 1 for i in queue}
        while queue:
            i = queue.popleft()
            if i in stars[1]:
                return ds[i]
            t = mesh.tetrahedron(i)
            for k in range(4):
                j = t.adjacentTetrahedron(k).index()
                if j not in ds and j not in banned:
                    ds[j] = ds[i] + 1
                    queue.append(j)
        raise ValueError("No corridor clear of the specified rows")

    return distance(excluded), distance(excluded | front)


def check(n, green, swap=False, *, return_chart=False):
    state = build(n, green, return_chart=True)
    dormant = set(range(n)) - {1, 2, 3, 4, 5, 6, green - 1, green}
    return restore_clasped_state(state, dormant, swap=swap, return_chart=return_chart)


def restore_clasped_state(
    state,
    dormant,
    *,
    watch=(),
    swap=True,
    return_chart=True,
    detach_mount=True,
    record_turn=None,
):
    """Restore the existing chart, transporting named rows and extra directed occurrences.

    With return_chart, return sphere, signed (red, green-zero, green-unit) walks,
    pole IDs and untouched row IDs. If watch is nonempty, append the relocated
    (tetrahedron,from,to) corner triples in their original order.
    """
    mesh, p, mount_edges, red, greens, cuffs, row_ids = state
    dormant = set(dormant)
    station = min(dormant)
    p = dict(p)
    watchers = []
    for j, (cell, a, b) in enumerate(watch):
        tet = mesh.tetrahedron(cell)
        p["watch", j] = tet.vertex(a).index()
        watchers.append(tet.edge(R.Edge3.edgeNumber[a][b]))
    rings = [red, *greens, *cuffs]
    sizes = [len(r) for r in rings]
    tracked = (
        [mesh.edge(i) for r in rings for i, _ in r]
        + watchers
        + [mesh.edge(i) for i in mount_edges]
    )
    rows = {name: mesh.tetrahedron(i) for name, i in row_ids.items()}
    choices = [("b", "m"), ("k", "w" if swap else "m"), ("a", "m" if swap else "w")]

    def endpoints(edge):
        return {edge.vertex(i).index() for i in (0, 1)}

    for x, y in choices:
        candidates = [
            e
            for e in mesh.edges()
            if endpoints(e) == {p[x], p[y]} and mesh.hasCollapseEdge(e)
        ]
        (axis,) = candidates
        removed = {em.tetrahedron().index() for em in axis.embeddings()}
        saved = {
            v: (t, k)
            for t in mesh.tetrahedra()
            if t.index() not in removed
            for k in range(4)
            if (v := t.vertex(k).index()) in p.values()
        }
        assert axis not in tracked
        tracked, rows = contract(mesh, axis, tracked, rows)
        p = {name: saved[v][0].vertex(saved[v][1]).index() for name, v in p.items()}
    assert tracked[-1] == tracked[-2]
    (rear,) = [e for e in mesh.edges() if endpoints(e) == {p["w"], p["m"]}]
    assert rear == tracked[-1]
    raw = []
    i = 0
    for size in sizes:
        raw.append(tracked[i : i + size])
        i += size
    loops = [ordered_walk(group) for group in raw]

    def verify(traces, required):
        red_vertices = {a for a, b in boundary_vertices(mesh, traces[0])}
        co = linking_cochain(mesh, traces[0])
        values = []
        for arc in traces[1:3]:
            nodes = boundary_vertices(mesh, arc)
            used = {a for a, b in nodes}
            assert (
                is_closed(nodes)
                and len(used) == len(nodes)
                and red_vertices.isdisjoint(used)
            )
            assert used & {p["m"], p["w"]} == required
            values.append(int(sum(s * co.get(e, 0) for e, s in arc)))
        assert abs(values[1] - values[0]) == 1
        return values

    pair = verify(loops, {p["m"], p["w"]})
    names = {k: t.index() for k, t in rows.items()}
    watched = []
    for j, e in enumerate(tracked[sum(sizes) : -2]):
        emb = e.embedding(0)
        d = emb.vertices()
        reverse = e.vertex(0).index() != p["watch", j]
        watched.append((emb.tetrahedron(), d[int(reverse)], d[int(not reverse)]))
    if not detach_mount:
        assert return_chart and mesh.isSphere()
        for family in ("front", "rear", "mount"):
            assert len({rows[f"{family} {i}"].edge(0).index() for i in dormant}) == 1
        assert all(
            rows[f"front {i}"].adjacentTetrahedron(0) == rows[f"rear {i}"]
            for i in dormant
        )
        out = mesh, loops[:3], {k: v for k, v in p.items() if isinstance(k, str)}, names
        if watched:
            return *out, [(t.index(), a, b) for t, a, b in watched]
        return out
    if not return_chart:
        ds = original_distance(mesh, names, dormant, raw[-2:], p["z"])
        _, hpath, _ = directions(mesh, p["w"], {p["m"], p["z"]}, loops[1])
    at, path, faces = directions(mesh, p["m"], {p["w"], p["z"]}, loops[1])
    other_at, other_path, other_faces = directions(
        mesh, p["m"], {p["w"], p["z"]}, loops[2]
    )
    assert path == other_path and faces == other_faces
    assert all(a != b for a, b in pairwise(path))
    before = mesh.size()
    hold = []
    for line in loops[:3]:
        walk = []
        for eid, s in line:
            emb = mesh.edge(eid).embedding(0)
            q = emb.vertices()
            walk.append((emb.tetrahedron(), q[int(s < 0)], q[int(s > 0)]))
        hold.append(walk)
    if record_turn is not None:
        record_turn(len(faces))
    old_mount = (rear.embedding(0).tetrahedron(), rear.embedding(0).edge())
    replacement = path_pillow(mesh, p["m"], path, faces)
    assert mesh.size() == before + 2 * (len(path) - 1)

    after = [[signed_edge(*r) for r in line] for line in hold]
    fresh = next(iter(endpoints(replacement[0]) & endpoints(replacement[1])))
    assert fresh not in {p["w"], p["m"]}
    for which, k in ((1, at), (2, other_at)):
        arc = after[which]
        edge1, edge2 = replacement
        vv = boundary_vertices(mesh, arc)
        prev = (k - 1) % len(arc)
        arc[prev] = (edge1.index(), 1 if edge1.vertex(0).index() == vv[prev][0] else -1)
        arc[k] = (edge2.index(), 1 if edge2.vertex(0).index() == fresh else -1)
    # Vertex IDs may change under the cut. Restore original pole labels using the
    # untouched rear and mount charts at a slot well away from their private turn.
    p["w"] = rows[f"rear {station}"].vertex(1).index()
    p["z"] = rows[f"rear {station}"].vertex(0).index()
    p["m"] = rows[f"mount {station}"].vertex(0).index()
    assert verify(after, {p["w"]}) == pair
    rear = old_mount[0].edge(old_mount[1])
    assert {e.index() for e in mesh.edges() if endpoints(e) == {p["m"], p["w"]}} == {
        rear.index()
    }
    front, rear, mount = [
        {rows[f"{kind} {i}"].edge(0).index() for i in dormant}
        for kind in ("front", "rear", "mount")
    ]
    assert len(front) == len(rear) == len(mount) == 1
    for i in dormant:
        assert rows[f"front {i}"].adjacentTetrahedron(0) == rows[f"rear {i}"]
    assert mesh.isSphere()
    if return_chart:
        out = (
            mesh,
            after,
            {k: v for k, v in p.items() if isinstance(k, str)},
            {name: t.index() for name, t in rows.items()},
        )
        if watched:
            return *out, [(t.index(), a, b) for t, a, b in watched]
        return out
    return ds, len(hpath) - 1, len(path) - 1, tuple(pair)


if __name__ == "__main__":
    for n, g in ((24, 12), (40, 27), (64, 32), (128, 64)):
        for switch in (False, True):
            print(n, g, switch, check(n, g, switch), flush=True)
