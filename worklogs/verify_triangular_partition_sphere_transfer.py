"""Check the unsplit triangle-to-two-tetrahedra transfer on all labelled triples through n=4.

Run with Regina's Python bindings and without -O.
"""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, permutations, product
from math import gcd

from regina import engine as regina

if not __debug__:
    raise RuntimeError("Run without -O to enable the regression checks.")


@cache
def partition(rotation):
    names = [-1] * len(rotation)
    for first, block in enumerate(names):
        if block >= 0:
            continue
        site = first
        while names[site] < 0:
            names[site] = first
            site = rotation[site]
    return tuple(names)


@cache
def planar_connected(left, right):
    # Alternating darts in the bipartite incidence graph give face successor L^-1 R.
    reached = {0}
    queue = [0]
    while queue:
        site = queue.pop()
        for other in (left[site], right[site]):
            if other not in reached:
                reached.add(other)
                queue.append(other)
    if len(reached) != len(left):
        return False
    inverse = [0] * len(left)
    for site, target in enumerate(left):
        inverse[target] = site
    faces = tuple(inverse[site] for site in right)
    return sum(len(set(partition(p))) for p in (left, right, faces)) == len(left) + 2


@cache
def cell_rotation(a, b):
    """Check the local noncrossing and cyclic agreement at both ends of each AB cell."""
    cells = tuple(zip(partition(a), partition(b), strict=True))
    restrictions = []
    for rotation, neighbours in ((a, partition(b)), (b, partition(a))):
        successor = []
        for site in range(len(cells)):
            following = rotation[site]
            while cells[following] != cells[site]:
                following = rotation[following]
            successor.append(following)
        restrictions.append(tuple(successor))
        for start in set(partition(rotation)):
            word = [neighbours[start]]
            current = rotation[start]
            while current != start:
                word.append(neighbours[current])
                current = rotation[current]
            assert not any(w == y and x == z and w != x for w, x, y, z in combinations(word, 4))
    assert restrictions[0] == restrictions[1]
    return restrictions[0]


@cache
def check_fixed_host(a, b, c):
    cell = cell_rotation(a, b)
    unseen = set(range(len(c)))
    components = 0
    while unseen:
        queue = [unseen.pop()]
        sites = list(queue)
        while queue:
            site = queue.pop()
            for other in (cell[site], c[site]):
                if other in unseen:
                    unseen.remove(other)
                    queue.append(other)
                    sites.append(other)
        names = {site: i for i, site in enumerate(sites)}
        # The opposite rotation conventions at cell and C nodes are those tested by planar_connected.
        assert planar_connected(*(tuple(names[row[i]] for i in sites) for row in (cell, c)))
        components += 1
    return components


@cache
def polygon_group(parts):
    # The three edges incident to the reference triangle 0 disappear after tree gauge
    # and its own relator. Every other triangle gives a positive length-at-most-3 word.
    generators = {(side, block) for side, row in enumerate(parts) for block in row if block}
    indices = {generator: index for index, generator in enumerate(sorted(generators))}
    group = regina.GroupPresentation(len(generators))
    for triangle in zip(*parts, strict=True):
        word = regina.GroupExpression()
        for side, block in enumerate(triangle):
            if block:
                word.addTermLast(indices[side, block], 1)
        group.addRelation(word)
    group.simplify()
    return group


def component_presentation(parts):
    """Use D-components as letters; transport along a spanning tree of H (by left multiplication)."""
    incidence = defaultdict(set)
    for a, b, c in zip(*parts, strict=True):
        incidence[a, b].add(c)
    c_graph = defaultdict(set)
    for blocks in incidence.values():
        first = min(blocks)
        for block in blocks:
            c_graph[first].add(block)
            c_graph[block].add(first)
    labels = {}
    components = 0
    for c in sorted(c_graph):
        if c in labels:
            continue
        labels[c] = components
        queue = [c]
        while queue:
            for other in c_graph[queue.pop()]:
                if other not in labels:
                    labels[other] = components
                    queue.append(other)
        components += 1

    edges = {((0, a), (1, b)): labels[min(blocks)] for (a, b), blocks in incidence.items()}
    graph = defaultdict(list)
    for (a, b), letter in edges.items():
        graph[a].append((b, letter))
        graph[b].append((a, -letter))
    potential = {(0, 0): ()}
    queue = [(0, 0)]
    while queue:
        here = queue.pop()
        for other, letter in graph[here]:
            if other not in potential:
                potential[other] = ((letter,) if letter else ()) + potential[here]
                queue.append(other)
    if len(potential) != len(graph):
        return None
    group = regina.GroupPresentation(components - 1)
    divisor = 0
    for (a, b), letter in edges.items():
        loop = tuple(-x for x in reversed(potential[b])) + ((letter,) if letter else ()) + potential[a]
        relation = regina.GroupExpression()
        for x in loop:
            relation.addTermLast(abs(x) - 1, 1 if x > 0 else -1)
        group.addRelation(relation)
        if components == 2:
            divisor = gcd(divisor, sum(loop))
    group.simplify()
    return components, divisor, group


def check_component_group(parts):
    result = component_presentation(parts)
    if result is None:
        return None
    components, divisor, reduced = result
    original = polygon_group(parts)
    abelian = original.abelianisation()
    assert reduced.abelianisation() == abelian
    recognition = original.recogniseGroup()
    assert recognition and recognition == reduced.recogniseGroup()
    if components <= 2:
        assert original.countGenerators() <= 1 or original.identifyAbelian()
        order = 1 if components == 1 else divisor
        assert abelian.rank() == (order == 0)
        assert abelian.countInvariantFactors() == (order > 1)
        if order > 1:
            assert int(str(abelian.invariantFactor(0))) == order
    return components, divisor


def check_component_census():
    counts = Counter()
    orders = Counter()
    for n in range(1, 5):
        partitions = sorted({partition(rotation) for rotation in permutations(range(n))})
        for parts in product(partitions, repeat=3):
            result = check_component_group(parts)
            if result is not None:
                components, order = result
                counts[components] += 1
                if components == 2:
                    orders[order] += 1
    # A length-2h support cycle with alternating C-components forces h times its generator to vanish.
    for h in range(2, 13):
        a = tuple(i - i % 2 for i in range(2 * h))
        b = tuple(0 if i in (0, 2 * h - 1) else (i - 1) // 2 * 2 + 1 for i in range(2 * h))
        c = tuple(i % 2 for i in range(2 * h))
        assert check_component_group((a, b, c)) == (2, h)
    print(f"Connected H, labelled set-partition triples by component count: {dict(sorted(counts.items()))}; "
          f"two-component orders (0 means infinite): {dict(sorted(orders.items()))}; torsion controls 2..12")


def sphere_table(rotations):
    n = len(rotations[0])
    table = regina.Triangulation3()
    cells = table.newTetrahedra(2 * n)
    identity = regina.Perm4()
    for site in range(n):
        cells[2 * site].join(3, cells[2 * site + 1], identity)
        for side, rotation in enumerate(rotations):
            cells[2 * site].join(side, cells[2 * rotation[site] + 1], identity)
    return table


def read_from_table(table):
    # Read the actual physical side edges of the colour-3 triangles. The first
    # positive tetrahedron on an edge determines its canonical site name.
    plus = [table.tetrahedron(i) for i in range(0, table.size(), 2)]
    triangle_sites = {tet.triangle(3).index(): site for site, tet in enumerate(plus)}
    assert len(triangle_sites) == len(plus)
    parts, rotations = [], []
    for side in range(3):
        j, k = (side + 1) % 3, (side + 2) % 3
        names = {}
        names_on_sites = []
        next_sites = []
        for site, tet in enumerate(plus):
            edge = tet.edge(j, k).index()
            names_on_sites.append(names.setdefault(edge, site))
            other = tet.adjacentTetrahedron(side)
            next_sites.append(triangle_sites[other.triangle(3).index()])
        parts.append(tuple(names_on_sites))
        rotations.append(tuple(next_sites))
    return tuple(parts), tuple(rotations)


@cache
def recognise(signature):
    table = regina.Triangulation3.fromIsoSig(signature)
    return table.isSphere(), str(table.homology())


@cache
def renamed(rotation, labelling):
    result = [None] * len(rotation)
    for site, target in enumerate(rotation):
        result[labelling[site]] = labelling[target]
    return tuple(result)


def check_size(n):
    rotations = list(permutations(range(n)))
    counts = Counter()
    signatures = defaultdict(set)
    partition_readings, oriented_readings = defaultdict(set), defaultdict(set)
    for triple in product(rotations, repeat=3):
        counts['all'] += 1
        if not all(planar_connected(triple[(i + 1) % 3], triple[(i + 2) % 3]) for i in range(3)):
            continue
        counts['candidates'] += 1
        host_ranks = []
        for i in range(3):
            a, b, c = triple[i], triple[(i + 1) % 3], triple[(i + 2) % 3]
            components = check_fixed_host(a, b, c)
            vertices = len(set(zip(partition(a), partition(b), strict=True))) + len(set(partition(c)))
            host_ranks.append(n - vertices + components)
            counts['host-charts'] += 1
            counts['disconnected-host-charts'] += components > 1
            counts['host-components'] += components
        parts = tuple(partition(rotation) for rotation in triple)
        table = sphere_table(triple)
        assert table.size() == 2 * n and table.isOrientable() and table.isValid()
        assert read_from_table(table) == (parts, triple)
        for row in range(3):
            vertex = table.tetrahedron(0).vertex(row)
            assert vertex.linkType() == regina.Vertex3.Link.Sphere
            assert all(tet.vertex(row).index() == vertex.index() for tet in table.tetrahedra())
        signature = table.isoSig()
        sphere, homology = recognise(signature)
        group = polygon_group(parts)
        abelian = group.abelianisation()
        group_status = ('trivial' if group.countGenerators() == 0 else
                        'nontrivial' if not abelian.isTrivial() else 'undecided')
        counts[group_status] += 1
        assert str(abelian) == homology
        if group_status != 'undecided':
            assert sphere == (group_status == 'trivial')
        kind = 'sphere' if sphere else 'other'
        counts[kind] += 1
        signatures[kind].add(signature)
        if all(site != successor for row in triple for site, successor in enumerate(row)):
            counts[f'no-singletons-{kind}'] += 1
        if sphere:
            cap_count = 3 + n - sum(len(set(row)) for row in parts)
            assert table.countVertices() == 3 + cap_count
            assert all(0 <= rank <= cap_count - 1 for rank in host_ranks)
            counts['sphere-host-ranks'] += len(host_ranks)
            counts['tight-host-ranks'] += host_ranks.count(cap_count - 1)
            if cap_count == 1:
                assert all(rank == 0 for rank in host_ranks)
                counts['one-cap-forests'] += len(host_ranks)
            counts['multiple-caps'] += cap_count > 1
            orbit = [tuple(renamed(row, labels) for row in triple) for labels in rotations]
            oriented_readings[signature].add(min(orbit))
            partition_readings[signature].add(min(tuple(map(partition, t)) for t in orbit))
    max_parts = max(map(len, partition_readings.values()))
    max_oriented = max(map(len, oriented_readings.values()))
    assert max_parts <= 24 and max_oriented <= 48
    print(f"n={n}: {counts['candidates']}/{counts['all']} pass the three rotation tests; "
          f"{counts['sphere']} spheres ({len(signatures['sphere'])} isosigs), "
          f"{counts['other']} others ({len(signatures['other'])} isosigs), "
          f"{counts['undecided']} undecided groups; block sizes >=2: "
          f"{counts['no-singletons-sphere']} spheres, {counts['no-singletons-other']} others; "
          f"multiple spherical caps: {counts['multiple-caps']}; "
          f"largest sphere fibres (partitions, rotations): ({max_parts}, {max_oriented})")
    return counts


if __name__ == '__main__':
    total = sum((check_size(n) for n in range(1, 5)), Counter())
    assert total['sphere'] and total['other'] and total['multiple-caps']
    assert total['no-singletons-sphere'] and total['no-singletons-other']
    print(f"Fixed-host checks: {total['host-charts']} charts, {total['disconnected-host-charts']} "
          f"disconnected, {total['host-components']} planar components")
    print(f"Spherical host cycle ranks: {total['sphere-host-ranks']} checked, "
          f"{total['tight-host-ranks']} attain caps-1, {total['one-cap-forests']} one-cap forests")
    check_component_census()
