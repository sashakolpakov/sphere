"""Verify the degree-21 atom collar. Pass --regina for ball recognition too."""

import argparse
from collections import Counter, defaultdict
from itertools import combinations, count, permutations
from random import Random


# Durhuus and Pavelka, Table 1, https://arxiv.org/html/2611.16518v1#S6.T1
N_MIN = {
    (1, 2, 3, 11), (1, 7, 8, 10), (2, 4, 6, 11), (3, 5, 7, 8), (4, 6, 8, 10),
    (1, 2, 8, 11), (1, 8, 10, 11), (2, 4, 7, 9), (3, 5, 8, 9), (4, 6, 9, 11),
    (1, 3, 4, 11), (2, 3, 6, 10), (2, 4, 9, 10), (3, 6, 7, 10), (4, 7, 9, 11),
    (1, 4, 5, 11), (2, 3, 6, 11), (2, 5, 7, 8), (3, 6, 7, 11), (4, 8, 9, 10),
    (1, 5, 6, 10), (2, 4, 5, 7), (2, 5, 8, 11), (3, 7, 8, 10), (5, 6, 8, 9),
    (1, 5, 10, 11), (2, 4, 5, 11), (3, 4, 5, 7), (3, 8, 9, 10), (5, 6, 8, 10),
    (1, 6, 7, 10), (2, 4, 6, 10), (3, 4, 7, 11), (4, 6, 8, 9), (5, 8, 10, 11),
}
CENTERS = (1, 5, 6)
RIMS = {(1, 5): 4, (5, 6): 9, (1, 6): 7}


def simplex(vertices):
    return tuple(sorted(vertices))


def vertices(facets):
    return set().union(*facets)


def subfaces(facets, size):
    return Counter(s for f in facets for s in combinations(f, size))


def boundary(tets):
    counts = subfaces(tets, 3)
    assert set(counts.values()) <= {1, 2}
    return {f for f, n in counts.items() if n == 1}


def relabel(tets, names):
    return {simplex(names[x] for x in tet) for tet in tets}


def boundary_degrees(triangles):
    return Counter(x for edge in subfaces(triangles, 2) for x in edge)


def flip(tets, face):
    support = [tet for tet in tets if set(face) <= set(tet)]
    assert len(support) == 2
    tips = vertices(support) - set(face)
    assert len(tips) == 2 and not any(tips <= set(tet) for tet in tets)
    tets.difference_update(support)
    tets.update(simplex(tips | set(edge)) for edge in combinations(face, 2))


def make_template():
    tets = N_MIN.copy()
    fresh = count(12)
    for site in [(1, 2, 3), (5, 3, 4), (6, 9, 11)]:
        assert simplex(site) in boundary(tets)
        names = dict(zip((1, 2, 3), site))
        names.update((v, next(fresh)) for v in range(4, 12))
        tets.update(relabel(N_MIN, names))
        flip(tets, site)
    assert len(tets) == 143 and CENTERS in boundary(tets)
    for edge, tip in [((1, 5), 11), ((5, 6), 8), ((1, 6), 10)]:
        face = set(edge) | {RIMS[edge]}
        assert simplex(face) in boundary(tets) and simplex(face | {tip}) in tets
    degree = boundary_degrees(boundary(tets))
    assert [degree[v] for v in CENTERS] == [12, 10, 10]
    assert [degree[v] for v in (4, 9, 7)] == [7, 11, 6]
    assert max(degree[v] for v in degree.keys() - set(CENTERS)) == 14
    return tets


def collar(source, template):
    triangles = boundary(source)
    tets = source.copy()
    fresh = count(max(vertices(source)) + 1)
    rims = {e: next(fresh) for e in sorted(subfaces(triangles, 2))}
    for face in sorted(triangles):
        names = dict(zip(CENTERS, face))
        for (a, b), d in RIMS.items():
            names[d] = rims[simplex((names[a], names[b]))]
        private = vertices(template) - names.keys()
        names.update((v, next(fresh)) for v in sorted(private))
        tets.update(relabel(template, names))
    assert len(tets) == len(source) + 143 * len(triangles)
    for edge, d in rims.items():
        flip(tets, (*edge, d))
    assert len(tets) == len(source) + 289 * len(triangles) // 2
    return tets


def connected(graph):
    seen = set()
    todo = [next(iter(graph))]
    while todo:
        x = todo.pop()
        if x not in seen:
            seen.add(x)
            todo.extend(graph[x] - seen)
    return seen == graph.keys()


def adjacency(edges):
    graph = defaultdict(set)
    for u, v in edges:
        graph[u].add(v)
        graph[v].add(u)
    return graph


def check_links(tets):
    """Check edge links, all vertex links are disks, and the boundary is a sphere."""
    triangles = boundary(tets)
    assert vertices(triangles) == vertices(tets)
    boundary_edges = subfaces(triangles, 2)
    assert set(boundary_edges.values()) == {2}
    assert connected(adjacency(boundary_edges))
    assert len(vertices(triangles)) - len(boundary_edges) + len(triangles) == 2

    edge_links = defaultdict(list)
    vertex_links = defaultdict(list)
    for tet in tets:
        for edge in combinations(tet, 2):
            edge_links[edge].append(simplex(set(tet) - set(edge)))
        for v in tet:
            vertex_links[v].append(simplex(set(tet) - {v}))
    assert connected(adjacency(edge_links))
    for edge, link in edge_links.items():
        graph = adjacency(link)
        assert connected(graph)
        degrees = [len(neighbours) for neighbours in graph.values()]
        assert set(degrees) <= {1, 2}
        assert degrees.count(1) == (2 if edge in boundary_edges else 0)
    for link in vertex_links.values():
        # The edge-link checks say each vertex of this surface has disk/half-disk star.
        edges = subfaces(link, 2)
        assert connected(adjacency(edges))
        assert len(vertices(link)) - len(edges) + len(link) == 1
        rim = adjacency(e for e, n in edges.items() if n == 1)
        assert connected(rim) and all(len(s) == 2 for s in rim.values())
    return triangles


def check_atom(tets):
    triangles = check_links(tets)
    boundary_edges = subfaces(triangles, 2)
    all_triangles = subfaces(tets, 3)
    for f in all_triangles.keys() - triangles:
        assert sum(e in boundary_edges for e in combinations(f, 2)) <= 1
    neighbours = adjacency(subfaces(tets, 2))
    for a, b in boundary_edges:
        assert any(simplex((a, b, x)) not in all_triangles
                   for x in neighbours[a] & neighbours[b])


def recognize_ball(tets):
    from regina import engine

    numbered = sorted(tets)
    pending = {}
    gluings = []
    for i, tet in enumerate(numbered):
        for missing in range(4):
            face = tet[:missing] + tet[missing + 1:]
            if face not in pending:
                pending[face] = (i, missing)
                continue
            j, other_missing = pending.pop(face)
            other = numbered[j]
            perm = [other_missing if k == missing else other.index(x)
                    for k, x in enumerate(tet)]
            gluings.append((i, missing, j, engine.Perm4(*perm)))
    tri = engine.Triangulation3.fromGluings(len(tets), gluings)
    assert tri.isValid() and tri.countVertices() == len(vertices(tets))
    assert tri.isBall()


def check_example(name, source, template, regina):
    check_links(source)
    output = collar(source, template)
    check_atom(output)
    if regina:
        recognize_ball(output)
    # Discard the names before decoding and compare by unlabelled isomorphism.
    labels = sorted(vertices(output))
    shuffled = labels.copy()
    Random(21).shuffle(shuffled)
    bijection = dict(zip(labels, shuffled))
    anonymous = relabel(output, bijection)
    outside = boundary(anonymous)
    degree = boundary_degrees(outside)
    original = {v for v, value in degree.items() if value >= 21}
    assert original == {bijection[v] for v in vertices(source)}
    assert all(not set(edge) <= original for edge in subfaces(outside, 2))
    induced = {tet for tet in anonymous if set(tet) <= original}
    # Also check lower-dimensional induced simplices, including potential extra chords.
    for dim in (2, 3):
        assert subfaces(induced, dim).keys() == {
            s for s in subfaces(anonymous, dim) if set(s) <= original}
    assert any(relabel(source, dict(zip(sorted(vertices(source)), perm))) == induced
               for perm in permutations(sorted(original)))
    cone = max(labels) + 1
    sphere = anonymous | {simplex((*face, cone)) for face in outside}
    assert len(sphere) == len(source) + 413 * len(boundary(source)) // 2
    graph = adjacency(subfaces(sphere, 2))
    assert {v for v in graph if len(graph[v]) == len(graph) - 1} == {cone}
    assert {tet for tet in sphere if cone not in tet} == anonymous
    print(f"{name}: {len(source)} -> {len(output)} tetrahedra, "
          f"{len(original)} vertices recovered, all links and atom witnesses verified.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regina", action="store_true")
    options = parser.parse_args()
    template = make_template()
    for atom in (N_MIN, template):
        check_atom(atom)
        if options.regina:
            recognize_ball(atom)
    check_example("tetrahedron", {(0, 1, 2, 3)}, template, options.regina)
    octahedron = {simplex((0, 1, 2 + i, 2 + (i + 1) % 4)) for i in range(4)}
    check_example("octahedron", octahedron, template, options.regina)
    if options.regina:
        print("Regina recognized the base, template and both collars as 3-balls.")
