"""Decode four-tetrahedron word markers, the original flags and all seam transports."""

from itertools import combinations, permutations, product
from random import Random

from verify_stellar_slit_words import IDENTITY, Example3, Perm4, Triangulation3, key

TRIANGLE = (0, 1, 2)
ORDERS = list(permutations(TRIANGLE))


def from_key(raw):
    tri = Triangulation3()
    for _ in range(len(raw) // 4):
        tri.newTetrahedron()
    for occurrence, (other, p) in enumerate(raw):
        i, face = divmod(occurrence, 4)
        if (i, face) < (other, p[face]):
            tri.tetrahedron(i).join(face, tri.tetrahedron(other), Perm4(*p))
    return tri


def pillow(tri, tetrahedron, face):
    first = tri.tetrahedron(tetrahedron)
    second = first.adjacentTetrahedron(face)
    gluing = first.adjacentGluing(face)
    first.unjoin(face)
    near, far = tri.newTetrahedron(), tri.newTetrahedron()
    near.join(face, first, Perm4())
    far.join(face, second, gluing)
    for side in IDENTITY:
        if side != face:
            near.join(side, far, Perm4())
    return near.index()


def prepare(raw):
    tri = from_key(raw)
    u = pillow(tri, 0, 3)  # u occupies the old D corner in each pillow tetrahedron.
    v = pillow(tri, u, 2)  # v occupies the old C corner.
    return tri, v, (2, 3, 0, 1)  # Semantic order v,u,A,B on the chosen bank.


def word(letters, charts, root_order):
    tri = Triangulation3()
    ins, outs = [], []
    for (block, i, frame), chart in zip(letters, charts, strict=True):
        tet_id = tri.size() + i
        tri.insertTriangulation(block)
        tet = tri.tetrahedron(tet_id)
        target = tet.adjacentTetrahedron(frame[3]).index()
        gluing = tet.adjacentGluing(frame[3])
        order = tuple(frame[chart.index(a)] for a in TRIANGLE) + (frame[3],)
        ins.append((tet_id, order))
        outs.append((target, tuple(gluing[v] for v in order)))
        tet.unjoin(frame[3])
    for (j, outgoing), (i, incoming) in zip(outs, ins[1:] + ins[:1], strict=True):
        p = Perm4(*(incoming[outgoing.index(a)] for a in IDENTITY))
        tri.tetrahedron(j).join(outgoing[3], tri.tetrahedron(i), p)
    i, frame = ins[0]
    return tri, i, tuple(frame[a] for a in root_order) + (frame[3],)


def unpillow(tri, tet, apex):
    sides = [face for face in IDENTITY if face != apex]
    other = tet.adjacentTetrahedron(sides[0])
    alignment = tet.adjacentGluing(sides[0])
    assert all(tet.adjacentTetrahedron(s) == other for s in sides)
    assert all(tet.adjacentGluing(s) == alignment for s in sides)
    near, far = tet.adjacentTetrahedron(apex), other.adjacentTetrahedron(alignment[apex])
    left, right = tet.adjacentGluing(apex), other.adjacentGluing(alignment[apex])
    tet.unjoin(apex)
    other.unjoin(alignment[apex])
    near.join(left[apex], far, right * alignment * left.inverse())
    # The two now-detached pillow tetrahedra are outside the recovered root component.
    return near, left


def original_flag(prepared):
    tri = from_key(prepared)
    p, first = unpillow(tri, tri.tetrahedron(0), 0)
    old, second = unpillow(tri, p, first[1])
    return key(tri, old.index(), tuple(second[first[i]] for i in (2, 3, 0, 1)))


def boundary_edges(tet, corners):
    return frozenset(tet.edge(i, j).index() for i, j in combinations(corners, 2))


def decode(tri, i, frame):
    root = tri.tetrahedron(i)
    edges = boundary_edges(root, frame[:3])
    ids = [root.vertex(a).index() for a in frame[:3]]
    assert len(edges) == len(set(ids)) == 3
    ports, across = {}, {}
    for tet in tri.tetrahedra():
        for f in IDENTITY:
            face = [a for a in IDENTITY if a != f]
            if boundary_edges(tet, face) != edges:
                continue
            port = tet.index(), f
            ports[port] = tuple(next(a for a in face if tet.vertex(a).index() == j) for j in ids)
            across[port] = tet.adjacentTetrahedron(f).index(), tet.adjacentFacet(f)
    for port, mate in across.items():
        if port < mate:
            tri.tetrahedron(port[0]).unjoin(port[1])

    # Components are computed after cutting every seam, before capping any of them.
    groups = {}
    for port in ports:
        groups.setdefault(tri.tetrahedron(port[0]).component().index(), []).append(port)
    partner = {}
    for group in groups.values():
        left, right = group
        partner[left], partner[right] = right, left
        source, target = ports[left] + (left[1],), ports[right] + (right[1],)
        gluing = Perm4(*(target[source.index(a)] for a in IDENTITY))
        tri.tetrahedron(left[0]).join(left[1], tri.tetrahedron(right[0]), gluing)

    entry = start = (i, frame[3])
    letters, orders = [], []
    while True:
        tet = tri.tetrahedron(entry[0])
        directions = ports[entry]
        order = tuple(sorted(TRIANGLE, key=lambda j: tet.vertex(directions[j]).degree()))
        semantic = tuple(directions[j] for j in order)
        degrees = tuple(tet.vertex(a).degree() for a in semantic)
        assert degrees[:2] == (2, 4) and degrees[2] >= 5
        orders.append(order)
        letters.append(original_flag(key(tri, entry[0], semantic + (entry[1],))))
        entry = across[partner[entry]]
        if entry == start:
            break
    first = orders[0]
    charts = [tuple(first.index(a) for a in order) for order in orders]
    return letters, charts, tuple(first.index(a) for a in TRIANGLE)


def main():
    inventory = {}
    folded = None
    for source in (Example3.threeSphere(), Example3.bingsHouse(), Example3.sphere(), Example3.simplicialSphere()):
        for tet in source.tetrahedra():
            for frame in permutations(IDENTITY):
                raw = key(source, tet.index(), frame)
                if raw not in inventory:
                    inventory[raw] = prepare(raw)
                if tet.adjacentTetrahedron(frame[3]) == tet and len({tet.vertex(a).index() for a in frame[:3]}) == 1:
                    folded = raw
    assert folded is not None
    keys = list(inventory)
    rng = Random(29)
    tests = [([raw], [TRIANGLE], order) for raw in keys for order in ORDERS]
    for g, order in product(ORDERS, repeat=2):
        tests.append(([folded, folded], [TRIANGLE, g], order))
    for length in (2, 3, 5, 7):
        for _ in range(25):
            tests.append((
                [folded, *(rng.choice(keys) for _ in range(length - 1))],
                [TRIANGLE, *(rng.choice(ORDERS) for _ in range(length - 1))],
                rng.choice(ORDERS),
            ))
    for letters, charts, order in tests:
        tri, i, frame = word([inventory[raw] for raw in letters], charts, order)
        assert tri.isValid() and tri.isClosed() and tri.isSphere()
        assert tri.size() == sum(len(raw) // 4 + 4 for raw in letters)
        relabel = tri.randomiseLabelling(False)
        result = decode(tri, relabel.simpImage(i), tuple(relabel.facetPerm(i)[a] for a in frame))
        assert result == (letters, charts, order)
    print(f"{len(inventory)} distinct flags; {len(tests)} sphere words decoded with all transports and original flags.")


if __name__ == "__main__":
    main()
