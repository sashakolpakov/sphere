#!/usr/bin/env python3
"""Check the sheet-toggling double of dual cells of two flag 3-spheres.

The actual 3D triangulation has one tetrahedron per full primal flag
v < e < triangle < tetrahedron, per sheet.  Vertices have those four
ranks.  Across face 0 change v to the other endpoint of e and toggle
sheet; across faces 1,2,3 use the ordinary flag adjacency without a
sheet change.  Rank-3 vertices are ideal; their links must be tori.

This verifies the incidence/angle hypotheses and topology of the finite
examples.  It does not numerically construct hyperbolic shapes or prove
the general hyperbolization theorem.

Run: python3 worklogs/verify_flag_dual_branched_core.py
Optional: --no-regina, --regina-path /path/to/runtime, --output result.json
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sys
import time


class DSU:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x, y):
        x, y = self.find(x), self.find(y)
        if x != y:
            self.parent[y] = x


def components(adjacency):
    unseen = set(adjacency)
    answer = []
    while unseen:
        start = min(unseen)
        seen = {start}
        queue = [start]
        while queue:
            v = queue.pop()
            for w in adjacency[v]:
                if w not in seen:
                    seen.add(w)
                    queue.append(w)
        unseen -= seen
        answer.append(seen)
    return answer


def cross_polytope_boundary():
    # Opposite vertex pairs are {0,1}, {2,3}, {4,5}, {6,7}.
    return sorted(tuple(2 * i + bits[i] for i in range(4))
                  for bits in product(range(2), repeat=4))


def subdivided_simplex_boundary():
    original = tuple(range(5))
    faces = [f for size in range(1, 5)
             for f in combinations(original, size)]
    number = {f: i for i, f in enumerate(faces)}
    facets = set()
    for tetrahedron in combinations(original, 4):
        for ordering in permutations(tetrahedron):
            flag = [tuple(sorted(ordering[:size])) for size in range(1, 5)]
            facets.add(tuple(sorted(number[f] for f in flag)))
    return sorted(facets)


class Sphere:
    def __init__(self, facets):
        self.facets = tuple(sorted(tuple(sorted(t)) for t in facets))
        assert len(set(self.facets)) == len(self.facets)
        self.faces = {
            size: sorted({f for t in self.facets for f in combinations(t, size)})
            for size in range(1, 5)
        }
        self.vertices = [v[0] for v in self.faces[1]]
        self.face_sets = {size: set(fs) for size, fs in self.faces.items()}
        self.incident = defaultdict(list)
        for t in self.facets:
            for size in range(1, 4):
                for f in combinations(t, size):
                    self.incident[f].append(t)
        assert all(len(self.incident[f]) == 2 for f in self.faces[3])
        self.graph = {v: set() for v in self.vertices}
        for a, b in self.faces[2]:
            self.graph[a].add(b)
            self.graph[b].add(a)

    def maximal_cliques(self):
        answer = set()

        def bron_kerbosch(r, p, x):
            if not p and not x:
                answer.add(tuple(sorted(r)))
                return
            for v in sorted(p.copy()):
                bron_kerbosch(r | {v}, p & self.graph[v], x & self.graph[v])
                p.remove(v)
                x.add(v)

        bron_kerbosch(set(), set(self.vertices), set())
        return answer

    def check_flag_and_links(self):
        maximal = self.maximal_cliques()
        assert maximal == set(self.facets), "Input complex is not flag"
        total_link_triangles = total_three_cycles = 0
        for v in self.vertices:
            link_triangles = {tuple(w for w in t if w != v)
                              for t in self.incident[(v,)]}
            link_edges = {e for t in link_triangles for e in combinations(t, 2)}
            link_vertices = {w for e in link_edges for w in e}
            assert len(link_vertices) - len(link_edges) + len(link_triangles) == 2
            adjacency = {w: set() for w in link_vertices}
            for a, b in link_edges:
                adjacency[a].add(b)
                adjacency[b].add(a)
            assert len(components(adjacency)) == 1
            edge_uses = Counter(e for t in link_triangles for e in combinations(t, 2))
            assert set(edge_uses.values()) == {2}
            cycles = {t for t in combinations(sorted(link_vertices), 3)
                      if all(e in link_edges for e in combinations(t, 2))}
            assert cycles == link_triangles, (v, "Nonfacial link 3-cycle")
            total_link_triangles += len(link_triangles)
            total_three_cycles += len(cycles)
        # Every primal edge has a circular link, hence a genuine dual polygon.
        polygon_sizes = Counter()
        for edge in self.faces[2]:
            adjacency = {t: set() for t in self.incident[edge]}
            for face in self.faces[3]:
                if set(edge) <= set(face):
                    a, b = self.incident[face]
                    adjacency[a].add(b)
                    adjacency[b].add(a)
            assert set(map(len, adjacency.values())) == {2}
            assert len(components(adjacency)) == 1
            polygon_sizes[len(adjacency)] += 1
        return {
            "f_vector": [len(self.faces[k]) for k in range(1, 5)],
            "maximal_cliques": len(maximal),
            "vertex_link_three_cycles": total_three_cycles,
            "vertex_link_facets": total_link_triangles,
            "nonfacial_vertex_link_three_cycles": 0,
            "dual_polygon_sizes_per_sheet": dict(sorted(polygon_sizes.items())),
        }


def cusp_surface(tetrahedron, sheets=2, toggle=True):
    """Actually glue triangle corners/edges; do not assume their quotients."""
    triangles = [(v, s) for v in tetrahedron for s in range(sheets)]
    index = {t: i for i, t in enumerate(triangles)}
    corners = [tuple(u for u in tetrahedron if u != v) for v, _ in triangles]
    dsu = DSU(3 * len(triangles))
    adjacency = {i: set() for i in range(len(triangles))}
    corner_adjacency = {i: set() for i in range(3 * len(triangles))}
    sides = {}
    orientation_constraints = []
    for i, (v, s) in enumerate(triangles):
        for k, w in enumerate(corners[i]):
            next_sheet = s ^ int(toggle) if sheets == 2 else 0
            j = index[(w, next_sheet)]
            ell = corners[j].index(v)
            sides[(i, k)] = (j, ell)
            adjacency[i].add(j)
            for u in set(tetrahedron) - {v, w}:
                a = 3 * i + corners[i].index(u)
                b = 3 * j + corners[j].index(u)
                dsu.union(a, b)
                corner_adjacency[a].add(b)
            # The ordered two retained labels agree; gluing must reverse
            # the induced boundary orientations of the two triangles.
            ratio = -((-1) ** (k + ell))
            orientation_constraints.append((i, j, ratio))
    assert all(sides[sides[x]] == x for x in sides)
    assert all(len(a) == 2 for a in corner_adjacency.values())
    vertex_classes = defaultdict(set)
    for c in corner_adjacency:
        vertex_classes[dsu.find(c)].add(c)
    for cls in vertex_classes.values():
        assert len(components({c: corner_adjacency[c] for c in cls})) == 1
    edge_classes = {tuple(sorted((a, b))) for a, b in sides.items()}
    tri_components = components(adjacency)
    orientation = {}
    constraint_adjacency = defaultdict(list)
    for i, j, ratio in orientation_constraints:
        constraint_adjacency[i].append((j, ratio))
    for comp in tri_components:
        start = min(comp)
        orientation[start] = 1
        queue = [start]
        while queue:
            i = queue.pop()
            for j, ratio in constraint_adjacency[i]:
                wanted = orientation[i] * ratio
                if j in orientation:
                    assert orientation[j] == wanted, "Nonorientable link"
                else:
                    orientation[j] = wanted
                    queue.append(j)
    answer = {
        "vertices": len(vertex_classes), "edges": len(edge_classes),
        "triangles": len(triangles), "components": len(tri_components),
        "euler": len(vertex_classes) - len(edge_classes) + len(triangles),
        "orientable": True,
        "vertex_degrees": sorted(map(len, vertex_classes.values())),
    }
    if sheets == 2:
        deck_triangle = {i: index[(v, 1 - s)] for i, (v, s) in enumerate(triangles)}
        deck_corner = {3 * i + k: 3 * deck_triangle[i] + k
                       for i in range(len(triangles)) for k in range(3)}
        deck_vertex = {}
        for root, cls in vertex_classes.items():
            targets = {dsu.find(deck_corner[c]) for c in cls}
            assert len(targets) == 1
            deck_vertex[root] = targets.pop()
        deck_edge = {}
        for e in edge_classes:
            deck_edge[e] = tuple(sorted((deck_triangle[i], k) for i, k in e))
            assert deck_edge[e] in edge_classes
        answer["deck_fixed_vertices"] = sum(a == b for a, b in deck_vertex.items())
        answer["deck_fixed_edges"] = sum(a == b for a, b in deck_edge.items())
        answer["deck_fixed_triangles"] = sum(a == b for a, b in deck_triangle.items())
        answer["deck_orientation_preserving"] = all(
            orientation[i] == orientation[j] for i, j in deck_triangle.items())
    return answer


def build_flag_table(sphere, toggle=True):
    flags = []
    for t in sphere.facets:
        for ordering in permutations(t):
            v = ordering[0]
            edge = tuple(sorted(ordering[:2]))
            face = tuple(sorted(ordering[:3]))
            for sheet in range(2):
                flags.append((v, edge, face, t, sheet))
    index = {flag: i for i, flag in enumerate(flags)}
    assert len(index) == 48 * len(sphere.facets)
    table = []
    for v, edge, face, t, sheet in flags:
        other_v = next(w for w in edge if w != v)
        other_edge = tuple(sorted((v, next(w for w in face if w not in edge))))
        other_face = tuple(sorted(edge + (next(w for w in t if w not in face),)))
        other_t = next(u for u in sphere.incident[face] if u != t)
        table.append([
            index[(other_v, edge, face, t, sheet ^ int(toggle))],
            index[(v, other_edge, face, t, sheet)],
            index[(v, edge, other_face, t, sheet)],
            index[(v, edge, face, other_t, sheet)],
        ])
    for i, neighbours in enumerate(table):
        for rank, j in enumerate(neighbours):
            assert j != i and table[j][rank] == i
    return flags, table


def verify_deck_table(flags, table):
    index = {flag: i for i, flag in enumerate(flags)}
    deck = [index[flag[:-1] + (1 - flag[-1],)] for flag in flags]
    assert all(deck[deck[i]] == i and deck[i] != i for i in range(len(flags)))
    assert all(deck[table[i][f]] == table[deck[i]][f]
               for i in range(len(flags)) for f in range(4))
    # Every face map is the identity on ranks, so orientation propagation
    # changes sign across every face. Test that the deck map preserves it.
    orientation = {}
    for start in range(len(flags)):
        if start in orientation:
            continue
        orientation[start] = 1
        queue = [start]
        while queue:
            i = queue.pop()
            for j in table[i]:
                if j in orientation:
                    assert orientation[j] == -orientation[i]
                else:
                    orientation[j] = -orientation[i]
                    queue.append(j)
    assert all(orientation[i] == orientation[deck[i]] for i in range(len(flags)))
    return deck


def load_regina(runtime):
    if runtime:
        sys.path.insert(0, runtime)
    try:
        import regina
        if hasattr(regina, "Triangulation3"):
            return regina
        import regina.engine as regina_engine
        return regina_engine
    except ImportError:
        return None


def verify_regina(regina, sphere, flags, table, negative=False):
    triangulation = regina.Triangulation3()
    tetrahedra = [triangulation.newTetrahedron() for _ in flags]
    identity = regina.Perm4()
    for i, neighbours in enumerate(table):
        for face, j in enumerate(neighbours):
            if i < j:
                tetrahedra[i].join(face, tetrahedra[j], identity)
    assert triangulation.isValid()
    assert triangulation.isOrientable()
    assert not triangulation.hasBoundaryTriangles()
    if negative:
        assert triangulation.countComponents() == 2
        assert not triangulation.isIdeal()
        assert all(v.linkEulerChar() == 2 for v in triangulation.vertices())
        return {
            "tetrahedra": triangulation.size(),
            "components": triangulation.countComponents(),
            "ideal_vertices": sum(v.isIdeal() for v in triangulation.vertices()),
            "all_vertex_links_spheres": True,
        }
    assert triangulation.isConnected()
    assert triangulation.isIdeal()
    deck = verify_deck_table(flags, table)
    deck_cells = {0: {}, 1: {}, 2: {}}
    accessors = {0: "vertex", 1: "edge", 2: "triangle"}
    local_counts = {0: 4, 1: 6, 2: 4}
    for i, di in enumerate(deck):
        for dimension in range(3):
            for local in range(local_counts[dimension]):
                a = getattr(tetrahedra[i], accessors[dimension])(local).index()
                b = getattr(tetrahedra[di], accessors[dimension])(local).index()
                assert deck_cells[dimension].setdefault(a, b) == b
    fixed_cells = {dim: sum(a == b for a, b in mapping.items())
                   for dim, mapping in deck_cells.items()}
    assert fixed_cells == {0: len(sphere.faces[3]) + len(sphere.facets),
                           1: 2 * len(sphere.faces[3]), 2: 0}
    ideal_by_original = defaultdict(set)
    ranks = defaultdict(set)
    halves = defaultdict(set)
    for i, (v, edge, face, t, sheet) in enumerate(flags):
        for rank in range(4):
            ranks[rank].add(tetrahedra[i].vertex(rank).index())
        ideal_by_original[t].add(tetrahedra[i].vertex(3).index())
        halves[(face, t)].add(tetrahedra[i].edge(5).index())
    expected = [2 * len(sphere.vertices), 2 * len(sphere.faces[2]),
                len(sphere.faces[3]), len(sphere.facets)]
    assert [len(ranks[k]) for k in range(4)] == expected
    assert sum(map(len, ranks.values())) == triangulation.countVertices()
    assert all(len(v) == 1 for v in ideal_by_original.values())
    assert len(set.union(*ideal_by_original.values())) == len(sphere.facets)
    assert all(len(e) == 1 for e in halves.values())
    assert len(set.union(*halves.values())) == 2 * len(sphere.faces[3])
    block_degrees = Counter()
    for ids in halves.values():
        edge = triangulation.edge(next(iter(ids)))
        blocks = Counter((flags[e.simplex().index()][0], flags[e.simplex().index()][4])
                         for e in edge.embeddings())
        assert edge.degree() == 12 and len(blocks) == 6
        assert set(blocks.values()) == {2}
        block_degrees[len(blocks)] += 1
    link_sizes = Counter()
    ideal_count = 0
    for vertex in triangulation.vertices():
        assert vertex.isLinkClosed() and vertex.isLinkOrientable()
        if vertex.isIdeal():
            ideal_count += 1
            assert vertex.index() in ranks[3]
            assert vertex.linkEulerChar() == 0
            link = vertex.buildLink()
            assert link.isValid() and link.isConnected() and link.isOrientable()
            assert not link.hasBoundaryEdges() and link.eulerChar() == 0
            link_sizes[link.size()] += 1
        else:
            assert vertex.linkEulerChar() == 2
    assert ideal_count == len(sphere.facets)
    assert triangulation.countBoundaryComponents() == ideal_count
    assert triangulation.eulerCharManifold() == 0
    assert triangulation.eulerCharTri() == ideal_count
    return {
        "version": regina.versionString(),
        "tetrahedra": triangulation.size(), "valid": triangulation.isValid(),
        "orientable": triangulation.isOrientable(),
        "connected": triangulation.isConnected(),
        "vertices_by_rank": expected,
        "ideal_tori": ideal_count,
        "finite_spherical_links": triangulation.countVertices() - ideal_count,
        "boundary_components": triangulation.countBoundaryComponents(),
        "ideal_link_triangle_counts": dict(sorted(link_sizes.items())),
        "dual_half_edges_by_block_degree": dict(sorted(block_degrees.items())),
        "deck_fixed_cells_vertices_edges_triangles": [fixed_cells[k] for k in range(3)],
        "deck_is_face_table_automorphism": True,
        "deck_preserves_orientation": True,
        "euler_manifold": triangulation.eulerCharManifold(),
        "euler_ideal_compactification": triangulation.eulerCharTri(),
    }


def run_example(name, facets, regina):
    started = time.monotonic()
    sphere = Sphere(facets)
    report = {"name": name, **sphere.check_flag_and_links()}
    edge_orbits = []
    for face in sphere.faces[3]:
        states = []
        state = (face[0], 0)
        while state not in states:
            states.append(state)
            v, sheet = state
            state = (face[(face.index(v) + 1) % 3], 1 - sheet)
        assert state == states[0] and len(states) == 6
        assert set(states) == set(product(face, range(2)))
        edge_orbits.append(states)
    report["dual_blocks"] = 2 * len(sphere.vertices)
    report["dual_faces"] = 2 * len(sphere.faces[2])
    report["dual_edges"] = len(edge_orbits)
    report["blocks_around_every_dual_edge"] = 6
    report["edge_angle_sum_in_pi_units"] = "6 * (1/3) = 2"
    cusp_reports = [cusp_surface(t) for t in sphere.facets]
    assert all(c == cusp_reports[0] for c in cusp_reports)
    c = cusp_reports[0]
    assert (c["vertices"], c["edges"], c["triangles"], c["components"], c["euler"]) == (4, 12, 8, 1, 0)
    assert c["vertex_degrees"] == [6] * 4
    assert (c["deck_fixed_vertices"], c["deck_fixed_edges"], c["deck_fixed_triangles"]) == (4, 0, 0)
    assert c["deck_orientation_preserving"]
    report["raw_cusp_link"] = c
    quotient = cusp_surface(sphere.facets[0], sheets=1, toggle=False)
    assert (quotient["vertices"], quotient["edges"], quotient["triangles"], quotient["euler"]) == (4, 6, 4, 2)
    assert quotient["components"] == 1
    report["pillowcase_quotient"] = quotient
    flags, table = build_flag_table(sphere)
    verify_deck_table(flags, table)
    assert len(components({i: set(ns) for i, ns in enumerate(table)})) == 1
    report["flag_tetrahedra"] = len(flags)
    report["regina"] = verify_regina(regina, sphere, flags, table) if regina else "unavailable or disabled"
    report["elapsed_seconds"] = round(time.monotonic() - started, 4)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-regina", action="store_true")
    parser.add_argument("--regina-path", default="/tmp/tetra-regina-runtime")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    regina = None if args.no_regina else load_regina(args.regina_path)
    if regina is None and not args.no_regina:
        raise SystemExit("Regina unavailable; install it or explicitly use --no-regina")
    reports = [run_example("boundary_of_4D_cross_polytope", cross_polytope_boundary(), regina),
               run_example("barycentric_boundary_of_4_simplex", subdivided_simplex_boundary(), regina)]
    # Negative controls: detect a genuine missing link triangle and the
    # wrong sheet rule, not merely malformed input face tables.
    bad_facets = cross_polytope_boundary()
    removed = bad_facets.pop(0)
    new_vertex = 8
    bad_facets.extend(tuple(sorted(face + (new_vertex,))) for face in combinations(removed, 3))
    bad = Sphere(bad_facets)
    nonfacial = []
    for v in removed:
        other = tuple(w for w in removed if w != v)
        assert all(tuple(sorted((v,) + edge)) in bad.face_sets[3] for edge in combinations(other, 2))
        assert removed not in bad.face_sets[4]
        nonfacial.append((v, other))
    try:
        bad.check_flag_and_links()
    except AssertionError:
        rejected = True
    else:
        rejected = False
    assert rejected
    sphere = Sphere(cross_polytope_boundary())
    flags, untoggled = build_flag_table(sphere, toggle=False)
    assert len(components({i: set(ns) for i, ns in enumerate(untoggled)})) == 2
    wrong_link = cusp_surface(sphere.facets[0], toggle=False)
    assert wrong_link["components"] == 2 and wrong_link["euler"] == 4
    negative = {
        "stellar_subdivision_rejected_as_nonflag": rejected,
        "exhibited_nonfacial_link_three_cycles": len(nonfacial),
        "untoggled_components": 2,
        "untoggled_original_tetra_link": wrong_link,
        "untoggled_regina": verify_regina(regina, sphere, flags, untoggled, negative=True) if regina else "disabled",
    }
    result = {"examples": reports, "negative_controls": negative, "all_checks_passed": True}
    text = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
