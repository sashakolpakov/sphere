"""Check the marked solid-torus plugs of the off-diagonal six-cube splice."""

from itertools import combinations

from verify_embedded_dipole_cube import CORNER_PHASE, ORDERS, regina, seed, triangulate

SPHERE_PHASES = ((0, 1, 1, 1), (1, 2, 0, 0), (2, 0, 2, 2))


def cut_pair(table, ports):
    """Bisect the 03 edges and open the two named middle hexagons."""
    original = triangulate(table)
    cut = regina.Triangulation3()
    halves = {
        (cube, i, h): cut.newTetrahedron()
        for cube in range(len(table) // 6)
        for i in range(6)
        for h in (0, 1)
    }
    identity = regina.Perm4()
    switch = regina.Perm4(3, 1, 2, 0)
    exposed = {}
    for (cube, i, h), tet in halves.items():
        old = original.tetrahedron(6 * cube + i)
        for face in (1, 2, 0 if h else 3):
            neighbour = old.adjacentTetrahedron(face).index()
            other = halves[neighbour // 6, neighbour % 6, h]
            if not tet.adjacentTetrahedron(face):
                tet.join(face, other, identity)
        if cube in ports:
            exposed[ports.index(cube), h, i] = tet, 3 if h else 0
        elif h == 0:
            tet.join(0, halves[cube, i, 1], switch)
    return cut, exposed


def boundary_pairs(exposed):
    by_edge = {}
    for label, (tet, _) in exposed.items():
        by_edge.setdefault(tet.edge(1, 2).index(), []).append(label)
    assert len(by_edge) == 12 and all(len(group) == 2 for group in by_edge.values())
    return frozenset(frozenset(group) for group in by_edge.values())


def relabel_pairs(pairs, axes):
    def change(label):
        c, h, i = label
        order = tuple(axes[c][j] for j in ORDERS[i])
        return c, h, ORDERS.index(order)

    return frozenset(frozenset(change(label) for label in pair) for pair in pairs)


def join_named(tet, face, other, opposite, names, target):
    """Match the three named face vertices."""
    permutation = tuple(
        opposite if j == face else target.index(names[j]) for j in range(4)
    )
    tet.join(face, other, regina.Perm4(*permutation))


def collar(triangulation, exposed):
    """Attach one triangulated prism per exposed triangle, retaining both ends.

    Side triangles are matched by boundary edge ID and endpoint, so parallel
    edges with the same endpoints remain distinct. Corners within each
    rank-ordered triangle are always distinct in the seed.
    """
    top, bottom, internal = {}, {}, {}
    for key, (old, face) in exposed.items():
        slots = (1, 2, 0 if face == 3 else 3)
        vertex = [old.vertex(k).index() for k in slots]
        edges = {
            (j, k): old.edge(slots[j], slots[k]).index()
            for j, k in combinations(range(3), 2)
        }
        for switch in (2, 1, 0):
            corners = tuple(
                [(j, 0) for j in range(switch + 1)] + [(j, 1) for j in range(switch, 3)]
            )
            tet = triangulation.newTetrahedron()
            for f in range(4):
                triangle = corners[:f] + corners[f + 1 :]
                directions = tuple(sorted({j for j, _ in triangle}))
                levels = {level for _, level in triangle}
                if len(levels) == 1:
                    end = top if 1 in levels else bottom
                    labels = tuple(
                        None if i == f else j for i, (j, _) in enumerate(corners)
                    )
                    end[key] = tet, f, labels
                    continue
                if len(directions) == 2:
                    names = tuple((vertex[j], level) for j, level in corners)
                    triangle_key = (
                        edges[directions],
                        frozenset(names[i] for i in range(4) if i != f),
                    )
                else:
                    names = corners
                    triangle_key = key, frozenset(triangle)
                if triangle_key in internal:
                    other, g, target = internal.pop(triangle_key)
                    join_named(tet, f, other, g, names, target)
                else:
                    internal[triangle_key] = tet, f, names
    assert not internal and len(top) == len(bottom) == 24
    return top, bottom


def cross_maps(phases):
    """Map host (cube, lower/upper half) to seed face and native axis permutation."""
    h_a, h_b, s_0, s_1 = phases
    return {
        (0, 0): (0, 0, tuple((h_a - j) % 3 for j in range(3))),
        (1, 1): (1, 1, tuple((2 * CORNER_PHASE[1] - h_b - j) % 3 for j in range(3))),
        (1, 0): (0, 1, tuple((CORNER_PHASE[0] - s_0 + j) % 3 for j in range(3))),
        (0, 1): (1, 0, tuple((s_1 - CORNER_PHASE[0] + j) % 3 for j in range(3))),
    }


def check_edge_transition(exposed, phases, split):
    """Read which true host edges split or merge under the actual uncollared face maps."""
    shared = ((1, 0), (2, 4), (3, 5), (5, 3))
    old_edge = {
        (c, t): k
        for k, order_pair in enumerate(shared)
        for c, t in enumerate(order_pair)
    }
    old_edge.update({(0, 0): 4, (0, 4): 5, (1, 1): 6, (1, 2): 7})
    pairs = boundary_pairs(exposed)
    cross = cross_maps(phases)
    labels = {}
    for c, h, i in exposed:
        d, k, axes = cross[c, h]
        order = tuple(axes[j] for j in ORDERS[i])
        labels[d, k, ORDERS.index(order)] = c, h, i
    neighbours = {name: set() for name in exposed}
    for first, second in pairs:
        for a, b in ((first, second), (labels[first], labels[second])):
            neighbours[a].add(b)
            neighbours[b].add(a)
    unseen = set(exposed)
    components = []
    while unseen:
        start = unseen.pop()
        queue = [start]
        for name in queue:
            for new in neighbours[name] & unseen:
                unseen.remove(new)
                queue.append(new)
        components.append(queue)
    for component in components:
        signatures = {
            (old_edge[c, i], h if old_edge[c, i] in split else None)
            for c, h, i in component
        }
        assert len(signatures) == 1
    assert len(components) == 8 + len(split)


def plug(phases):
    block, _ = seed()
    seed_cut, exposed = cut_pair(block, (0, 1))
    filling = seed_cut if phases else regina.Triangulation3()
    outer, inner = collar(filling, exposed)
    if phases is None:
        for (c, h, i), (tet, f, names) in outer.items():
            if h == 0:
                other, g, target = outer[c, 1, i]
                join_named(tet, f, other, g, names, target)
    else:
        maps = cross_maps(phases)
        for (c, h, i), (tet, f, names) in outer.items():
            d, k, axes = maps[c, h]
            order = tuple(axes[j] for j in ORDERS[i])
            other, g = exposed[d, k, ORDERS.index(order)]
            target = (2, 0, 1, None) if k else (None, 0, 1, 2)
            join_named(tet, f, other, g, names, target)
    return filling, inner


def marked_double(phases):
    original, first = plug(None)
    replacement, second = plug(phases)
    offset = original.size()
    original.insertTriangulation(replacement)
    for key, (tet, face, names) in first.items():
        other, opposite, target = second[key]
        copy = original.tetrahedron(offset + other.index())
        join_named(tet, face, copy, opposite, names, target)
    return original


def verify_solid_torus(tri):
    assert tri.isValid() and tri.isOrientable() and not tri.isIdeal()
    assert [(b.eulerChar(), b.countTriangles()) for b in tri.boundaryComponents()] == [
        (0, 24)
    ]
    assert tri.isSolidTorus()


def main():
    block, _ = seed()
    cut, exposed = cut_pair(block, (0, 1))
    verify_solid_torus(cut)
    original, _ = plug(None)
    verify_solid_torus(original)
    for phases, split in zip(SPHERE_PHASES, ((0, 1), (1, 3), (0, 3)), strict=True):
        check_edge_transition(exposed, phases, split)
        replacement, _ = plug(phases)
        verify_solid_torus(replacement)
        joined = marked_double(phases)
        assert joined.isValid() and joined.isOrientable() and joined.isClosed()
        assert joined.homology() == regina.AbelianGroup(1)
        print(f"{phases}: marked replacement solid torus, identity double has H_1 = Z")


if __name__ == "__main__":
    main()
