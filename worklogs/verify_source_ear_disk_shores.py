"""Check polar disk shores and angular bridge costs in a raw source-variable ear sphere."""

import argparse
from collections import defaultdict, deque
from functools import partial
from itertools import pairwise

from verify_crossed_ear_portal import sphere_chart
from verify_mirrored_clock_disks import sides
from verify_mirrored_ear_unlink import (
    bisect_map,
    cap_word,
    chart,
    check_numerical_rail,
    ear_disk,
    face_index,
    front_cap,
    prepare_ear,
    q,
    switch_ears,
    true_edges,
)
from verify_printed_pair_on_private_radial_pages import local_move
from verify_repeated_radial_splices import cycle, link_data


def fixture(permutation, *, shared=False):
    b = len(permutation)
    assert sorted(permutation) == list(range(1, b + 1))
    heights = [b + 1, b + 2]
    for i, rank in enumerate(permutation):
        heights.extend((rank, b + 3 + i))
    p = len(heights)
    first_bank = [3 * (p - height) for height in heights]
    jobs = []
    for i, x in enumerate(first_bank):
        y = 6 * p + 6 * (p - 1 - i)
        jobs.extend(((x, y), (6 * p - 3 - first_bank[(i + 1) % p], y + 3)))
    if shared:
        jobs = [(2 * (x // 3), 4 * p + 1 + y - 6 * p) for x, y in jobs]
        roots = {root for pair in jobs for root in pair}
        rim = [q(i) for i in range(10 * p + 1)]
        guards = [q(i) for i in range(len(rim)) if i - 1 not in roots]
        faces = [tuple(q(root + i) for i in range(3)) for root in sorted(roots)]
        faces.extend(("H", a, b) for a, b in cycle(guards))
        tri, names = sphere_chart(rim, faces)
        return build_history(tri, names, len(rim), roots, jobs)
    return build_jobs(p, jobs)


def build_jobs(p, jobs):
    """Build the raw 12p-position ear sphere for the given ordered pairs of triple roots."""
    assert jobs and all(
        min(x, y) >= 0 and max(x, y) + 2 < 12 * p and x % 3 == y % 3 == 0
        for x, y in jobs
    )
    tri, names, _ = chart(4 * p)
    return build_history(tri, names, 12 * p, range(0, 12 * p, 3), jobs)


def build_history(tri, names, rim_size, roots, jobs):
    spent = set()
    for r, (x, y) in enumerate(jobs):
        if r:
            a, b = jobs[r - 1]
            left = range(x, a, -1) if a < x else range(x + 2, a + 2)
            right = range(b + 2, y + 1) if b < y else range(b, y + 1, -1)
            positions = [*left, *right]
        else:
            positions = range(x + 2, y + 1)
        path = [q(z) for z in positions if z - 1 not in roots or z in spent]
        for root in (x, y):
            names = prepare_ear(tri, names, tuple(q(root + i) for i in range(3)))
        tri, names = switch_ears(tri, names, q(x + 1), q(y + 1))
        names[f"h{r}"] = names["middle"]
        tri, names, names[f"z{r}"] = front_cap(
            tri, names, ("middle", *path), spent, roots=roots
        )
        start = tri.size()
        tri, names = cap_word(tri, names, "t", ("middle", q(x + 1)))
        for tag, offset in (("d0", 0), ("d1", 2), ("rear", 4)):
            names[f"{tag}_{r}"] = tri.tetrahedron(start + offset).vertex(0).index()
        spent.update((x + 1, y + 1))
    pairs = [(x + 1, y + 1) for x, y in jobs]
    check_numerical_rail(tri, names, rim_size, pairs, pairs[-1])
    return tri, names, jobs


def single_edge(tri, a, b):
    (edge,) = true_edges(tri, a, b)
    return edge.index()


def angular_chart(tri, guard, cut):
    """Cut the actual directions of the guard link by the indicated triangle traces."""
    link, inclusion, _ = link_data(tri, guard)
    rays = {}
    tiles = {}
    for triangle in link.triangles():
        i = triangle.index()
        tet = tri.tetrahedron(inclusion.simpImage(i))
        perm = inclusion.facetPerm(i)
        tiles[i] = tet, perm
        for k in range(3):
            rays[triangle.vertex(k).index()] = (
                tet.vertex(perm[k]).index(),
                tet.edge(perm[3], perm[k]).index(),
            )

    parent = {}

    def rep(item):
        while item in parent:
            item = parent[item]
        return item

    edges = []
    for e in link.edges():
        first, second = e.embeddings()
        a, b = first.simplex().index(), second.simplex().index()
        tet, perm = tiles[a]
        face = tet.triangle(perm[first.edge()]).index()
        u, v = (e.vertex(k).index() for k in (0, 1))
        if face not in cut:
            for end in (u, v):
                left, right = rep((a, end)), rep((b, end))
                if left != right:
                    parent[left] = right
        edges.append((a, b, u, v, face))
    graph = defaultdict(set)
    for a, b, u, v, face in edges:
        for tile in (a, b):
            x, y = rep((tile, u)), rep((tile, v))
            graph[x].add((y, face))
            graph[y].add((x, face))
    return {v: rays[v[1]] for v in graph}, graph


def t_disk_test(tri, names, jobs, red, one):
    pole, k = names["t"], names["k"]
    cuts = set()
    for x, _ in jobs:
        a, p, b = (names[q(x + i)] for i in range(3))
        faces = [one(pole, u, v) for u, v in ((a, p), (p, b), (b, a))]
        # Each of the three radial edges occurs exactly twice.
        incidences = defaultdict(int)
        for f in faces:
            for j in range(3):
                e = f.edge(j)
                if pole in {e.vertex(i).index() for i in (0, 1)}:
                    incidences[e.index()] += 1
        assert len(incidences) == 3 and set(incidences.values()) == {2}
        cuts.update(f.index() for f in faces)
    polar_sides = sides(tri, pole, cuts)
    outer = polar_sides[single_edge(tri, pole, k)]
    assert len(outer) == 1
    private = set()
    for r, (x, y) in enumerate(jobs):
        h, rear = names[f"h{r}"], names[f"rear_{r}"]
        chambers = {frozenset(polar_sides[e.index()]) for e in true_edges(tri, pole, h)}
        assert chambers == {
            frozenset(polar_sides[e.index()]) for e in true_edges(tri, pole, rear)
        }
        assert (
            len(chambers) == 2
            and frozenset(outer) in chambers
            and all(len(c) == 1 for c in chambers)
        )
        (inner,) = set.union(*(set(c) for c in chambers)) - outer
        assert inner not in private
        private.add(inner)
        for j in (0, 2):
            assert polar_sides[single_edge(tri, pole, names[q(x + j)])] == outer | {
                inner
            }
            assert polar_sides[single_edge(tri, pole, names[q(y + j)])] == outer
    assert set.union(*polar_sides.values()) == outer | private
    lengths = []
    lows = range(4, len(jobs) - 2, 4)
    for r in (s for i in lows for s in (i - 1, i)):
        for offset in (0, 2):
            vertices, graph = angular_chart(tri, names[q(jobs[r][0] + offset)], cuts)
            h = names[f"h{r}"]
            starts = [v for v, (mat, _) in vertices.items() if mat == h]
            todo = deque(starts)
            dist = dict.fromkeys(starts, 0)
            while todo:
                u = todo.popleft()
                if vertices[u][0] == k:
                    break
                for v, _ in graph[u]:
                    if vertices[v][0] not in red and v not in dist:
                        dist[v] = dist[u] + 1
                        todo.append(v)
            assert vertices[u][0] == k
            lengths.append(dist[u])
    return lengths


def bridge_test(tri, names, jobs, red, one):
    bridges = defaultdict(list)
    for r, (x, y) in enumerate(jobs):
        h = names[f"h{r}"]
        fs = {f.index() for f in ear_disk(one, names, r, x)}
        shore = sides(tri, h, fs)
        target = [shore[single_edge(tri, h, names[q(y + j)])] for j in (0, 2)]
        assert len(target[0]) == 1 and target[0] == target[1]
        for i, neighbour in ((0, x - 1), (2, x + 3)):
            if not 0 <= neighbour < 3 * len(jobs):
                continue
            g = names[q(x + i)]
            edge = single_edge(tri, g, names[q(neighbour)])
            rays, graph = angular_chart(tri, g, fs)
            h_points = [v for v, (mat, _) in rays.items() if mat == h]
            starts = set()
            polar = set()
            for u in h_points:
                for v, f in graph[u]:
                    mat = rays[v][0]
                    if f in fs or mat in red:
                        continue
                    face = tri.triangle(f)
                    (hg_other,) = (
                        face.edge(j).index()
                        for j in range(3)
                        if {face.edge(j).vertex(k).index() for k in (0, 1)} == {h, mat}
                    )
                    if shore[hg_other] == target[0]:
                        starts.add(v)
                    elif mat == names["t"]:
                        polar.add(v)
            for tag in ("k", "u", "v"):
                polar = {
                    w for v in polar for w, _ in graph[v] if rays[w][0] == names[tag]
                }
            assert polar
            assert all(rays[v][0] != names["t"] for v in starts)
            sectors = {f for v in starts for w, f in graph[v] if rays[w][1] == edge}
            assert sectors
            bridges[edge].append((r, sectors))

    costs = []
    for edge, ((r, first), (s, second)) in bridges.items():
        rim = [
            em.simplex().triangle(em.vertices()[3]).index()
            for em in tri.edge(edge).embeddings()
        ]
        assert len(set(rim)) == len(rim)
        at = {f: i for i, f in enumerate(rim)}
        distance = min(
            min((at[u] - at[v]) % len(rim), (at[v] - at[u]) % len(rim))
            for u in first
            for v in second
        )
        costs.append((min(r, s), max(r, s), distance))
    return sorted(costs)


def shared_guards(permutation):
    tri, names, jobs = fixture(permutation, shared=True)
    one = face_index(tri)
    pole = names["t"]
    red = {names[q(i)] for i in range(2 * len(jobs) + 1)}
    cuts = set()
    for root, _ in jobs:
        guards = [names[q(root + k)] for k in range(3)]
        cuts.update(one(pole, a, b).index() for a, b in cycle(guards))
    component = sides(tri, pole, cuts)
    outer = component[single_edge(tri, pole, names["k"])]
    order = sorted(range(len(jobs)), key=lambda i: jobs[i][0])
    lengths = []
    for r, s in pairwise(order):
        x, _ = jobs[r]
        shared, _ = jobs[s]
        assert shared == x + 2
        g = names[q(shared)]
        h, other = names[f"h{r}"], names[f"h{s}"]
        (edge,) = true_edges(tri, g, pole)
        rim = [
            em.simplex().vertex(em.vertices()[2]).index() for em in edge.embeddings()
        ]
        expect = [
            names[q(x + 1)],
            names["k"],
            names[q(shared + 1)],
            other,
            names[q(shared + 2)],
            names["H"],
            names[q(x)],
            h,
        ]
        assert len(rim) == 8
        assert any(
            rim == row[k:] + row[:k] for row in (expect, expect[::-1]) for k in range(8)
        )
        private = [
            next(
                group
                for e in true_edges(tri, pole, centre)
                if (group := component[e.index()]) != outer
            )
            for centre in (h, other)
        ]
        assert private[0].isdisjoint(private[1])
        assert component[edge.index()] == outer | private[0] | private[1]
        rays, graph = angular_chart(tri, g, cuts)
        todo = [v for v, (mat, _) in rays.items() if mat == h]
        dist = dict.fromkeys(todo, 0)
        for u in todo:
            if rays[u][0] == other:
                break
            for v, _ in graph[u]:
                if rays[v][0] not in red and v not in dist:
                    dist[v] = dist[u] + 1
                    todo.append(v)
        assert rays[u][0] == other
        lengths.append((min(r, s), max(r, s), dist[u]))
    print(
        "Shared source guards, tetrahedra, t chambers",
        tri.size(),
        len(set.union(*component.values())),
    )
    print("Adjacent h-to-h distances in each cut guard link", sorted(lengths))
    if permutation == [2, 3, 1]:
        costs = {(r, s): d for r, s, d in lengths}
        assert tri.size() == 1448 and costs[4, 8] == 6 and costs[4, 12] == 16


def polar_contacts(permutation):
    tri, names, jobs = fixture(permutation)
    for r, (x, _) in enumerate(jobs):
        (ray,) = true_edges(tri, names["t"], names[q(x)])
        tri, mapping, midpoint = bisect_map(tri, ray)
        names = {key: mapping[v] for key, v in names.items()}
        names[f"x{r}"] = midpoint
        for site, opposite in ((f"x{r}", "k"), ("k", "u"), ("u", "v")):
            face = face_index(tri)(names[site], names[q(x)], names[q(x + 1)])
            assert {
                em.simplex().vertex(em.face()).index() for em in face.embeddings()
            } == {names[f"h{r}"], names[opposite]}
            names = local_move(tri, names, partial(tri.pachner, face))
            assert names is not None

    one = face_index(tri)
    k, u, v = (names[tag] for tag in ("k", "u", "v"))
    for r, (a, b) in enumerate(jobs):
        x, g, tip = names[f"x{r}"], names[q(a)], names[q(a + 1)]
        h, guard = names[f"h{r}"], names[q(b)]
        original = {f.index() for f in ear_disk(one, names, r, a)}
        source_face = one(h, g, tip).index()
        first = one(h, g, x).index()
        second = one(h, tip, x).index()
        shifted = (original - {source_face}) | {first, second}
        dual_disk = {first, second, source_face}
        assert len(shifted) == 10
        shifted_shore = sides(tri, h, shifted)
        target = shifted_shore[single_edge(tri, h, guard)]
        assert len(target) == 1
        assert all(shifted_shore[single_edge(tri, h, z)] == target for z in (k, u, v))
        # The intrinsic h-to-target loop meets the spanning disk for (x,g,tip)
        # once at h. Its other two vertices do not belong to this three-face disk.
        source_shore = sides(tri, h, dual_disk)
        assert source_shore[single_edge(tri, h, guard)].isdisjoint(
            source_shore[single_edge(tri, h, v)]
        )
        assert single_edge(tri, guard, v) >= 0
        assert one(h, u, v)
        (spoke,) = true_edges(tri, x, tip)
        assert spoke.degree() == 3
        assert {
            frozenset(em.simplex().vertex(em.vertices()[i]).index() for i in (2, 3))
            for em in spoke.embeddings()
        } == {frozenset((names["t"], h)), frozenset((h, k)), frozenset((k, names["t"]))}
    print("Shifted disks, propagated numerical faces, nonzero linking tests", len(jobs))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("permutation", type=int, nargs="*", default=[2, 3, 1])
    parser.add_argument(
        "--shared", action="store_true", help="test source ears with shared guards"
    )
    parser.add_argument(
        "--polar", action="store_true", help="check the three polar flips per source"
    )
    args = parser.parse_args()
    permutation = args.permutation
    if args.polar:
        polar_contacts(permutation)
        return
    if args.shared:
        shared_guards(permutation)
        return
    tri, names, jobs = fixture(permutation)
    red = {names[q(i)] for i in range(3 * len(jobs))}
    one = face_index(tri)
    distances = t_disk_test(tri, names, jobs, red, one)
    bridges = bridge_test(tri, names, jobs, red, one)
    print("Rows, tetrahedra, source disks", permutation, tri.size(), len(jobs))
    print("Guard-link distances from h to k after the t-cone cuts", distances)
    print("Source-nine bridge costs (first row, second row, sectors)", bridges)
    if permutation == [2, 3, 1]:
        costs = {(r, s): d for r, s, d in bridges}
        assert (min(distances), max(distances)) == (8, 14)
        assert costs[4, 8] == 4 and costs[4, 12] == 14
        assert sum(d for _, _, d in bridges) == 62


if __name__ == "__main__":
    main()
