"""Signed integral linking of actual green bank gaps with each separated cap limb."""

from collections import defaultdict, deque
from fractions import Fraction
from itertools import pairwise, product

from verify_active_released_loop_caps import attach_and_register
from verify_green_slot_cap_side import upper_arm
from verify_released_disk_marked_bypass import bypass
from verify_sparse_rear_hub_reset import R, access_chart, contract, mark_vertices


def signed_edge(tet, start, end):
    local = R.Edge3.edgeNumber[start][end]
    return tet.edge(local).index(), 1 if tet.edgeMapping(local)[0] == start else -1


def boundary_vertices(mesh, edge_walk):
    return [
        (
            mesh.edge(i).vertex(int(s < 0)).index(),
            mesh.edge(i).vertex(int(s > 0)).index(),
        )
        for i, s in edge_walk
    ]


def is_closed(walk):
    return all(a[1] == b[0] for a, b in pairwise(walk + walk[:1]))


def dual_crossings(mesh, measuring):
    """Represent the push-off by an oriented walk in the dual graph."""
    carriers = []
    for i, sign in measuring:
        emb = mesh.edge(i).embedding(0)
        p = emb.vertices()
        carriers.append((emb.tetrahedron().index(), p[int(sign < 0)], p[int(sign > 0)]))
    crossings = defaultdict(int)
    for (i, _, end), (j, begin, _) in pairwise(carriers + carriers[:1]):
        assert mesh.tetrahedron(i).vertex(end) == mesh.tetrahedron(j).vertex(begin)
        start, goal = (i, end), (j, begin)
        prev, todo = {start: None}, deque([start])
        while goal not in prev:
            here, vertex = todo.popleft()
            tet = mesh.tetrahedron(here)
            for facet in range(4):
                if facet == vertex:
                    continue
                dest = (
                    tet.adjacentTetrahedron(facet).index(),
                    tet.adjacentGluing(facet)[vertex],
                )
                if dest not in prev:
                    prev[dest] = (here, vertex), facet
                    todo.append(dest)
        at = goal
        while at != start:
            at, facet = prev[at]
            tet = mesh.tetrahedron(at[0])
            face = tet.triangle(facet)
            crossings[face.index()] -= (
                tet.orientation() * tet.triangleMapping(facet).sign()
            )
    return crossings


def linking_cochain(mesh, measuring):
    """Solve dq = intersection with the pushed-off measuring walk, in the tree gauge, using exact fractions."""
    assert is_closed(boundary_vertices(mesh, measuring))
    crossings = dual_crossings(mesh, measuring)
    parent = list(range(mesh.countVertices()))

    def root(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    tree = set()
    for edge in mesh.edges():
        a, b = (root(edge.vertex(k).index()) for k in (0, 1))
        if a != b:
            parent[a] = b
            tree.add(edge.index())

    pivots = {}
    for face in mesh.triangles():
        row = {}
        for k in range(3):
            i = face.edge(k).index()
            if i not in tree:
                row[i] = row.get(i, 0) + face.edgeMapping(k).sign()
                if not row[i]:
                    del row[i]
        rhs = crossings[face.index()]
        while row:
            leading = min(row)
            factor = row.pop(leading)
            if leading not in pivots:
                pivots[leading] = (
                    {i: Fraction(x, factor) for i, x in row.items()},
                    Fraction(rhs, factor),
                )
                break
            other, value = pivots[leading]
            rhs = rhs - factor * value
            for i, x in other.items():
                row[i] = row.get(i, 0) - factor * x
                if not row[i]:
                    del row[i]
        else:
            assert rhs == 0
    result = {}
    for i, (row, rhs) in sorted(pivots.items(), reverse=True):
        result[i] = rhs - sum(a * result.get(j, 0) for j, a in row.items())
    for face in mesh.triangles():
        coboundary = sum(
            face.edgeMapping(k).sign() * result.get(face.edge(k).index(), 0)
            for k in range(3)
        )
        assert (coboundary - crossings[face.index()]) == 0
    assert all(v.denominator == 1 for v in result.values())
    return result


def outside_path(mesh, start, goal, outside):
    graph = defaultdict(list)
    for i in outside:
        tet = mesh.tetrahedron(i)
        for a, b in product(range(4), repeat=2):
            if a != b:
                graph[tet.vertex(a).index()].append(
                    (tet.vertex(b).index(), signed_edge(tet, a, b))
                )
    prev, todo = {start: None}, deque([start])
    while goal not in prev:
        vertex = todo.popleft()
        for nxt, edge in graph[vertex]:
            if nxt not in prev:
                prev[nxt] = vertex, edge
                todo.append(nxt)
    at, rev = goal, []
    while at != start:
        at, edge = prev[at]
        rev.append(edge)
    return rev[::-1]


def run(n, green, exit_index, anchor=4, private_tip=5, reference=None, corridor=None):
    boundary = []

    def closure(mesh, fixed):
        boundary.append(mesh.size())
        return attach_and_register(mesh, fixed)

    source, disk, fixed, arms = access_chart(
        n, green, finish=closure, private_anchor=anchor, private_tip=private_tip
    )
    upper = upper_arm(source, disk, arms)
    mesh, merged, mark_ids, kept = bypass(
        R.Triangulation3(source),
        disk,
        fixed,
        arms,
        rear_pillow=False,
        exit_index=exit_index,
    )
    rows = {i: mesh.tetrahedron(j) for i, j in kept.items()}
    names = {t.description(): t.index() for t in source.tetrahedra() if t.description()}

    def row(name):
        return rows[names[name]]

    target_faces = [source.tetrahedron(i).triangle(k) for i, k in disk]
    target_edges = {face.edge(j).index() for face in target_faces for j in range(3)}
    for i in range(2, 6):
        before = {
            source.tetrahedron(names[f"{family} {i}"]).edge(5).index()
            for family in ("front", "rear", "mount")
        }
        assert len(before) == 1 and before <= target_edges
        assert row(f"rear {i}").edge(5) == row(f"mount {i}").edge(5)
        assert row(f"rear {i}").edge(5) != row(f"front {i}").edge(5)

    def corridor_length(blocked_faces=()):
        forbidden = {
            row(f"{family} {i}").index()
            for family in ("front", "rear")
            for i in range(n)
            if i not in {1, 2, 3, 4, 5, 6, green - 1, green}
        }
        end_stars = [
            {
                emb.tetrahedron().index()
                for i in range(2, 6)
                for emb in row(f"{family} {i}").edge(5).embeddings()
            }
            - forbidden
            for family in ("front", "rear")
        ]
        todo = deque(end_stars[0])
        distance = {i: 1 for i in todo}
        while todo:
            before = todo.popleft()
            if before in end_stars[1]:
                return distance[before]
            tet = mesh.tetrahedron(before)
            for face in range(4):
                if tet.triangle(face).index() in blocked_faces:
                    continue
                other = tet.adjacentTetrahedron(face).index()
                if other not in forbidden and other not in distance:
                    distance[other] = distance[before] + 1
                    todo.append(other)
        raise ValueError("No face path between the private edge stars")

    if corridor is not None:
        assert corridor_length() == 5

    def endpoints(edge):
        return {edge.vertex(k).index() for k in (0, 1)}

    marks = [mesh.edge(i) for i in mark_ids]
    z, w = [row("rear 8").vertex(k).index() for k in (0, 1)]
    (terminal,) = endpoints(merged) - {z}
    (axis,) = [e for e in mesh.edges() if endpoints(e) == {w, terminal}]
    marks, rows = contract(mesh, axis, marks, rows)
    sides = {row(f"rear {i}").edge(0).index() for i in (8, green + 1)}
    opposite = [
        {
            em.tetrahedron().vertex(em.vertices()[k]).index()
            for em in mesh.edge(e).embeddings()
            for k in (2, 3)
        }
        for e in sides
    ]
    allowed = set.intersection(*opposite) & set(mark_vertices(marks))
    w = row("rear 8").vertex(1).index()
    (reset,) = [
        e
        for e in mesh.edges()
        if w in endpoints(e) and endpoints(e) & allowed and e.degree() == 4
    ]
    if corridor is not None:
        assert corridor_length() == 9
        z = row("rear 8").vertex(0).index()
        merger = {
            emb.tetrahedron().triangle(emb.vertices()[5 - k]).index()
            for emb in reset.embeddings()
            for k in (2, 3)
            if emb.tetrahedron().vertex(emb.vertices()[k]).index() == z
        }
        assert len(merger) == 2 and corridor_length(merger) == corridor
    marks, rows = contract(mesh, reset, marks, rows)
    if corridor is not None:
        assert corridor_length() == corridor
    z, w = [row("rear 8").vertex(k).index() for k in (0, 1)]
    trail = mark_vertices(marks)
    assert w in trail and z not in trail

    def old_corner(vertex):
        choices = {
            rows[t.index()].vertex(k).index()
            for t in source.tetrahedra()
            if t.index() in rows
            for k in range(4)
            if t.vertex(k) == vertex
        }
        (result,) = choices
        return result

    i, cap_corner, arm_corner = arms[upper]
    upper_tip = old_corner(source.tetrahedron(i).vertex(arm_corner))
    last_prism_cell = source.tetrahedron(i).adjacentTetrahedron(cap_corner)
    outer_apex = old_corner(last_prism_cell.vertex(3))
    outside = sorted(t.index() for i, t in rows.items() if i >= boundary[0])
    if reference is None:
        reference = n - 2
    reference_slot = row(f"rear {reference}").vertex(2).index()
    common = outside_path(mesh, outer_apex, reference_slot, outside)
    common.append(signed_edge(row(f"rear {reference}"), 2, 1))

    def limb(target):
        split = trail.index(w)
        if target == trail[0]:
            chosen, vertices = marks[:split][::-1], trail[: split + 1][::-1]
        else:
            assert target == trail[-1]
            chosen, vertices = marks[split:], trail[split:]
        route = [
            (e.index(), 1 if e.vertex(0).index() == v else -1)
            for e, v in zip(chosen, vertices)
        ]
        lead = outside_path(mesh, target, outer_apex, outside)
        assert len(lead) == 1
        return route + lead + common

    def gap(x, y, incoming_x, incoming_y):
        def radial(i, incoming):
            return (row(f"front {i - 1}"), 3) if incoming else (row(f"front {i}"), 2)

        tx, ix = radial(x, incoming_x)
        ty, iy = radial(y, incoming_y)
        return [
            signed_edge(ty, iy, 1),
            signed_edge(tx, 1, ix),
            *(signed_edge(row(f"mount {i}"), 2, 3) for i in range(x, y)),
        ]

    # Incoming and outgoing at the active port are two true directions.
    # Each shares a true triangle with the physically installed green spoke.
    spoke = row("green final bank").edge(R.Edge3.edgeNumber[0][1])
    radials = [
        row(f"front {green - 1}").edge(R.Edge3.edgeNumber[1][3]),
        row(f"front {green}").edge(R.Edge3.edgeNumber[1][2]),
    ]
    assert radials[0] != radials[1]
    for radial in radials:
        faces = {
            face.index()
            for em in radial.embeddings()
            for k in (2, 3)
            if (face := em.tetrahedron().triangle(em.vertices()[k]))
            if any(face.edge(j) == spoke for j in range(3))
        }
        assert len(faces) == 1

    gaps = [
        (green - 3, green - 1),
        (green - 1, green),
        (green, green + 1),
        (green - 1, green + 1),
        (green + 1, green + 3),
    ]
    cuffs = [
        [signed_edge(row(f"{family} {i}"), 2, 3) for i in range(2, 6)]
        for family in ("front", "rear")
    ]
    cuff_vertices = []
    for cycle in cuffs:
        pairs = boundary_vertices(mesh, cycle)
        assert is_closed(pairs)
        cuff_vertices.append({v for pair in pairs for v in pair})
    assert cuff_vertices[0].isdisjoint(cuff_vertices[1])
    assert all(len(s) == 4 and s.isdisjoint({z, w}) for s in cuff_vertices)
    assert any(spoke.vertex(k).index() in cuff_vertices[0] for k in (0, 1))
    red_name = next(name for name in names if name.startswith("archived red"))
    private_corner = int(red_name.split()[-1])
    assert row(red_name).vertex(private_corner).index() in cuff_vertices[1]
    for tet in mesh.tetrahedra():
        vertices = {tet.vertex(k).index() for k in range(4)}
        assert not all(vertices & sites for sites in cuff_vertices)
    front_linking = linking_cochain(mesh, cuffs[0])
    assert sum(s * front_linking.get(e, 0) for e, s in cuffs[1]) == 0
    pairing = []
    (lower_tip,) = {trail[0], trail[-1]} - {upper_tip}
    for target in (upper_tip, lower_tip):
        cycle = limb(target)
        occupied = {v for pair in boundary_vertices(mesh, cycle) for v in pair}
        cochain = linking_cochain(mesh, cycle)
        assert not any(occupied & sites for sites in cuff_vertices)
        pairing.append([sum(s * cochain.get(e, 0) for e, s in loop) for loop in cuffs])
        table = []
        for x, y in gaps:
            values = []
            for incoming_x, incoming_y in product((True, False), repeat=2):
                walk = gap(x, y, incoming_x, incoming_y)
                vertices = boundary_vertices(mesh, walk)
                assert is_closed(vertices)
                assert not occupied & {v for pair in vertices for v in pair}
                values.append(sum(sign * cochain.get(e, 0) for e, sign in walk))
            table.append(values)
        u = table[3][0]
        assert abs(u) == int(target == upper_tip)
        assert table == [[0] * 4, [0, u, 0, u], [u, u, 0, 0], [u] * 4, [0] * 4]
        if target == upper_tip:
            green_unit = u
    assert pairing == [[-green_unit, 0], [0, green_unit]]


if __name__ == "__main__":
    jobs = [
        (24, 12, side, a, b)
        for side in (0, 1)
        for a in range(1, 8)
        for b in range(2, 7)
    ] + [
        (n, g, side, 4, 5) for n, g in ((36, 17), (40, 27), (64, 32)) for side in (0, 1)
    ]
    for job in jobs:
        run(*job)
    run(24, 12, 0, reference=0, corridor=10)
    run(64, 32, 0, corridor=30)
    run(128, 64, 0, corridor=62)
    run(24, 12, 1, reference=0)
    print(
        f"Both cap limbs and all signed bank-gap tests passed in {len(jobs) + 1} different closed charts, with three corridor inventories."
    )
