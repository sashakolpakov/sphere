"""Test the two scar flags in the class-two quotient of each knot-pair complement."""

from argparse import ArgumentParser
from collections import defaultdict, deque
from itertools import combinations, pairwise

from verify_mirrored_clock_disks import outer_disk
from verify_mirrored_ear_unlink import (
    cycle,
    disk_orientation,
    face_index,
    fixture,
    knot_vertices,
    q,
    split_hub,
    true_edges,
)


def linear_solution(equations, variables):
    """Bitwise simultaneous right-hand sides, with all free variables set to zero."""
    pivots = {}
    for mask, value in equations:
        while mask:
            high = mask.bit_length() - 1
            if high not in pivots:
                pivots[high] = (mask, value)
                break
            other, rhs = pivots[high]
            mask ^= other
            value ^= rhs
        else:
            assert value == 0, "inconsistent dual-edge equations"
    solution = [0] * variables
    for high, (mask, value) in sorted(pivots.items()):
        mask ^= 1 << high
        while mask:
            bit = mask & -mask
            value ^= solution[bit.bit_length() - 1]
            mask ^= bit
        solution[high] = value
    return solution


def edge_meridian(edge):
    """Traverse one meridian using incident tetrahedron and outgoing-facet flags."""
    em = edge.embedding(0)
    order = em.vertices()
    start = (em.simplex(), order[2], order[3])
    tet, incoming, out = start
    steps = []
    for _ in range(edge.degree()):
        assert tet.edge(*(i for i in range(4) if i not in (incoming, out))) == edge
        steps.append((tet.index(), out))
        gluing = tet.adjacentGluing(out)
        tet, incoming, out = tet.adjacentTetrahedron(out), gluing[out], gluing[incoming]
    assert (tet, incoming, out) == start
    return steps


def corner_path(tri, start, goal, order):
    """Join two corner flags through the link of their common material vertex."""
    queue = deque([start])
    parent = {start: None}
    while goal not in parent:
        cell, corner = queue.popleft()
        tet = tri.tetrahedron(cell)
        for f in order:
            if f == corner:
                continue
            new = (tet.adjacentTetrahedron(f).index(), tet.adjacentGluing(f)[corner])
            if new not in parent:
                parent[new] = ((cell, corner), (cell, f))
                queue.append(new)
    steps = []
    while goal != start:
        goal, step = parent[goal]
        steps.append(step)
    return steps[::-1]


def lift_route(tri, route, offset, order):
    flags = []
    for a, b, edge in route:
        em = edge.embedding(offset % edge.degree())
        tet, p = em.simplex(), em.vertices()
        x, y = p[0], p[1]
        if tet.vertex(x).index() != a:
            x, y = y, x
        assert (tet.vertex(x).index(), tet.vertex(y).index()) == (a, b)
        flags.append((tet.index(), x, y))
    em = tri.vertex(route[0][0]).embedding(0)
    base = (em.simplex().index(), em.vertex())
    whisker = corner_path(tri, base, flags[0][:2], order)
    interior = []
    for (u, _, x), (v, y, _) in cycle(flags):
        interior.extend(corner_path(tri, (u, x), (v, y), order))
    return whisker, interior


def central_term(path, a, b):
    """Upper right entry with each positively oriented edge assigned (a,b,0)."""
    x = z = 0
    for face, reverse in path:
        z ^= (x ^ (reverse & a[face])) & b[face]
        x ^= a[face]
    return z


class Holonomy:
    def __init__(self, tri, knots, pairs=None):
        faces = tri.countTriangles()
        self.crossing = {
            (em.simplex().index(), em.face()): (f.index(), reverse)
            for f in tri.triangles()
            for reverse, em in enumerate(f.embeddings())
        }
        cycles = [
            [self.crossing[step] for step in edge_meridian(edge)]
            for edge in tri.edges()
        ]
        masks = []
        for path in cycles:
            mask = 0
            for face, _ in path:
                mask ^= 1 << face
            masks.append(mask)
        # The mod-two derivative around edge e is its vector of knot memberships.
        membership = [0] * tri.countEdges()
        for index, knot in enumerate(knots):
            for _, _, edge in knot:
                assert membership[edge.index()] == 0
                membership[edge.index()] = 1 << index
        abelian = linear_solution(zip(masks, membership, strict=True), faces)
        self.labels = {}
        if pairs is None:
            pairs = combinations(range(len(knots)), 2)
        for i, j in pairs:
            a = [v >> i & 1 for v in abelian]
            b = [v >> j & 1 for v in abelian]
            excluded = (1 << i) | (1 << j)
            z = linear_solution(
                (
                    (mask, central_term(path, a, b))
                    for mask, path, bits in zip(masks, cycles, membership, strict=True)
                    if not bits & excluded
                ),
                faces,
            )
            self.labels[i, j] = a, b, z
            for path, bits in zip(cycles, membership, strict=True):
                x, y, c = self.evaluate(path, (i, j))
                assert (x, y) == (bits >> i & 1, bits >> j & 1)
                assert x or y or c == 0

    def evaluate(self, path, pair):
        a, b, z = self.labels[pair]
        x = y = c = 0
        for f, reverse in path:
            c ^= z[f] ^ ((x ^ (reverse & a[f])) & b[f])
            x ^= a[f]
            y ^= b[f]
        return x, y, c

    def based(self, whisker, interior):
        arm = [self.crossing[step] for step in whisker]
        path = [self.crossing[step] for step in interior]
        return arm + path + [(f, 1 - d) for f, d in reversed(arm)]


def knot_and_scar(tri, names, one, jobs, row):
    vertices = knot_vertices(names, jobs, row, f"k{row}")
    knot = []
    for a, b in cycle(vertices):
        edges = true_edges(tri, a, b)
        if len(edges) > 1:
            assert (a, b) == (vertices[2], vertices[3])
            face = one(a, b, names[q(jobs[row - 1][1] + 2)])
            edges = [e for e in edges if any(e == face.edge(k) for k in range(3))]
        (edge,) = edges
        knot.append((a, b, edge))
    corners = [
        names[role]
        for role in (
            "t",
            f"rear_{row - 1}",
            q(jobs[row - 1][1] + 1),
            f"w{row}",
            f"h{row}",
            f"rear_{row}",
        )
    ]
    sides = [(a, b, true_edges(tri, a, b)) for a, b in cycle(corners)]
    assert [len(es) for _, _, es in sides] == [2, 1, 1, 1, 1, 2]
    scar = [
        [(a, b, edges[g if len(edges) == 2 else 0]) for a, b, edges in sides]
        for g in range(2)
    ]
    return knot, scar


def scar_detours(tri, names, jobs, row, scar, one):
    """An arc of the normalized scar avoiding the two knot contacts and their Whitney disk."""
    faces, rim = outer_disk(tri, names, jobs, row)
    signs = disk_orientation(
        [tri.triangle(i) for i in faces], names[rim[0]], names[rim[1]]
    )
    rays = []
    for r in (row - 1, row):
        rear = names[f"rear_{r}"]
        face = one(rear, names[f"h{r}"], names[f"d0_{r}"])
        side = {}
        for em in face.embeddings():
            cell = em.simplex()
            assert cell.vertex(em.face()).index() == names["t"]
            (corner,) = (i for i in range(4) if cell.vertex(i).index() == rear)
            sign = signs[face.index()] * cell.orientation() * em.vertices().sign()
            side[sign] = cell.edge(corner, em.face()).index()
        assert set(side) == {-1, 1}
        rays.append(side)
    for route in scar:
        assert any(
            route[0][2].index() == rays[0][s] and route[-1][2].index() == rays[1][s]
            for s in (-1, 1)
        )
    m = names["m"]
    target_sides = set()
    fingerprint = {m, names[f"w{row}"], names[f"h{row}"]}
    for i in faces:
        face = tri.triangle(i)
        if {face.vertex(k).index() for k in range(3)} == fingerprint:
            for em in face.embeddings():
                cell = em.simplex()
                if cell.vertex(em.face()).index() == names[f"z{row}C"]:
                    target_sides.add(
                        signs[i] * cell.orientation() * em.vertices().sign()
                    )
    (target_side,) = target_sides
    (target_flag,) = (
        g
        for g, route in enumerate(scar)
        if route[-1][2].index() == rays[1][target_side]
    )
    adjacency = defaultdict(set)
    disk_edges = set()
    for i in faces:
        face = tri.triangle(i)
        disk_edges.update(face.edge(k).index() for k in range(3))
        for k in range(3):
            if face.vertex(k).index() == m:
                a, b = (face.edge(j).index() for j in range(3) if j != k)
                adjacency[a].add(b)
                adjacency[b].add(a)
    v = [
        names[f"rear_{row - 1}"],
        names[f"h{row - 1}"],
        m,
        names[q(jobs[row][0] + 1)],
        names[f"rear_{row}"],
    ]
    choices = [
        [e for e in true_edges(tri, a, b) if e.index() in disk_edges]
        for a, b in pairwise(v)
    ]
    assert [len(es) for es in choices] == [1, 2, 2, 1]
    a = choices[1][0]
    component, todo = {a.index()}, [a.index()]
    for e in todo:
        new = adjacency[e] - component
        component.update(new)
        todo.extend(new)
    assert len(component) == 8
    (b,) = [e for e in choices[2] if e.index() in component]
    path = list(zip(v, v[1:], [choices[0][0], a, b, choices[3][0]]))
    return [[route[0], *path, route[-1]] for route in scar], target_flag


def based_knot(tri, names, jobs, row, knot):
    start, guard = names["t"], names[q(jobs[row][1] + 2)]
    (edge,) = true_edges(tri, start, guard)
    (i,) = [i for i, (a, _, _) in enumerate(knot) if a == guard]
    return [(start, guard, edge), *knot[i:], *knot[:i], (guard, start, edge)]


def red_model(tri, names, lows, knots):
    lobes = []
    for row in lows:
        vertices = [names[f"z{i}C"] for i in range(row - 1, row + 3)]
        lobe = []
        for a, b in cycle(vertices):
            (edge,) = true_edges(tri, a, b)
            lobe.append((a, b, edge))
        lobes.append(lobe)
    n = len(lows)
    # Own knot and own lobe have linking one. The flat lifts here are for foreign knots.
    pairs = [(i, n + j) for i in range(n) for j in range(n) if i != j]
    return Holonomy(tri, [*knots, *lobes], pairs)


def check(permutation):
    tri, names, jobs, lows = fixture(permutation, full_target_runs=True)
    tri, names = split_hub(tri, names, jobs, lows)
    one = face_index(tri)
    knots, scars = zip(*(knot_and_scar(tri, names, one, jobs, row) for row in lows))
    vertex_sets = [{a for a, _, _ in knot} for knot in knots]
    assert sum(map(len, vertex_sets)) == len(set.union(*vertex_sets))
    holonomy = Holonomy(tri, knots)
    red = red_model(tri, names, lows, knots)
    for r, scar in enumerate(scars):
        detours, target = scar_detours(tri, names, jobs, lows[r], scar, one)
        backbone = based_knot(tri, names, jobs, lows[r], knots[r])
        comparison = red.based(*lift_route(tri, backbone, 0, (0, 1, 2, 3)))
        for g, route in enumerate(detours):
            assert {a for a, _, _ in route}.isdisjoint(set.union(*vertex_sets))
            path = holonomy.based(*lift_route(tri, route, 0, (0, 1, 2, 3)))
            assert all(
                holonomy.evaluate(path, pair) == (0, 0, 0) for pair in holonomy.labels
            )
            for i in range(len(lows)):
                if i == r:
                    continue
                pair = (i, len(lows) + r)
                expected = red.evaluate(comparison, pair)
                assert expected[:2] == (0, 1)
                assert red.evaluate(path, pair) == (
                    expected if g == target else (0, 0, 0)
                )
        odd = []
        for route in scar:
            answers = {0: set(), 1: set()}
            for offset in range(4):
                for order in ((0, 1, 2, 3), (3, 2, 1, 0)):
                    path = holonomy.based(*lift_route(tri, route, offset, order))
                    values = [holonomy.evaluate(path, pair) for pair in holonomy.labels]
                    parity = next(
                        v[pair.index(r)]
                        for v, pair in zip(values, holonomy.labels)
                        if r in pair
                    )
                    for pair, (a, b, c) in zip(holonomy.labels, values, strict=True):
                        assert (a, b) == (
                            parity * (pair[0] == r),
                            parity * (pair[1] == r),
                        )
                        if not parity or r not in pair:
                            assert c == 0
                    answers[parity].add(tuple(c for a, b, c in values))
            assert len(answers[0]) == len(answers[1]) == 1, (r, answers)
            odd.append(next(iter(answers[1])))
        difference = [a ^ b for a, b in zip(*odd, strict=True)]
        rows_seen = []
        for pair, bit in zip(holonomy.labels, difference, strict=True):
            other = next((k for k in pair if k != r), None)
            expected = r in pair and other < r and permutation[other] > permutation[r]
            assert bit == expected, (permutation, lows[r], pair, bit, expected)
            if bit:
                rows_seen.append(lows[other])
        print(
            f"Row {lows[r]} odd differential {rows_seen}; target flag {target}, "
            "both shore comparisons trivial",
            flush=True,
        )


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("heights", nargs="*", type=int, default=[2, 3, 1])
    heights = parser.parse_args().heights
    assert len(heights) >= 2 and sorted(heights) == list(range(1, len(heights) + 1))
    check(heights)
