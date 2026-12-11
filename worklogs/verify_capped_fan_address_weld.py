"""Check the two-stage capped-fan weld and decode its addresses from two flags."""

try:
    from regina import Perm4, Triangulation3
except ImportError:
    from regina.engine import Perm4, Triangulation3


IDENTITY = Perm4()
SWAP_POLES = Perm4(0, 1)
SWAP_STATIONS = Perm4(2, 3)


def seed(tri, length):
    """Order each tetrahedron by its two poles, then consecutive rim stations."""
    assert length >= 3
    sector, upper, lower = [
        [tri.newTetrahedron() for _ in range(length)] for _ in range(3)
    ]
    for j in range(length):
        for ring in (sector, upper, lower):
            ring[j].join(2, ring[(j + 1) % length], SWAP_STATIONS)
        # Pole pairs (U,V), (U,W), (V,W), respectively.
        sector[j].join(1, upper[j], IDENTITY)
        sector[j].join(0, lower[j], SWAP_POLES)
        upper[j].join(0, lower[j], IDENTITY)
    return sector, lower


def seam_side(group, owner, address):
    lower = group[owner][1]
    return lower[address], lower[address - 1]


def make_weld(lengths, addresses, reverse, topology_checks):
    tri = Triangulation3()
    groups = [[seed(tri, length) for length in row] for row in lengths]
    k = len(groups[0])
    assert k == len(groups[1]) and k >= 2

    for group in groups:
        for sector, _ in group:
            sector[0].unjoin(3)
        for i, (sector, _) in enumerate(group):
            sector[-1].join(2, group[(i + 1) % k][0][0], SWAP_STATIONS)

    if topology_checks:
        spheres = tri.triangulateComponents()
        assert len(spheres) == 2 and all(sphere.isSphere() for sphere in spheres)

    for group, row in zip(groups, addresses):
        assert len(row) == k
        for (_, lower), address in zip(group, row):
            assert 1 <= address < len(lower)
            lower[0].unjoin(3)
            lower[address].unjoin(3)

    if topology_checks:
        balls = tri.triangulateComponents()
        assert len(balls) == 2 and all(ball.isBall() for ball in balls)

    for i in range(k):
        j = (-i) % k if reverse else i
        for left, right in ((0, 0), (addresses[0][i], addresses[1][j])):
            first, previous = seam_side(groups[0], i, left)
            second, prior = seam_side(groups[1], j, right)
            if reverse:
                first.join(3, prior, SWAP_STATIONS)
                previous.join(2, second, SWAP_STATIONS)
            else:
                first.join(3, second, IDENTITY)
                previous.join(2, prior, IDENTITY)

    roots = [(group[0][0][0].index(), (0, 1, 2, 3)) for group in groups]
    return tri, roots


def edge_contour(tri, root):
    """Read one oriented physical link circle, starting in an ordered tetrahedron."""
    state = root
    stations = []
    while True:
        i, (u, v, incoming, outgoing) = state
        tet = tri.tetrahedron(i)
        stations.append(tet.vertex(incoming).index())
        other = tet.adjacentTetrahedron(incoming)
        mapping = tet.adjacentGluing(incoming)
        state = other.index(), (
            mapping[u], mapping[v], mapping[outgoing], mapping[incoming]
        )
        if state == root:
            return stations
        assert len(stations) <= 24 * tri.size()


def station_blocks(contour):
    base = contour[0]
    starts = [j for j, vertex in enumerate(contour) if vertex == base]
    return [contour[i:j] for i, j in zip(starts, starts[1:] + [len(contour)])]


def decode(tri, roots):
    """Use only native vertex equality and the two marked contour flags."""
    contours = [edge_contour(tri, root) for root in roots]
    base = contours[0][0]
    assert base == contours[1][0]
    blocks = [station_blocks(contour) for contour in contours]
    shared = (set(contours[0]) & set(contours[1])) - {base}
    by_vertex = []
    for group in blocks:
        locations = {}
        for i, stations in enumerate(group):
            matches = [(offset, vertex) for offset, vertex in enumerate(stations)
                       if vertex in shared]
            assert len(matches) == 1
            offset, vertex = matches[0]
            assert vertex not in locations
            locations[vertex] = (i, offset)
        assert set(locations) == shared
        by_vertex.append(locations)
    pairs = sorted((by_vertex[0][v], by_vertex[1][v]) for v in shared)
    lengths = tuple(tuple(map(len, group)) for group in blocks)
    return lengths, pairs


def check(lengths, addresses, reverse, topology_checks=True):
    tri, roots = make_weld(lengths, addresses, reverse, topology_checks)
    assert tri.size() == 3 * sum(map(sum, lengths))
    assert tri.isValid() and tri.isClosed() and tri.isOrientable()
    assert tri.isSphere()

    relabel = tri.randomiseLabelling(False)
    marked = [
        (relabel.simpImage(i), tuple(relabel.facetPerm(i)[a] for a in order))
        for i, order in roots
    ]
    k = len(lengths[0])
    expected = []
    for i in range(k):
        j = (-i) % k if reverse else i
        expected.append(((i, addresses[0][i]), (j, addresses[1][j])))
    assert decode(tri, marked) == (lengths, expected)
    return tri.size()


def main():
    from itertools import product

    # Every vector for two owners per side on the smallest nontrivial rim.
    inputs = 0
    for word in product((1, 2), repeat=4):
        check(((3, 3), (3, 3)), (word[:2], word[2:]), reverse=False)
        inputs += 1
    cases = [
        (((6, 6), (6, 6)), ((1, 3), (2, 2))),
        (((6, 6, 6), (6, 6, 6)), ((1, 3, 4), (2, 2, 3))),
        (((6, 6, 6, 6), (6, 6, 6, 6)), ((1, 3, 4, 1), (2, 2, 3, 4))),
        (((4, 8, 5), (11, 3, 6)), ((3, 1, 4), (10, 2, 3))),
    ]
    sizes = {36}
    for lengths, addresses in cases:
        for reverse in (False, True):
            sizes.add(check(lengths, addresses, reverse))
            inputs += 1
    print(f"{inputs} relabelled two-stage welds; "
          f"tetrahedron counts {sorted(sizes)}; "
          "both balls, sphere, both address lists and matching verified")


if __name__ == "__main__":
    main()
