"""Write two station paths' matching by cutting true triangles in a sphere."""

from argparse import ArgumentParser
from collections import defaultdict, deque
from itertools import combinations, pairwise
from random import Random

import regina as R

from verify_nested_pair_register_reset import attach, ed, mate, point
from verify_two_active_rails_with_named_stations import (
    angular_faces, build_seed, edges, print_clock_edge, subdivide_parallel_edges,
)


def triangle_flag(triangle, vertex_ids):
    """Orient a true triangle flag by its three distinct material vertices."""
    emb = triangle.embedding(0)
    tet, perm = emb.simplex(), emb.vertices()
    by_vertex = {tet.vertex(perm[j]).index(): perm[j] for j in range(3)}
    return tet.index(), perm[3], tuple(by_vertex[v] for v in vertex_ids)


def half_stock(width):
    raw, refs, axes = build_seed(width)
    roles = [3 + width + j for j in range(width)]
    tri, refs = subdivide_parallel_edges(raw, refs, 0, 1, dict(zip(axes, roles)))
    for j, (a, b) in enumerate(pairwise(roles), 1):
        print_clock_edge(tri, refs, 1, 3 + j, a, b)
    pole, z, u = (refs[j] for j in range(3))
    stations = [refs[j] for j in roles]
    ports = []
    for station in stations:
        k_id, z_id, u_id, station_id = [point(tri, *v) for v in (pole, z, u, station)]
        axis = edges(tri, (u_id, station_id))[0]
        (left,), (right,) = [angular_faces(axis, x) for x in (k_id, z_id)]
        first = tri.size()
        assert tri.zeroTwoMove(*left, *right)
        tet = tri.tetrahedron(first)
        corners = {tet.vertex(j).index(): j for j in range(4)}
        ports.append((first, corners[k_id], corners[z_id]))

    # This pillow gives a removable tetrahedron whose boundary avoids both
    # the station path and the private pole.
    wanted = {point(tri, *r) for r in (z, u, refs[3])}
    face = next(f for f in tri.triangles() if {f.vertex(j).index() for j in range(3)} == wanted)
    emb = face.embedding(0)
    tet, facet = emb.simplex(), emb.vertices()[3]
    other, gluing = tet.adjacentTetrahedron(facet), tet.adjacentGluing(facet)
    tet.unjoin(facet)
    first, second = tri.newTetrahedra(2)
    for j in range(4):
        if j != facet:
            first.join(j, second, R.Perm4())
    tet.join(facet, first, R.Perm4())
    second.join(facet, other, gluing)
    mouth = [(second.adjacentTetrahedron(j).index(), second.adjacentGluing(j)) for j in range(4)]
    tri.removeTetrahedronAt(second.index())
    return tri, pole, z, u, ports, stations, mouth


def stock(width):
    tri, pole, z, u, ports, stations, mouth = half_stock(width)
    offset = tri.size()
    other = R.Triangulation3(tri)
    tri.insertTriangulation(other)
    for j, (cell, perm) in enumerate(mouth):
        tri.tetrahedron(cell).join(perm[j], tri.tetrahedron(offset + cell), R.Perm4())
    assert tri.size() == 24 * width - 2 and tri.isSphere()
    other_ports = [(cell + offset, a, b) for cell, a, b in ports]
    other_stations = [(cell + offset, a) for cell, a in stations]
    return tri, [pole, (pole[0] + offset, pole[1])], z, u, [ports, other_ports], [stations, other_stations]


def private_lens(tri, pole, active, passive, station, port):
    tet = tri.tetrahedron(port[0])
    corners = {tet.vertex(j).index(): j for j in range(4)}
    k, u, z, w = [corners[point(tri, *r)] for r in (pole, active, passive, station)]
    assert len({k, u, z, w}) == 4
    j = tet.index()
    return [(j, z, (k, w, u)), (j, k, (z, w, u)), (j, w, (k, z, u))], ed(tri, j, u, z).index()


def cut(tri, flags):
    opened = []
    for cell, face, corners in flags:
        other = mate(tri, (cell, face))
        perm = tri.tetrahedron(cell).adjacentGluing(face)
        order = (*corners, face)
        opened.append([((cell, face), order), (other, tuple(perm[i] for i in order))])
    for cell, face, _ in flags:
        tri.tetrahedron(cell).unjoin(face)
    return opened


def cap(tri, flags, *, require_sphere=True):
    """Reglue the entire double boundary to a new cone vertex."""
    opened = cut(tri, flags)
    # The partial ungluing can have pinched boundary. The completed move
    # is a relative subdivision of the parameter ball on the link of U.
    by_edge = defaultdict(list)
    shore = []
    start = tri.size()
    for pair in opened:
        for (cell, face), order in pair:
            corners = order[:3]
            new = start + len(shore)
            shore.append(((cell, face), order))
            for j in range(2):
                a, b = [i for i in range(3) if i != j]
                materials = {point(tri, cell, corners[k]): k for k in (a, b)}
                assert len(materials) == 2
                axis = ed(tri, cell, corners[a], corners[b]).index()
                by_edge[axis].append((new, j, materials))
    tri.newTetrahedra(len(shore))
    for new, (destination, order) in enumerate(shore, start):
        attach(tri, (new, 3), destination, order)
    # In the parameter link, opposite banks of one chosen triangle share
    # this outer side even if another triangle has the same true outer edge.
    for j in range(len(flags)):
        first = start + 2*j
        attach(tri, (first, 2), (first + 1, 2), range(4))
    for pair in by_edge.values():
        (a, i, first), (b, j, second) = pair
        perm = {3: 3, i: j, **{first[v]: second[v] for v in first}}
        attach(tri, (a, i), (b, j), [perm[k] for k in range(4)])
    assert tri.isValid() and tri.isOrientable()
    if require_sphere:
        assert tri.isClosed() and tri.isSphere()
    return [(start + 2*j, start + 2*j + 1) for j in range(len(flags))]


def switch(tri, cells):
    opened = cut(tri, [(c, 3, (0, 1, 2)) for c in cells])
    for pair in opened:
        pair.sort(key=lambda shore: ed(tri, shore[0][0], *shore[1][:2]).index())
    for (first, a), (second, b) in zip(*opened):
        assert ed(tri, first[0], *a[:2]) == ed(tri, second[0], *b[:2])
        perm = dict(zip(a, b))
        attach(tri, first, second, [perm[j] for j in range(4)])
    assert tri.isValid() and tri.isClosed() and tri.isSphere()


def bridge_graph(tri, u, z, cone_cells):
    u_id, z_id = point(tri, *u), point(tri, *z)
    centres = {point(tri, c, 3) for c in cone_cells}
    groups, graph = defaultdict(list), defaultdict(list)
    for tr in tri.triangles():
        vertices = {tr.vertex(i).index() for i in range(3)}
        tips = vertices & centres
        if len(tips) != 1 or u_id not in vertices or z_id not in vertices:
            continue
        (x,) = tips
        flag = triangle_flag(tr, (z_id, x, u_id))
        cell, _, (a, b, c) = flag
        key = ed(tri, cell, b, c).index()
        groups[key].append((ed(tri, cell, a, c).index(), flag))
    for direction, group in groups.items():
        for (first, fa), (second, fb) in combinations(group, 2):
            if first != second:
                graph[first].append((second, direction, fa, fb))
                graph[second].append((first, direction, fb, fa))
    return graph


def shortest_routes(graph, start, end):
    if start == end:
        yield []
        return
    todo = deque([(start, [], {start}, set())])
    shortest = None
    while todo:
        node, path, seen, tips = todo.popleft()
        if shortest is not None and len(path) >= shortest:
            continue
        for nxt, tip, a, b in graph[node]:
            if nxt in seen or tip in tips:
                continue
            longer = path + [(a, b)]
            if nxt == end:
                shortest = len(longer)
                yield longer
            else:
                todo.append((nxt, longer, seen | {nxt}, tips | {tip}))


def visited_sectors(tri, flags):
    """Keep original tetrahedron corners for every visited edge between the poles."""
    axes = set()
    for cell, _, (passive, _, active) in [flags[1], flags[4], *flags[6:]]:
        axes.add(ed(tri, cell, passive, active).index())
    return [[(em.simplex().index(), em.vertices()[0], em.vertices()[1])
             for em in tri.edge(axis).embeddings()] for axis in axes]


def check_daughters(tri, sectors, active, passive, receipt):
    """Read both bridge incidences on the completed triangulation."""
    u, v, x = (point(tri, *r) for r in (active, passive, receipt))
    contacts = [defaultdict(set), defaultdict(set)]
    for triangle in tri.triangles():
        if {triangle.vertex(j).index() for j in range(3)} != {u, v, x}:
            continue
        cell, _, (a, b, c) = triangle_flag(triangle, (u, v, x))
        uv = ed(tri, cell, a, b).index()
        for by_direction, tip in zip(contacts, (a, b)):
            by_direction[ed(tri, cell, tip, c).index()].add(uv)
    children = [{ed(tri, *corner).index() for corner in old} for old in sectors]
    assert all(len(pair) == 2 for pair in children)
    assert any(set.union(*children) <= neighbours for neighbours in contacts[0].values())
    assert all(any(pair <= neighbours for neighbours in contacts[1].values()) for pair in children)


def decode(tri, centres, stations, include_helpers=False):
    """Read only the final material vertices, edges and two marked path starts."""
    order = []
    for path in stations:
        labels = {point(tri, *w) for w in path}
        start = point(tri, *path[0])
        adjacency = defaultdict(list)
        for e in tri.edges():
            a, b = (e.vertex(k).index() for k in range(2))
            if a in labels and b in labels:
                adjacency[a].append(b)
                adjacency[b].append(a)
        assert len(adjacency[start]) == 1
        walked = []
        node = start
        while node is not None:
            previous = walked[-1] if walked else None
            walked.append(node)
            onward = [v for v in adjacency[node] if v != previous]
            assert len(onward) <= 1 and not set(onward).intersection(walked)
            node = onward[0] if onward else None
        assert len(walked) == len(labels)
        order.append({v: i for i, v in enumerate(walked)})
    centres = {point(tri, *c) for c in centres}
    neighbours = defaultdict(set)
    for edge in tri.edges():
        a, b = (edge.vertex(k).index() for k in (0, 1))
        for hub, other in ((a, b), (b, a)):
            if hub in centres:
                neighbours[hub].add(other)
    result, source_of = {}, {}
    for hub in centres:
        (left,), (right,) = [neighbours[hub].intersection(bank) for bank in order]
        source, target = order[0][left], order[1][right]
        assert source not in result
        result[source] = target
        source_of[hub] = source
    if not include_helpers:
        return result
    old_helpers = {
        i: {source_of[v] for v in neighbours[hub] & centres if source_of[v] < i}
        for hub, i in source_of.items()
    }
    return result, old_helpers


def stage(tri, u, z, sources, centres, include_helpers=False):
    graph = bridge_graph(tri, u, z, [cell for cell, _ in centres])
    (a, aa), (b, bb) = [private_lens(tri, pole, u, z, station, port) for pole, station, port in sources]
    for route in shortest_routes(graph, aa, bb):
        nxt = R.Triangulation3(tri)
        flags = [*a, *b, *(f for hop in route for f in hop)]
        try:
            shores = cap(nxt, flags)
            assert len({point(nxt, j, 2) for row in shores for j in row}) == 3
            for direct in (2, 5):
                switch(nxt, shores[direct])
        except (AssertionError, RuntimeError, ValueError):
            continue
        if len({point(nxt, j, 2) for row in shores for j in row}) != 1:
            continue
        active, receipt = (shores[0][0], 2), (shores[0][0], 3)
        check_daughters(nxt, visited_sectors(tri, flags), active, z, receipt)
        result = nxt, active, receipt, len(route)
        if include_helpers:
            ids = {point(tri, *centre): j for j, centre in enumerate(centres)}
            helpers = {ids[point(tri, cell, corners[1])] for (cell, _, corners), _ in route}
            return *result, helpers
        return result
    raise ValueError("No verified route and pair of switches at this write")


def run(width, seed, permutation=None, policy="first"):
    tri, poles, z, u, ports, stations = stock(width)
    if permutation is None:
        permutation = list(range(width))
        Random(seed).shuffle(permutation)
    if sorted(permutation) != list(range(width)):
        raise ValueError("The targets must form a permutation")
    counts, centres, helper_sets = [], [], {}
    for i, j in enumerate(permutation):
        sources = [(poles[h], stations[h][v], ports[h][v]) for h, v in enumerate((i, j))]
        if policy == 'first':
            sides = [0]
        elif policy == 'second':
            sides = [1]
        elif policy == 'alternate':
            sides = [i % 2]
        else:
            sides = [0, 1]
        results = []
        for side in sides:
            active, passive = (u, z) if side == 0 else (z, u)
            try:
                results.append(stage(tri, active, passive, sources, centres, include_helpers=True))
            except ValueError:
                continue
        if not results:
            raise ValueError(f"No verified write at stations {i}, {j}")
        tri, _, centre, length, helper_sets[i] = min(results, key=lambda result: result[3])
        counts.append(length)
        centres.append(centre)
        assert decode(tri, centres, stations, include_helpers=True) == (
            dict(enumerate(permutation[:i + 1])), helper_sets
        )
    assert tri.size() == 36 * width - 2 + 4 * sum(counts)
    return list(permutation), counts, tri.size()


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('width', type=int, nargs='?', default=4)
    parser.add_argument('--seed', type=int, default=23)
    parser.add_argument('--permutation', type=int, nargs='+')
    parser.add_argument('--policy', choices=['first', 'second', 'alternate', 'shorter'], default='first')
    args = parser.parse_args()
    order, lengths, size = run(args.width, args.seed, args.permutation, args.policy)
    print(f'Permutation {order}, bridge lengths {lengths}, sphere size {size}.')
