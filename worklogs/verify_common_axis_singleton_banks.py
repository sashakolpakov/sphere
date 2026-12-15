"""Check singleton pockets, both common bank axes, and unordered matched sites."""

from argparse import ArgumentParser
from random import Random

from verify_matching_writes_along_two_face_bridges import R, edges, point, stage


def singleton_stock(width):
    if width < 1:
        raise ValueError("Use a positive width")
    tri = R.Triangulation3()
    tri.newTetrahedra(5)
    vertices = [tuple(k for k in range(5) if k != j) for j in range(5)]
    for i in range(5):
        for j in range(i):
            perm = [vertices[j].index(i if a == j else a) for a in vertices[i]]
            tri.tetrahedron(i).join(vertices[i].index(j), tri.tetrahedron(j), R.Perm4(*perm))
    refs = [next((j, v.index(a)) for j, v in enumerate(vertices) if a in v) for a in range(5)]
    poles, z, u = refs[:2], refs[2], refs[3]
    ports, stations = [], []
    for bank in (0, 1):
        position = tri.tetrahedron(4)
        free = vertices[4].index(1 - bank)
        local_ports, local_stations = [], []
        for _ in range(width):
            neighbour = position.adjacentTetrahedron(free)
            gluing = position.adjacentGluing(free)
            position.unjoin(free)
            near, far = tri.newTetrahedra(2)
            for facet in range(4):
                if facet != free:
                    near.join(facet, far, R.Perm4())
            position.join(free, near, R.Perm4())
            far.join(free, neighbour, gluing)
            local_ports.append((near.index(), vertices[4].index(bank), vertices[4].index(2)))
            local_stations.append((near.index(), free))
            position = far
        ports.append(local_ports)
        stations.append(local_stations)
    assert tri.size() == 4*width + 5 and tri.isValid() and tri.isSphere()
    for first, second in ((poles[0], z), (poles[1], z), (poles[0], u), (poles[1], u), (u, z)):
        assert len(edges(tri, (point(tri, *first), point(tri, *second)))) == 1
    return tri, poles, z, u, ports, stations


def stock_read(tri, birth_marks):
    """Restore every old-to-old gluing in the distinct virgin-face stock."""
    stock = set(range(tri.size())) - birth_marks.keys()
    sew = []
    for j in stock:
        cell = tri.tetrahedron(j)
        for f in range(4):
            bank = cell.adjacentTetrahedron(f)
            if bank.index() in stock:
                continue
            tip, active = birth_marks[bank.index()]
            assert cell.adjacentGluing(f)[f] == tip
            mate = bank.adjacentTetrahedron(active)
            other_tip, other_active = birth_marks[mate.index()]
            assert bank.adjacentGluing(active)[active] == other_active
            other = mate.adjacentTetrahedron(other_tip)
            assert other.index() in stock
            g = mate.adjacentGluing(other_tip)[other_tip]
            if (j, f) >= (other.index(), g):
                continue
            labels = {other.vertex(h).index(): h for h in range(4) if h != g}
            perm = [g if h == f else labels[cell.vertex(h).index()] for h in range(4)]
            sew.append((j, f, other.index(), R.Perm4(*perm)))

    restored = R.Triangulation3(tri)
    assert stock == set(range(len(stock)))
    for j in sorted(birth_marks, reverse=True):
        restored.removeTetrahedronAt(j)
    for j, f, k, perm in sew:
        restored.tetrahedron(j).join(f, restored.tetrahedron(k), perm)
    return restored


def verify(width, seed):
    tri, poles, z, u, ports, stations = singleton_stock(width)
    from verify_reversing_two_pole_route_histories import face_table

    expected_stock = face_table(tri)
    rng = Random(seed)
    permutation, chronology = list(range(width)), list(range(width))
    rng.shuffle(permutation)
    rng.shuffle(chronology)
    births, receipts, expected, hops = {}, [], set(), []
    for i in chronology:
        j = permutation[i]
        sources = [(poles[h], stations[h][v], ports[h][v]) for h, v in enumerate((i, j))]
        active, passive = (z, u) if rng.randrange(2) else (u, z)
        old_size = tri.size()
        tri, _, receipt, length = stage(tri, active, passive, sources, receipts)
        hops.append(length)
        receipts.append(receipt)
        births.update({k: (3, 2) for k in range(old_size, tri.size())})
        expected.add((i, j))
        restored = stock_read(tri, births)
        assert face_table(restored) == expected_stock
        names = [{point(tri, *ref): k for k, ref in enumerate(bank)} for bank in stations]
        outputs = {point(tri, *r): [set(), set()] for r in receipts}
        for edge in tri.edges():
            a, b = edge.vertex(0).index(), edge.vertex(1).index()
            for node, tip in ((a, b), (b, a)):
                if node in outputs:
                    for h in (0, 1):
                        if tip in names[h]:
                            outputs[node][h].add(names[h][tip])
        pairs = set()
        for left, right in outputs.values():
            (a,), (b,) = left, right
            pairs.add((a, b))
        assert pairs == expected
    return tri.size(), hops


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('width', type=int, nargs='?', default=8)
    parser.add_argument('--seed', type=int, default=23)
    args = parser.parse_args()
    size, counts = verify(args.width, args.seed)
    print(f'Restored the initial stock and every unordered pairing after all writes: {size} cells, {counts}.')
