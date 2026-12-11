"""Native two-flap weld, link split, octahedral diagonal change and hub collapse."""

from dataclasses import dataclass

from verify_doubled_fan_pair_merger import R


@dataclass
class State:
    tri: object
    active: list
    clocks: list


def glue(tri, left, right):
    i, a = left
    j, b = right
    mapping = R.Perm4(*(b[a.index(c)] for c in range(4)))
    tri.tetrahedron(i).join(a[3], tri.tetrahedron(j), mapping)


def across(tri, flag, face):
    i, frame = flag
    t = tri.tetrahedron(i)
    p = t.adjacentGluing(face)
    return t.adjacentTetrahedron(face).index(), tuple(p[c] for c in frame)


def walks(tri, root):
    flag = root
    result = []
    while True:
        result.append(flag)
        i, (u, v, x, y) = flag
        flag = across(tri, (i, (u, v, y, x)), x)
        if flag == root:
            return result
        assert len(result) <= 24 * tri.size()


def station(tri, flag):
    i, order = flag
    return tri.tetrahedron(i).vertex(order[2]).index()


def shift(flag, offset):
    return flag[0] + offset, flag[1]


def seed(d):
    assert d >= 3
    tri = R.Triangulation3()
    rings = [[tri.newTetrahedron() for _ in range(d)] for _ in range(3)]
    for j in range(d):
        for ring in rings:
            ring[j].join(2, ring[(j + 1) % d], R.Perm4(2, 3))
        sector, upper, lower = (ring[j] for ring in rings)
        sector.join(1, upper, R.Perm4())
        sector.join(0, lower, R.Perm4(0, 1))
        upper.join(0, lower, R.Perm4())
    frame = (0, 1, 2, 3)
    return State(tri, [(rings[0][0].index(), frame)], [(rings[2][0].index(), frame)])


def port_banks(tri, flag):
    """The two outside tetrahedra along the named triangle, in the same frame."""
    return flag, across(tri, flag, flag[1][3])


def clock_partition(tri, clocks):
    parts = {}
    for owner, root in enumerate(clocks):
        for j, flag in enumerate(walks(tri, root)):
            parts.setdefault(station(tri, flag), set()).add((owner, j))
    return {frozenset(part) for part in parts.values()}


def weld(left, right, choices):
    tri = R.Triangulation3()
    n_left = left.tri.size()
    tri.insertTriangulation(left.tri)
    tri.insertTriangulation(right.tri)
    old_n = tri.size()
    clocks = left.clocks + [shift(c, n_left) for c in right.clocks]
    groups = (left.active, [shift(c, n_left) for c in right.active])
    selected, other_roots = [], []
    for group, (which, y, x) in zip(groups, choices, strict=True):
        ring = walks(tri, group[which])
        assert 0 <= y < len(ring) and 0 <= x < len(ring) and y != x
        assert station(tri, ring[y]) != station(tri, ring[x])
        other_roots.extend(flag for j, flag in enumerate(group) if j != which)
        selected.append((ring[y], ring[x]))

    # Keep the expected update on the original clock-indexed station classes.
    old_parts = {}
    for j, root in enumerate(clocks):
        for k, flag in enumerate(walks(tri, root)):
            old_parts.setdefault(station(tri, flag), set()).add((j, k))
    for a, b in zip(*selected, strict=True):
        old_parts[station(tri, a)].update(old_parts.pop(station(tri, b)))
    expected = {frozenset(part) for part in old_parts.values()}

    uv = [[port_banks(tri, flag) for flag in row] for row in selected]
    uw = []
    for row in selected:
        back = []
        for flag in row:
            # Across the u,station,station face, v is replaced by the donor hub w.
            back.append(port_banks(tri, across(tri, flag, flag[1][1])))
        uw.append(back)

    for row in uv:
        for plus, _ in row:
            tri.tetrahedron(plus[0]).unjoin(plus[1][3])
    balls = tri.triangulateComponents()
    assert len(balls) == 2 and all(ball.isBall() for ball in balls)
    for left_banks, right_banks in zip(*uv, strict=True):
        for a, b in zip(left_banks, right_banks, strict=True):
            glue(tri, a, b)
    assert tri.isSphere()

    # Split u along the literal cycle w_A,x,w_B,y in its link.
    boundary = {}
    for g, row in enumerate(uw):
        for k, (following, preceding) in enumerate(row):
            tri.tetrahedron(following[0]).unjoin(following[1][3])
            hub, tip = ('a', 'b')[g], ('y', 'x')[k]
            boundary[hub, tip, k] = following
            boundary[hub, tip, 1 - k] = preceding
    central = []
    ring = ('a', 'x', 'b', 'y')
    for _ in ring:
        central.append(tri.newTetrahedron())
    for j, t in enumerate(central):
        t.join(2, central[(j + 1) % 4], R.Perm4(2, 3))
        ends = (ring[j], ring[(j + 1) % 4])
        hub = next(s for s in ends if s in ('a', 'b'))
        tip = next(s for s in ends if s in ('x', 'y'))
        for side in (0, 1):
            order = side, 2 + ends.index(hub), 2 + ends.index(tip), 1 - side
            glue(tri, (t.index(), order), boundary[hub, tip, side])
    assert tri.isSphere() and tri.size() == old_n + 4

    def hub_vertices(source):
        return {
            source.tetrahedron(flag[0]).vertex(flag[1][1]).index()
            for row in uw for flag, _ in row
        }

    # Ask Regina to perform the octahedral 4-4; select the w_A--w_B diagonal.
    axis = central[0].edge(R.Edge3.edgeNumber[0][1]).index()
    for direction in (0, 1):
        candidate = R.Triangulation3(tri)
        assert candidate.fourFourMove(candidate.edge(axis), direction)
        hubs = hub_vertices(candidate)
        matches = [e for e in candidate.edges()
                   if {e.vertex(j).index() for j in (0, 1)} == hubs]
        if matches:
            (edge,) = matches
            break
    else:
        raise AssertionError("missing alternative hub diagonal")
    assert edge.degree() == 4 and candidate.hasCollapseEdge(edge)
    assert candidate.collapseEdge(edge)
    assert candidate.isValid() and candidate.isClosed() and candidate.isSphere()
    assert candidate.size() == old_n
    assert len(hub_vertices(candidate)) == 1

    # These two banks at the first donor's y now begin its two rich daughter rims.
    daughters = list(uv[0][0])
    active = other_roots + daughters
    for root in active:
        upper = across(candidate, root, root[1][1])
        lower_walk = walks(candidate, root)
        upper_walk = walks(candidate, upper)
        assert [station(candidate, f) for f in lower_walk] == [
            station(candidate, f) for f in upper_walk
        ]
    assert clock_partition(candidate, clocks) == expected
    return State(candidate, active, clocks)


def relabel_and_read(state):
    original = clock_partition(state.tri, state.clocks)
    tri = R.Triangulation3(state.tri)
    relabelling = tri.randomiseLabelling(False)
    clocks = [(relabelling.simpImage(i), tuple(relabelling.facetPerm(i)[x] for x in f))
              for i, f in state.clocks]
    assert clock_partition(tri, clocks) == original
    return original


def main():
    for ds, ps in (((3, 3), (1, 1)), ((7, 9), (3, 6)), ((11, 13), (1, 2)), ((10, 24), (8, 12))):
        s = weld(seed(ds[0]), seed(ds[1]), ((0, 0, ps[0]), (0, 0, ps[1])))
        shared = [a for a in relabel_and_read(s) if len(a) > 1]
        assert set(shared) == {frozenset(((0, 0), (1, 0))),
                               frozenset(((0, ps[0]), (1, ps[1])))}
    left = weld(seed(7), seed(9), ((0, 0, 3), (0, 0, 6)))
    right = weld(seed(8), seed(10), ((0, 0, 4), (0, 0, 3)))
    mixed = weld(left, right, ((0, 1, 5), (1, 2, 6)))
    relabel_and_read(mixed)
    # Both first-stage y tips already represent pairs of original stations.
    folded = weld(left, right, ((0, 0, 2), (1, 0, 4)))
    assert any(len(part) == 4 for part in relabel_and_read(folded))
    print("6 two-input tests, including two nested welds on four original "
          "clock rims; upper/lower daughter orders, station receipts, "
          "zero net size and native sphere recognition verified.")


if __name__ == '__main__':
    main()
