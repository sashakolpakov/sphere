"""Check immediate digon refunds and the resulting repeated hub write.

The all-size argument is in refunded-digon-hub-mergers.md. This replay
checks physical directions, native readout, and a crossing/shared-class
history; its finite outputs are not a counting estimate.
"""

import regina
from collections import deque

import verify_polygonal_hub_write as h


def refunded_digon(tri, colours, rims, pole=3):
    assert len(colours) == len(rims) == 2
    end, middle = colours
    centre, = set(range(4)) - {pole, end, middle}
    left, right = (rim[0] for rim in rims)
    assert tri.tetrahedron(left).vertex(end) != tri.tetrahedron(right).vertex(end)
    old_size = tri.size()
    fresh = h.install(tri, colours, rims, pole=pole)
    assert len(fresh) == 4
    private = tri.tetrahedron(min(fresh)).vertex(centre)
    assert {e.tetrahedron().index() for e in private.embeddings()} == fresh
    edge = tri.tetrahedron(min(fresh)).edge(middle, centre)
    assert edge.degree() == 4
    assert {e.tetrahedron().index() for e in edge.embeddings()} == fresh
    assert tri.hasCollapseEdge(edge)
    assert tri.collapseEdge(edge)
    assert tri.size() == old_size
    # Only the freshly appended cells were removed; old corner handles survive.
    assert tri.tetrahedron(left).vertex(end) == tri.tetrahedron(right).vertex(end)
    assert tri.tetrahedron(left).edge(middle, end) == tri.tetrahedron(right).edge(middle, end)


def rooted_disk(colours, palette):
    """Return a balanced cap whose boundary root has graph radius two."""
    size = len(colours)
    if size == 2:
        from verify_polygonal_link_slits import disk
        return disk(colours, palette)
    labels = dict(enumerate(colours))
    triangles = []
    i = 1
    while i < size - 1:
        if colours[i + 1] == colours[0]:
            assert i + 2 < size
            if colours[i] != colours[i + 2]:
                triangles += [(0, i, i + 2), (i, i + 1, i + 2)]
            else:
                fresh = len(labels)
                labels[fresh], = set(palette) - {colours[0], colours[i]}
                boundary = (0, i, i + 1, i + 2)
                triangles += [(boundary[j], boundary[(j + 1) % 4], fresh)
                              for j in range(4)]
            i += 2
        else:
            triangles.append((0, i, i + 1))
            i += 1
    rim = {frozenset((i, (i + 1) % size)): ("rim", i) for i in range(size)}
    cells = []
    for triangle in triangles:
        assert {labels[v] for v in triangle} == set(palette)
        edges = []
        for j in range(3):
            a, b = triangle[j], triangle[(j + 1) % 3]
            key = frozenset((a, b))
            edges.append((rim.get(key, ("inside", min(a, b), max(a, b))),
                          labels[triangle[(j + 2) % 3]]))
        cells.append(edges)
    assert len(cells) <= 2 * size
    return cells


def install_rooted_cap(tri, colours, rims, pole):
    cells = rooted_disk(colours, [c for c in range(4) if c != pole])
    start = tri.size()
    cones = [[tri.newTetrahedron() for _ in cells] for _ in range(2)]
    identity = regina.Perm4()
    for t, _, c in rims:
        tri.tetrahedron(t).unjoin(c)
    for i in range(len(cells)):
        cones[0][i].join(pole, cones[1][i], identity)
    for side in range(2):
        pending = {}
        for i, edges in enumerate(cells):
            for edge, c in edges:
                if edge[0] == "rim":
                    old = rims[edge[1]]
                    assert old[2] == c
                    cones[side][i].join(c, tri.tetrahedron(old[side]), identity)
                elif edge in pending:
                    cones[side][i].join(c, cones[side][pending.pop(edge)], identity)
                else:
                    pending[edge] = i
        assert not pending
    return set(range(start, tri.size()))


def graph_distances(graph, starts, excluded):
    distance = {v: 0 for v in starts if v != excluded}
    queue = deque(distance)
    while queue:
        v = queue.popleft()
        for w, _ in graph[1][v]:
            if w != excluded and w not in distance:
                distance[w] = distance[v] + 1
                queue.append(w)
    return distance


def write(tri, chart, p, q, rooted=False):
    kv = chart[0, "V", "K"]
    report_name = tri.tetrahedron(kv).vertex(1).index()
    graph = h.link_graph(tri, h.star(tri, 3, kv))
    hub, = [site for site, (c, name) in graph[0].items()
            if c == 1 and name != report_name]
    ends = [h.germ(tri, chart[s, "V", "K"], 3, 0) for s in (p, q)]
    first = h.routes(graph, [ends[0], hub, ends[1]])[0]
    left, right = (rim[0] for rim in first[1])
    info, adjacency = h.link_graph(tri, h.star(tri, 1, left), pole=1)
    excluded = h.germ(tri, left, 1, 3)
    start, end = h.germ(tri, left, 1, 0), h.germ(tri, right, 1, 0)
    eta = h.shortest_mirror_route((info, adjacency), start, end, excluded)
    references = [(rim[0], info[site][0]) for site, rim in eta] + [(right, 0)]
    if rooted:
        old_distance = graph_distances((info, adjacency), [v for v, _ in eta] + [end], excluded)
        old_root_distance = graph_distances((info, adjacency), [start], excluded)
        old_flags = [(t, colour, h.germ(tri, t, 1, colour))
                     for t in h.star(tri, 1, left) for colour in (0, 2, 3)
                     if h.germ(tri, t, 1, colour) != excluded]

    refunded_digon(tri, *first)
    assert tri.isSphere()
    closed_route = [h.germ(tri, t, 1, colour) for t, colour in references]
    assert closed_route[0] == closed_route[-1]
    assert len(set(closed_route[:-1])) == len(closed_route) - 1
    current = h.link_graph(tri, h.star(tri, 1, left), pole=1)
    sides = []
    for (a, b), (_, old_rim) in zip(zip(closed_route, closed_route[1:]), eta):
        rim, = [r for target, r in current[1][a] if target == b
                and r[2] == old_rim[2] and set(r[:2]) == set(old_rim[:2])]
        sides.append(rim)
    colours = [current[0][v][0] for v in closed_route[:-1]]
    cap = (install_rooted_cap if rooted else h.install)(tri, colours, sides, pole=1)
    cap_size = len(cap)
    assert cap_size <= (4 if rooted else 2) * len(eta)
    assert tri.isSphere()

    graph = h.link_graph(tri, h.star(tri, 3, kv))
    report_name = tri.tetrahedron(kv).vertex(1).index()
    hubs = sorted(site for site, (colour, name) in graph[0].items()
                  if colour == 1 and name != report_name)
    assert len(hubs) == 2 and graph[0][hubs[0]][1] != graph[0][hubs[1]][1]
    station = h.germ(tri, chart[p, "V", "K"], 3, 0)
    final = h.routes(graph, [hubs[0], station, hubs[1]])[0]
    refunded_digon(tri, *final)
    assert tri.isSphere()
    if rooted:
        # The two selected old endpoint contacts are now one physical U-to-R edge.
        common = h.germ(tri, left, 1, 0)
        assert common == h.germ(tri, right, 1, 0)
        new_graph = h.link_graph(tri, h.star(tri, 1, left), pole=1)
        working_k, = [v for v, (c, name) in new_graph[0].items()
                      if c == 3 and name == tri.tetrahedron(kv).vertex(3).index()]
        new_distance = graph_distances(new_graph, [common], working_k)
        # Every surviving old occurrence lands on a side with the same bound.
        for t, colour, old_germ in old_flags:
            new_germ = h.germ(tri, t, 1, colour)
            assert new_distance[new_germ] <= old_distance[old_germ] + 2
            assert new_distance[new_germ] <= old_root_distance[old_germ]
        # The entire two-sided cap is within two edges of the common physical root.
        for t in cap:
            for colour in (0, 2, 3):
                assert new_distance[h.germ(tri, t, 1, colour)] <= 2
    return len(eta), cap_size


def verify(rooted=False):
    n = 12
    tri, chart = h.join_of_circles(n)
    initial = regina.Triangulation3(tri)
    groups = [{i} for i in range(n)]
    # Crossing initial pairs followed by joins into previously built classes.
    pairs = [(0, 6), (2, 9), (4, 11), (1, 7), (3, 10), (5, 8),
             (0, 2), (4, 1), (3, 5)]
    costs = []
    for p, q in pairs:
        before = tri.size()
        distance, cap_size = write(tri, chart, 2*p, 2*q, rooted=rooted)
        assert tri.size() == before + cap_size
        costs.append((distance, cap_size))
        left, = [block for block in groups if p in block]
        right, = [block for block in groups if q in block]
        assert left != right
        groups.remove(left)
        groups.remove(right)
        groups.append(left | right)
        names = [tri.tetrahedron(chart[2*s, "V", "K"]).vertex(0).index()
                 for s in range(n)]
        assert {frozenset(s for s in range(n) if names[s] == name)
                for name in set(names)} == {frozenset(block) for block in groups}
        kv = chart[0, "V", "K"]
        info, neighbours = h.link_graph(tri, h.star(tri, 3, kv))
        report_name = tri.tetrahedron(kv).vertex(1).index()
        hub, = [site for site, (colour, name) in info.items()
                if colour == 1 and name != report_name]
        spokes = {site for site, _ in neighbours[hub]}
        for block in groups:
            name = names[min(block)]
            representatives = {site for site, label in info.items() if label == (0, name)}
            assert len(representatives) == len(block)
            assert representatives <= spokes
        for (_, side, _), t in chart.items():
            if side == "V":
                for c in (0, 2, 3):
                    assert tri.tetrahedron(t).adjacentTetrahedron(c).index() == (
                        initial.tetrahedron(t).adjacentTetrahedron(c).index())
    print({"rooted_caps": rooted, "queries": len(pairs), "distance_and_cap_cells": costs,
           "initial_size": initial.size(), "final_size": tri.size(),
           "sphere": tri.isSphere(), "groups": sorted(map(sorted, groups))})


def verify_direct_identity():
    tri, chart = h.join_of_circles(12)
    pairs = [(0, 6), (2, 9), (4, 11), (1, 7), (3, 10), (5, 8),
             (0, 2), (4, 1), (3, 5)]
    for p, q in pairs:
        kv = chart[0, "V", "K"]
        report_name = tri.tetrahedron(kv).vertex(1).index()
        working = h.link_graph(tri, h.star(tri, 3, kv))
        hub, = [site for site, (c, name) in working[0].items()
                if c == 1 and name != report_name]
        ends = [h.germ(tri, chart[2*s, "V", "K"], 3, 0) for s in (p, q)]
        first = h.routes(working, [ends[0], hub, ends[1]])[0]
        left, right = (rim[0] for rim in first[1])
        mirror = h.link_graph(tri, h.star(tri, 1, left), pole=1)
        eta = h.shortest_mirror_route(mirror, h.germ(tri, left, 1, 0),
                                      h.germ(tri, right, 1, 0),
                                      h.germ(tri, left, 1, 3))
        direct = regina.Triangulation3(tri)
        colours = [mirror[0][v][0] for v, _ in eta]
        install_rooted_cap(direct, colours, [rim for _, rim in eta], pole=1)
        write(tri, chart, 2*p, 2*q, rooted=True)
        assert direct.size() == tri.size()
        for i in range(tri.size()):
            for face in range(4):
                a, b = tri.tetrahedron(i), direct.tetrahedron(i)
                assert a.adjacentTetrahedron(face).index() == b.adjacentTetrahedron(face).index()
                assert a.adjacentGluing(face) == b.adjacentGluing(face)
    print({"direct_identity_queries": len(pairs), "identical_indexed_face_tables": True,
           "final_size": tri.size()})


if __name__ == "__main__":
    import sys
    if "--direct-compare" in sys.argv:
        verify_direct_identity()
    else:
        verify(rooted="--rooted" in sys.argv)
