"""Check the two opposite-page cuts, the persistent pairs, and the range degrees."""

from collections import Counter
from itertools import permutations, product

import regina


K, Z, U, B = range(4)
IDENTITY = regina.Perm4()


def ring(slots):
    tri = regina.Triangulation3()
    cells = [tri.newTetrahedron() for _ in range(2 * slots)]
    signs = [index % 2 for index in range(2 * slots)]
    for i in range(slots):
        for colour in (U, B):
            cells[2*i].join(colour, cells[2*i+1], IDENTITY)
        for colour in (K, Z):
            cells[2*i].join(colour, cells[(2*i-1) % len(cells)], IDENTITY)
    return tri, signs


def neighbour(tri, cell, colour):
    return tri.tetrahedron(cell).adjacentTetrahedron(colour).index()


def cut_two(tri, signs, hub, other, first, second):
    # Traverse one component of the hub-link cut along the selected digon.
    pairs = [(cell, neighbour(tri, cell, other)) for cell in (first, second)]
    cut = {cell for pair in pairs for cell in pair}
    sector = {first}
    stack = [first]
    while stack:
        cell = stack.pop()
        for colour in (K, Z, other):
            if colour == other and cell in cut:
                continue
            nxt = neighbour(tri, cell, colour)
            if nxt not in sector:
                sector.add(nxt)
                stack.append(nxt)
    assert all(sum(cell in sector for cell in pair) == 1 for pair in pairs)
    added = {}
    for left, right in pairs:
        tri.tetrahedron(left).unjoin(other)
        for cell in (left, right):
            cap = tri.newTetrahedron()
            added[cell] = cap
            signs.append(1-signs[cell])
            tri.tetrahedron(cell).join(other, cap, IDENTITY)
        added[left].join(hub, added[right], IDENTITY)
    for side in (False, True):
        a, b = [added[cell] for pair in pairs for cell in pair if (cell in sector) == side]
        for colour in (K, Z):
            a.join(colour, b, IDENTITY)
    return [added[cell].index() for cell in (first, second)]


def rejoin(tri, signs, old, new):
    old_mate = neighbour(tri, old, B)
    new_mate = neighbour(tri, new, B)
    assert tri.tetrahedron(old).vertex(U) != tri.tetrahedron(new).vertex(U)
    assert tri.tetrahedron(old).edge(K, Z) == tri.tetrahedron(new).edge(K, Z)
    tri.tetrahedron(old).unjoin(B)
    tri.tetrahedron(new).unjoin(B)
    if signs[old] == signs[new]:
        new, new_mate = new_mate, new
    tri.tetrahedron(old).join(B, tri.tetrahedron(new), IDENTITY)
    tri.tetrahedron(old_mate).join(B, tri.tetrahedron(new_mate), IDENTITY)


def check(destinations, ranges):
    m = len(destinations)
    tri, signs = ring(3*m + ranges)
    sources = [2*(3*i+1) for i in range(m)]
    targets = [2*(3*m+j) for j in range(ranges)]
    receipts = []
    for i, target in enumerate(destinations):
        p, q = sources[i], targets[target]
        cap = cut_two(tri, signs, U, B, p, q)
        receipts.append((cap[0], p, q))
        guards = [p-2, p+2]
        backup = cut_two(tri, signs, B, U, *guards)
        for old, new in zip(guards, backup):
            rejoin(tri, signs, old, new)
    assert tri.size() == 14*m + 2*ranges
    assert tri.isValid() and tri.isClosed() and tri.isSphere()
    assert all(neighbour(tri, t, K) == neighbour(tri, t, Z) for t in range(tri.size()))
    for cap, p, q in receipts:
        w = tri.tetrahedron(cap).vertex(B)
        edges = {emb.simplex().edge(K, Z).index() for emb in w.embeddings()}
        assert edges == {tri.tetrahedron(cell).edge(K, Z).index() for cell in (p, q)}

    first_tet = tri.tetrahedron(targets[0])
    hub_edge = first_tet.edge(K, B)
    around = [emb.simplex().index() for emb in hub_edge.embeddings()]
    slots = [tri.tetrahedron(a).edge(K, Z).index() for a, b in
             zip(around, around[1:]+around[:1]) if neighbour(tri, a, U) == b]
    expected = [tri.tetrahedron(cell).edge(K, Z).index() for cell in targets]
    assert len(expected) == len(set(expected))
    def contiguous(cycle):
        start = cycle.index(expected[0])
        return (cycle+cycle)[start:start+ranges] == expected
    assert contiguous(slots) or contiguous(slots[::-1])
    multiplicity = Counter(destinations)
    assert [tri.edge(i).degree() for i in expected] == [
        2 + 2*multiplicity[j] for j in range(ranges)]

    # Read the vector using just two words in the four named face crossings.
    def crosses(cell, colours):
        for colour in colours:
            cell = neighbour(tri, cell, colour)
        return cell

    for direction in ((U, Z), (Z, U)):
        cell = targets[0]
        decoded = []
        for _ in range(ranges):
            current = crosses(cell, (U, B))
            period = 1
            while current != cell:
                current = crosses(current, (U, B))
                period += 1
            decoded.append(period)
            cell = crosses(cell, direction)
        if decoded == [1 + multiplicity[j] for j in range(ranges)]:
            break
    else:
        raise AssertionError("The two fixed words did not recover the destination counts.")
    return tri


def noncrossing(points):
    if not points:
        yield []
        return
    for j in range(1, len(points), 2):
        for inside in noncrossing(points[1:j]):
            for outside in noncrossing(points[j+1:]):
                yield [(points[0], points[j]), *inside, *outside]


def check_fourth_crossing(destinations, ranges):
    seed = check(destinations, ranges)
    m = len(destinations)
    # The first tetrahedron of every first cap has the same bipartition sign.
    selected = [2*(3*m+ranges) + 8*i for i in range(m)]
    side = {frozenset((a, neighbour(seed, a, K))): a for a in selected}
    edge = seed.tetrahedron(selected[0]).edge(Z, U)
    around = [emb.simplex().index() for emb in edge.embeddings()]
    ordered = []
    for a, b in zip(around, around[1:]+around[:1]):
        if frozenset((a, b)) in side and neighbour(seed, a, K) == b:
            ordered.append(side[frozenset((a, b))])
    assert sorted(ordered) == selected
    outputs = set()
    for matching in noncrossing(ordered):
        tri = regina.Triangulation3(seed)
        for a, b in matching:
            first, second = tri.tetrahedron(a), tri.tetrahedron(b)
            assert first.edge(Z, U) == second.edge(Z, U)
            assert first.vertex(B) != second.vertex(B)
            x, y = first.adjacentTetrahedron(K), second.adjacentTetrahedron(K)
            first.unjoin(K)
            second.unjoin(K)
            first.join(K, y, IDENTITY)
            second.join(K, x, IDENTITY)
        assert tri.isValid() and tri.isClosed() and tri.isSphere()
        assert all(neighbour(seed, a, c) == neighbour(tri, a, c)
                   for a in range(tri.size()) for c in (Z, U, B))
        fourth = tuple(neighbour(tri, a, K) for a in selected)
        assert fourth not in outputs
        outputs.add(fourth)
    return len(outputs)


def cycle_count(mapping):
    remaining = set(range(len(mapping)))
    count = 0
    while remaining:
        site = next(iter(remaining))
        while site in remaining:
            remaining.remove(site)
            site = mapping[site]
        count += 1
    return count


def check_permutation_condition(destinations, ranges):
    seed = check(destinations, ranges)
    m = len(destinations)
    selected = [2*(3*m+ranges) + 8*i for i in range(m)]
    index = {cell: i for i, cell in enumerate(selected)}
    partner = [neighbour(seed, a, K) for a in selected]
    rotation = []
    for a in selected:
        t = neighbour(seed, neighbour(seed, a, K), B)
        while t not in index:
            t = neighbour(seed, neighbour(seed, t, K), B)
        rotation.append(index[t])
    assert cycle_count(rotation) == 1
    spheres = 0
    for perm in permutations(range(m)):
        tri = regina.Triangulation3(seed)
        for a in selected:
            tri.tetrahedron(a).unjoin(K)
        for a, j in zip(selected, perm):
            tri.tetrahedron(a).join(K, tri.tetrahedron(partner[j]), IDENTITY)
        criterion = cycle_count(perm) + cycle_count([rotation[j] for j in perm]) == m+1
        assert (tri.isValid() and tri.isClosed() and tri.isSphere()) == criterion
        spheres += criterion
    return spheres


if __name__ == "__main__":
    histories = list(product(range(3), repeat=4))
    signatures = {}
    for history in histories:
        signature = check(history, 3).isoSig()
        multiplicities = tuple(history.count(i) for i in range(3))
        assert signatures.setdefault(multiplicities, signature) == signature
    matchings = check_fourth_crossing([2, 0, 2, 1, 2, 0, 1, 1], 3)
    assert matchings == 14
    spheres = check_permutation_condition([2, 1, 0, 2, 0], 3)
    assert spheres == 42
    print(f"Verified {len(histories)} histories, {len(signatures)} multiplicity vectors, "
          f"{matchings} noncrossing matchings, and the sphere criterion for all "
          f"120 permutations of five selected faces ({spheres} spheres).")
