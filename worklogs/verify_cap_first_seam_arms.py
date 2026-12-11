"""Read individual cap witnesses in one shared tree after genuine sphere contractions."""

from collections import defaultdict, deque
from itertools import combinations

from verify_folded_forest_contractions import defects, refine
from verify_terminal_star_cuff_refunds import R, crush_private_caps


def edge_ends(edge):
    return [edge.vertex(k).index() for k in range(2)]


def restore_markings(tri, endpoint_edges, spokes, bank, transform):
    paths = []
    for a, b in endpoint_edges:
        ea, eb = transform(a), transform(b)
        (centre,) = set(edge_ends(ea)).intersection(edge_ends(eb))
        paths.append((centre, ea.index(), eb.index()))
    return (
        tri,
        paths,
        [transform(e).index() for e in spokes],
        [transform(e).index() for e in bank],
    )


def prepare_loop_rows(tri, paths, spokes, bank, poles, thresholds):
    for tet in tri.tetrahedra():
        tet.setDescription(str(tet.index()))
    pairs = [(a, b) for _, a, b in paths]
    names = set(bank + poles + spokes) | {e for pair in pairs for e in pair}
    locations = {
        e: [(p.tetrahedron().description(), p.edge()) for p in tri.edge(e).embeddings()]
        for e in names
    }

    def locate(e):
        table = {t.description(): t for t in tri.tetrahedra()}
        key, slot = next((key, slot) for key, slot in locations[e] if key in table)
        return table[key].edge(slot)

    def touching(pole, material):
        return next(
            p
            for p in pole.embeddings()
            if any(p.tetrahedron().edge(k) == material for k in range(6))
        )

    for j, (original, threshold) in enumerate(zip(poles, thresholds, strict=True)):
        pole = locate(original)
        before = tri.size()
        bank_corner = touching(pole, locate(bank[-1]))
        if threshold == len(bank):
            selected = bank_corner
            other_corner, second_side = bank_corner, 3
        else:
            assert 0 < threshold < len(bank)
            other_corner = touching(pole, locate(bank[threshold - 1]))
            selected = touching(pole, locate(spokes[-1]))
            second_side = 2
        key, slot = selected.tetrahedron().description(), selected.edge()
        assert tri.move02(bank_corner, 2, other_corner, second_side)
        for i in range(before, tri.size()):
            tri.tetrahedron(i).setDescription(f"pillow {j}, {i}")
        selected_tet = next(t for t in tri.tetrahedra() if t.description() == key)
        assert tri.collapseEdge(selected_tet.edge(slot))

    main = max(tri.triangulateComponents(), key=lambda component: component.size())
    table = {t.description(): t for t in main.tetrahedra()}

    def in_main(original):
        p = locate(original).embedding(0)
        return table[p.tetrahedron().description()].edge(p.edge())

    tri, paths, spokes, bank = restore_markings(main, pairs, spokes, bank, in_main)
    for phase in range(2):
        forest = {*spokes, *bank[:-1]}
        bigons, pillows = defects(tri, forest)
        images = {}
        new, _, _ = refine(
            tri,
            set(),
            forest,
            bigons if phase == 0 else set(),
            pillows if phase == 1 else set(),
            edge_map=images,
        )
        tri, paths, spokes, bank = restore_markings(
            new,
            [(a, b) for _, a, b in paths],
            spokes,
            bank,
            lambda e, new=new, images=images: new.edge(images[e]),
        )
    return tri, paths, spokes, bank


def private_regions(tri, paths, spokes):
    regions, witnesses = [], []
    for (centre, a, b), spoke in zip(paths, spokes, strict=True):
        vertex = tri.vertex(centre)
        link, inclusion = vertex.buildLink(), vertex.buildLinkInclusion()
        sides, tips = set(), {a: [], b: []}
        for triangle in link.triangles():
            j = triangle.index()
            tet = tri.tetrahedron(inclusion.tetImage(j))
            p = inclusion.facePerm(j)
            es = [tet.edge(R.Edge3.edgeNumber[p[3]][p[k]]).index() for k in range(3)]
            for k in range(3):
                if spoke not in (es[(k + 1) % 3], es[(k + 2) % 3]):
                    sides.add(tet.triangle(p[k]).index())
                if es[k] in tips:
                    tips[es[k]].append((tet.description(), p[3], p[k]))
        regions.append(sides)
        witnesses.append([tips[a], tips[b]])
    return regions, witnesses


def collapse_with_face_trace(tri, selected):
    locations = {
        e: [(p.tetrahedron().description(), p.edge()) for p in tri.edge(e).embeddings()]
        for e in selected
    }
    projection = list(range(tri.countTriangles()))
    for old in selected:
        table = {t.description(): t for t in tri.tetrahedra()}
        key, slot = next((key, slot) for key, slot in locations[old] if key in table)
        edge = table[key].edge(slot)
        faces = {
            (t.description(), k): t.triangle(k).index()
            for t in tri.tetrahedra()
            for k in range(4)
        }
        parent = {}

        def root(x, parent=parent):
            parent.setdefault(x, x)
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        # A tetrahedron on the folded edge identifies the two flank faces.
        for em in edge.embeddings():
            tet, p = em.tetrahedron(), em.vertices()
            a, b = [tet.triangle(p[k]).index() for k in range(2)]
            parent[root(a)] = root(b)
        assert tri.collapseEdge(edge)
        image = {}
        for tet in tri.tetrahedra():
            for k in range(4):
                cls = root(faces[tet.description(), k])
                dest = tet.triangle(k).index()
                assert image.setdefault(cls, dest) == dest
        projection = [image.get(root(x)) if x is not None else None for x in projection]
    return projection


def merged_link(tri, regions, witnesses, projection):
    table = {t.description(): t for t in tri.tetrahedra()}
    tips = []
    hub = None
    for pair in witnesses:
        terms = []
        for copies in pair:
            name, i, j = next((key, i, j) for key, i, j in copies if key in table)
            tet = table[name]
            if hub is None:
                hub = tet.vertex(i)
            assert tet.vertex(i) == hub
            terms.append(tet.edge(R.Edge3.edgeNumber[i][j]).index())
        tips.append(terms)

    link, inclusion = hub.buildLink(), hub.buildLinkInclusion()
    assert link.isSphere()
    faces, directions = defaultdict(set), {}
    tip_edges = {e for pair in tips for e in pair}
    for tri2 in link.triangles():
        t = tri2.index()
        tet, p = tri.tetrahedron(inclusion.tetImage(t)), inclusion.facePerm(t)
        for i in range(3):
            faces[tet.triangle(p[i]).index()].add(tri2.edge(i).index())
            edge = tet.edge(R.Edge3.edgeNumber[p[3]][p[i]]).index()
            if edge in tip_edges:
                d = tri2.vertex(i).index()
                assert directions.setdefault(edge, d) == d
    areas = [
        {e for f in area if projection[f] is not None for e in faces[projection[f]]}
        for area in regions
    ]
    return link, areas, [[directions[e] for e in pair] for pair in tips]


def arms(link, regions, witness_pairs):
    edge_owners, vertex_owners = defaultdict(set), defaultdict(set)
    for i, region in enumerate(regions):
        for e in region:
            edge_owners[e].add(i)
            for u in edge_ends(link.edge(e)):
                vertex_owners[u].add(i)
    shared = {e for e, own in edge_owners.items() if len(own) >= 2}
    # The raw shared subgraph can include true loops that no arm needs.
    interval = {e for e in shared if len(set(edge_ends(link.edge(e)))) == 2}
    degree = defaultdict(int)
    for e in interval:
        for u in edge_ends(link.edge(e)):
            degree[u] += 1
    assert list(degree.values()).count(1) == 2 and max(degree.values()) <= 2
    assert len(interval) + 1 == len(degree)
    assert all(set(edge_ends(link.edge(e))) <= degree.keys() for e in shared)
    occupied, ports = set(), {}
    for leaf, (region, pair) in enumerate(zip(regions, witness_pairs, strict=True)):
        adjacent = defaultdict(list)
        for e in sorted(region - shared):
            u, v = edge_ends(link.edge(e))
            adjacent[u].append((v, e))
            adjacent[v].append((u, e))
        for k, start in enumerate(pair):
            seen, queue = {start: None}, deque([start])
            while queue:
                v = queue.popleft()
                if v in degree:
                    break
                for w, e in adjacent[v]:
                    if w in seen or (
                        w not in degree and (w in occupied or len(vertex_owners[w]) > 1)
                    ):
                        continue
                    seen[w] = (v, e)
                    queue.append(w)
            else:
                raise AssertionError(
                    "A marked arm does not reach the interval privately"
                )
            ports[leaf, k] = (seen[v][1], v)
            while seen[v] is not None:
                v, _ = seen[v]
                assert v not in occupied
                occupied.add(v)
    return interval, ports, len(shared) - len(interval)


def boundary_word(link, interval, ports):
    # Read the two sides at each attachment in the ambient oriented vertex link.
    rotation = defaultdict(dict)
    for t in link.triangles():

        def half(i, j, t=t):
            k = 3 - i - j
            perm = t.edgeMapping(k)
            start = 0 if perm[0] == i else 1
            assert perm[start] == i
            return t.edge(k).index(), start

        for i in range(3):
            v = t.vertex(i).index()
            a, b = half(i, (i + 1) % 3), half(i, (i + 2) % 3)
            if t.orientation() < 0:
                a, b = b, a
            assert rotation[v].setdefault(a, b) == b
    support = {}
    for e in interval:
        for k, v in enumerate(edge_ends(link.edge(e))):
            support[e, k] = v
    for label, (e, v) in ports.items():
        ends = edge_ends(link.edge(e))
        k = ends.index(v)
        assert (e, k) not in support
        support[e, k], support[e, 1 - k] = v, label
    active = defaultdict(set)
    for d, v in support.items():
        active[v].add(d)
    start = next(iter(support))
    current, seen, word = start, set(), []
    while current not in seen:
        seen.add(current)
        e, k = current
        back = (e, 1 - k)
        v = support[back]
        if isinstance(v, tuple):
            word.append(v)
            current = back
            continue
        current = rotation[v][back]
        while current not in active[v]:
            current = rotation[v][current]
    assert current == start and len(seen) == len(support)
    return word


def check(n, height, thresholds=None):
    tri, paths, spokes, bank, poles = crush_private_caps(n, height, report=False)
    if thresholds is not None:
        tri, paths, spokes, bank = prepare_loop_rows(
            tri, paths, spokes, bank, poles, thresholds
        )
    for t in tri.tetrahedra():
        t.setDescription(str(t.index()))
    regions, tips = private_regions(tri, paths, spokes)
    projection = collapse_with_face_trace(tri, bank[:-1] + spokes)
    assert tri.isValid() and all(t.isSphere() for t in tri.triangulateComponents())
    link, areas, terminals = merged_link(tri, regions, tips, projection)
    tree, ports, deleted = arms(link, areas, terminals)
    word = boundary_word(link, tree, ports)
    for i, j in combinations(range(n), 2):
        positions = sorted(
            (word.index((k, side)), k) for k in (i, j) for side in range(2)
        )
        assert positions[0][1] != positions[2][1]
    print(
        f"{n} private pairs, height {height}, {deleted} omitted loops, "
        f"{len(tree)} shared tree edges, all reconnections disjoint"
    )


if __name__ == "__main__":
    for leaves, depth in ((3, 2), (4, 5), (5, 7)):
        check(leaves, depth)
        check(leaves, depth, [leaves] * depth)
    for thresholds in ((1, 3, 2), (2, 4, 1, 3), (3, 1, 5, 2, 4), (4, 1, 3, 6, 2, 5)):
        check(len(thresholds), len(thresholds), thresholds)
