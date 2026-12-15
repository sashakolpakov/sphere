"""Build the padded private beta fillings from their normalized ball and verify their links."""

from collections import Counter, defaultdict
from itertools import combinations

from verify_private_torus_fillings import native_template
from verify_relative_frontiers_of_ghost_packets import R, copy_piece, mate
from verify_single_rail_path_writes import polygon_stock


def beta_ball():
    old, new, modifications, _ = native_template("beta")
    columns = {41, 0, 1, 2, 3, 4, 11, 12}
    cells = {i for i in range(168) if i % 42 in columns} | set(range(168, 196))
    assert all(i in cells and mate(old, i, facet)[0] in cells for i, facet in modifications)
    ball, addresses, frontier = copy_piece(new, cells | set(range(old.size(), new.size())))
    assert ball.size() == 102 and ball.isValid() and ball.isOrientable()
    boundary, = ball.boundaryComponents()
    assert (boundary.eulerChar(), boundary.countTriangles()) == (2, 16)
    reduced = R.Triangulation3(ball)
    reduced.simplify()
    assert reduced.isBall()

    ends = {41: "A-", 4: "A+", 11: "B-", 12: "B+"}
    panels = defaultdict(dict)
    edges = defaultdict(Counter)
    corners = defaultdict(Counter)
    for original, facet in frontier:
        row, col = divmod(original, 42)
        role = ends[col]
        assert facet == (1 if role.endswith("-") else 3)
        panels[role][row] = (addresses[original], facet)
        tetrahedron = ball.tetrahedron(addresses[original])
        face_corners = [j for j in range(4) if j != facet]
        corners[role].update(tetrahedron.vertex(j).index() for j in face_corners)
        for a, b in combinations(face_corners, 2):
            edges[role][tetrahedron.edge(a, b).index()] += 1

    assert all(set(rows) == set(range(4)) for rows in panels.values())
    for role in panels:
        assert sorted(corners[role].values()) == [2, 2, 2, 2, 4]
        assert sorted(edges[role].values()) == [1] * 4 + [2] * 4
    tips = {next(v for v, n in marks.items() if n == 4) for marks in corners.values()}
    assert len(tips) == 4
    seams = defaultdict(list)
    for edge in ball.edges():
        sides = frozenset(role for role in panels if edges[role][edge.index()] == 1)
        if sides:
            seams[sides].append(edge)
    endpoints = {ball.tetrahedron(addresses[0]).vertex(c).index() for c in (0, 2)}
    assert len(endpoints) == 2
    expected = {("A+", "B-"): 1, ("A-", "B+"): 1, ("A-", "A+"): 3, ("B-", "B+"): 3}
    assert set(seams) == {frozenset(pair) for pair in expected}
    interiors = set()
    for pair, length in expected.items():
        path = seams[frozenset(pair)]
        assert len(path) == length
        valences = Counter(v.index() for edge in path for v in (edge.vertex(0), edge.vertex(1)))
        assert {v for v, val in valences.items() if val == 1} == endpoints
        inner = set(valences) - endpoints
        assert len(inner) == length - 1 and all(valences[v] == 2 for v in inner)
        assert interiors.isdisjoint(inner)
        interiors.update(inner)
    assert tips.isdisjoint(interiors | endpoints)

    # One surviving sector of the VU edge at each of the two numerical windows.
    sectors = [(addresses[2 * 42 + col], name) for col, name in [(0, "A"), (12, "B")]]
    return ball, panels, sectors


def expected_genus(permutation):
    size = len(permutation)
    partner = [0] * (2 * size)
    for i, target in enumerate(permutation):
        a, b = 2 * i, 2 * target + 1
        partner[a], partner[b] = b, a
    unseen = set(range(2 * size))
    cycles = 0
    while unseen:
        pos = next(iter(unseen))
        while pos in unseen:
            unseen.remove(pos)
            pos = (partner[pos] + 1) % (2 * size)
        cycles += 1
    assert (size + 1 - cycles) % 2 == 0
    return (size + 1 - cycles) // 2


def assemble(permutation, patch):
    size = len(permutation)
    assert size and sorted(permutation) == list(range(size))
    ball, panels, sectors = patch
    # The single spare column between B_j and A_(j+1) is C4 joined with one edge.
    gap, gap_ids, _ = copy_piece(polygon_stock(5), {row * 5 + 1 for row in range(4)})
    tri = R.Triangulation3()
    packet = []
    station = {}
    for i in range(size):
        packet.append(tri.size())
        for tet, name in sectors:
            station[tri.size() + tet] = i, name
        tri.insertTriangulation(ball)
    order = [0] * size
    for i, target in enumerate(permutation):
        order[target] = i

    def packet_port(site, role, row):
        tet, facet = panels[role][row]
        return tri.tetrahedron(packet[site] + tet), facet

    turn = R.Perm4(1, 3)
    for j, b in enumerate(order):
        offset = tri.size()
        tri.insertTriangulation(gap)
        for row in range(4):
            aplus, f = packet_port(j, "A+", row)
            bminus, g = packet_port(b, "B-", row)
            assert (f, g) == (3, 1)
            aplus.join(f, bminus, turn)
            bplus, f = packet_port(b, "B+", row)
            anext, g = packet_port((j + 1) % size, "A-", row)
            middle = tri.tetrahedron(offset + gap_ids[row * 5 + 1])
            bplus.join(f, middle, turn)
            middle.join(3, anext, turn)
    assert tri.size() == 106 * size
    assert tri.isValid() and tri.isOrientable() and tri.isConnected()
    genus = expected_genus(permutation)
    assert [v.linkEulerChar() for v in tri.vertices() if v.isIdeal()] == (
        [2 - 2 * genus] * 2 if genus else []
    )

    # The direct A+ ray labels the permutation orbit of its numerical station.
    actual_orbits = defaultdict(set)
    for j in range(size):
        direct, _ = packet_port(j, "A+", 0)
        numerical, _ = packet_port(j, "A+", 2)
        assert direct.vertex(1) == numerical.vertex(1)
        actual_orbits[direct.edge(0, 2).index()].add(j)
    expected_orbits = []
    remaining = set(range(size))
    while remaining:
        j = next(iter(remaining))
        orbit = set()
        while j in remaining:
            remaining.remove(j)
            orbit.add(j)
            j = permutation[j]
        expected_orbits.append(orbit)
    assert set(map(frozenset, actual_orbits.values())) == set(map(frozenset, expected_orbits))

    rail = tri.tetrahedron(next(iter(station))).edge(0, 2)
    visits = [station[em.simplex().index()] for em in rail.embeddings() if em.simplex().index() in station]
    expected = [entry for j, b in enumerate(order) for entry in ((j, "A"), (b, "B"))]
    assert len(visits) == len(expected)
    for ring in (visits, visits[::-1]):
        start = ring.index((0, "A"))
        if ring[start:] + ring[:start] == expected:
            break
    else:
        raise AssertionError("the surviving numerical circle has lost a packet or an order")
    return genus


if __name__ == "__main__":
    patch = beta_ball()
    print("The normalized 102-tetrahedron ball has four certified Q-to-D boundary paths.")
    for p in ([0], [0, 1, 2, 3], [1, 2, 0], [2, 5, 3, 0, 1, 4], [4, 5, 6, 7, 0, 1, 2, 3]):
        h = assemble(p, patch)
        print(f"{p} gives {106 * len(p)} tetrahedra, genus {h}, and the registered order.")
