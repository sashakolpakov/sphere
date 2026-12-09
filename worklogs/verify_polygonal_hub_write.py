"""Check the three-stage hub restoration and read records in the untouched V-link."""

from collections import Counter, deque
from itertools import combinations, product

import regina

from verify_polygonal_link_slits import install, link_graph


def join_of_circles(n):
    tri = regina.Triangulation3()
    pending = {}
    chart = {}
    for j in range(2*n):
        a, b = j, (j+1) % (2*n)
        if a % 2:
            a, b = b, a
        for u, k in product(("U", "V"), ("K", "mirror")):
            labels = (a, u, b, k)
            tet = tri.newTetrahedron()
            chart[j, u, k] = tet.index()
            for c in range(4):
                facet = (c, labels[:c]+labels[c+1:])
                if facet in pending:
                    tet.join(c, pending.pop(facet), regina.Perm4())
                else:
                    pending[facet] = tet
    assert not pending and tri.isSphere()
    return tri, chart


def star(tri, pole, tet_index):
    vertex = tri.tetrahedron(tet_index).vertex(pole)
    return {emb.tetrahedron().index() for emb in vertex.embeddings()}


def germ(tri, tet, pole, c):
    return tri.tetrahedron(tet).edge(pole, c).index()


def routes(graph, vertices):
    info, adjacency = graph
    edges = [[rim for w, rim in adjacency[v] if w == u]
             for v, u in zip(vertices, vertices[1:])]
    assert all(edges)
    return [([info[v][0] for v in vertices[:-1]], list(rims)) for rims in product(*edges)]


def verify(n, p, q):
    initial, chart = join_of_circles(n)
    tri = regina.Triangulation3(initial)
    ku = chart[0, "U", "K"]
    kv = chart[0, "V", "K"]
    mu = chart[0, "U", "mirror"]
    kstar = star(tri, 3, kv)
    first = [germ(tri, chart[p, "U", "K"], 3, 0), germ(tri, ku, 3, 1),
             germ(tri, chart[q, "U", "K"], 3, 0)]
    route, = routes(link_graph(tri, kstar), first)
    fresh = install(tri, *route)
    assert len(fresh) == 4 and tri.isSphere()
    ustar = star(tri, 1, mu)
    mirror = germ(tri, mu, 1, 3)
    first_station = germ(tri, chart[p, "U", "mirror"], 1, 0)
    second_station = germ(tri, chart[q, "U", "mirror"], 1, 0)
    centre = germ(tri, min(fresh), 1, 2)
    cycle = [mirror, first_station, centre, second_station, mirror]
    route, = routes(link_graph(tri, ustar, pole=1), cycle)
    assert len(install(tri, *route, pole=1)) == 4 and tri.isSphere()
    working = star(tri, 3, kv)
    info, adjacency = link_graph(tri, working)
    hubs = sorted({germ(tri, chart[j, "U", "K"], 3, 1) for j in range(2*n)})
    assert len(hubs) == 2 and info[hubs[0]][1] != info[hubs[1]][1]
    z = germ(tri, chart[p, "V", "K"], 3, 0)
    assert z == germ(tri, chart[q, "V", "K"], 3, 0)
    choices = routes((info, adjacency), [hubs[0], z, hubs[1]])
    assert len(choices) == 4
    for route in choices:
        output = regina.Triangulation3(tri)
        assert len(install(output, *route)) == 4 and output.isSphere()
        assert output.size() == initial.size()+12
        report = star(output, 1, kv)
        assert report == {index for (_, u, _), index in chart.items() if u == "V"}
        names = [output.tetrahedron(chart[s, "V", "K"]).vertex(0).index()
                 for s in range(0, 2*n, 2)]
        assert names[p//2] == names[q//2] and len(set(names)) == n-1
        for t in report:
            for c in (0, 2, 3):
                assert output.tetrahedron(t).adjacentTetrahedron(c).index() == (
                    initial.tetrahedron(t).adjacentTetrahedron(c).index())
        _, edges = link_graph(output, star(output, 3, kv))
        stations = {germ(output, chart[s, "V", "K"], 3, 0)
                    for s in range(0, 2*n, 2) if s not in {p, q}}
        hub, = {germ(output, chart[s, "U", "K"], 3, 1) for s in range(2*n)}
        assert stations <= {v for v, _ in edges[hub]}
    return len(choices)


def shortest_mirror_route(graph, start, end, excluded):
    _, edges = graph
    before = {start: None}
    queue = deque([start])
    while end not in before:
        here = queue.popleft()
        for there, rim in edges[here]:
            if there != excluded and there not in before:
                before[there] = (here, rim)
                queue.append(there)
    result = []
    here = end
    while here != start:
        previous, rim = before[here]
        result.append((previous, rim))
        here = previous
    return list(reversed(result))


def write(tri, chart, p, q):
    """Price and perform one fully adaptive stage, preserving original tetrahedron IDs."""
    kv = chart[0, "V", "K"]
    report_name = tri.tetrahedron(kv).vertex(1).index()
    graph = link_graph(tri, star(tri, 3, kv))
    hub, = [site for site, (c, name) in graph[0].items()
            if c == 1 and name != report_name]
    ends = [germ(tri, chart[s, "V", "K"], 3, 0) for s in (p, q)]
    first = routes(graph, [ends[0], hub, ends[1]])[0]
    b, e = (rim[0] for rim in first[1])
    info, adj = link_graph(tri, star(tri, 1, b), pole=1)
    g = germ(tri, b, 1, 3)
    a, c = germ(tri, b, 1, 0), germ(tri, e, 1, 0)
    eta = shortest_mirror_route((info, adj), a, c, g)
    # Tetrahedron and corner indices survive Regina's global edge renumberings.
    references = [(rim[0], info[site][0]) for site, rim in eta] + [(e, 0)]
    fresh = install(tri, *first)
    assert tri.isSphere()
    old_route = [germ(tri, t, 1, colour) for t, colour in references]
    centre = germ(tri, min(fresh), 1, 2)
    mirror_graph = link_graph(tri, star(tri, 1, b), pole=1)
    # Keep the physical sides of eta when parallel edges join the same germs.
    sides = []
    for (v, u), (_, old_rim) in zip(zip(old_route, old_route[1:]), eta):
        rim, = [r for target, r in mirror_graph[1][v] if target == u
                and r[2] == old_rim[2] and set(r[:2]) == set(old_rim[:2])]
        sides.append(rim)
    tips = routes(mirror_graph, [old_route[-1], centre, old_route[0]])[0][1]
    colours = [mirror_graph[0][v][0] for v in old_route + [centre]]
    install(tri, colours, sides + tips, pole=1)
    assert tri.isSphere()
    graph = link_graph(tri, star(tri, 3, kv))
    report_name = tri.tetrahedron(kv).vertex(1).index()
    hubs = sorted(v for v, (colour, name) in graph[0].items()
                  if colour == 1 and name != report_name)
    assert len(hubs) == 2 and graph[0][hubs[0]][1] != graph[0][hubs[1]][1]
    z = germ(tri, chart[p, "V", "K"], 3, 0)
    install(tri, *routes(graph, [hubs[0], z, hubs[1]])[0])
    assert tri.isSphere()
    return len(eta)


def verify_history(n, pairs):
    tri, chart = join_of_circles(n)
    groups = [{s} for s in range(n)]
    distances = []
    for p, q in pairs:
        size = tri.size()
        d = write(tri, chart, 2*p, 2*q)
        distances.append(d)
        assert tri.size() - size <= 12+2*d
        left, = [block for block in groups if p in block]
        right, = [block for block in groups if q in block]
        assert left != right
        groups.remove(left)
        groups.remove(right)
        groups.append(left | right)
        names = [tri.tetrahedron(chart[2*s, "V", "K"]).vertex(0).index() for s in range(n)]
        assert {frozenset(s for s in range(n) if names[s] == name) for name in set(names)} == {
            frozenset(block) for block in groups}
        kv = chart[0, "V", "K"]
        info, neighbours = link_graph(tri, star(tri, 3, kv))
        other = tri.tetrahedron(kv).vertex(1).index()
        hub, = [site for site, (c, name) in info.items() if c == 1 and name != other]
        spokes = {site for site, _ in neighbours[hub]}
        for block in groups:
            name = names[min(block)]
            representatives = {site for site, label in info.items() if label == (0, name)}
            assert len(representatives) == len(block) and representatives <= spokes
    return tuple(distances)


def perfect_matchings(sites):
    if not sites:
        yield []
        return
    p, *others = sites
    for q in others:
        for rest in perfect_matchings([v for v in others if v != q]):
            yield [(p, q), *rest]


if __name__ == "__main__":
    for n in (3, 4, 8):
        total = sum(verify(n, p, q) for p, q in combinations(range(0, 2*n, 2), 2))
        print(n, total)
    counts = Counter(verify_history(6, pairs) for pairs in perfect_matchings(list(range(6))))
    print("Complete six-station histories by distance sequence", counts)
    assignments = Counter(verify_history(6, list(zip(range(2, 6), labels)))
                          for labels in product(range(2), repeat=4))
    print("Six-station shared-alphabet histories", assignments)
