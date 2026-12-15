"""Realize a selected tree of link edges by two tetrahedra per edge."""

from collections import Counter, defaultdict, deque

from verify_compressed_radial_scar import rotation
from verify_material_chord_reset import cycle_join
from verify_repeated_radial_splices import link_data
from verify_single_cone_slit import insert_cone


def link_table(tri, pole):
    link, inc, materials = link_data(tri, pole)
    graph = defaultdict(list)
    for edge in link.edges():
        emb = edge.embedding(0)
        face = emb.simplex()
        indices = emb.vertices()
        corners = inc.facetPerm(face.index())
        raw = inc.simpImage(face.index())
        ends = [face.vertex(indices[i]).index() for i in (0, 1)]
        ray = corners[3]
        for i, j in ((0, 1), (1, 0)):
            graph[ends[i]].append((ends[j], (raw, corners[indices[2]],
                                              (ray, corners[indices[i]], corners[indices[j]]))))
    return graph, materials


def tree_for_sites(graph, materials, sites):
    # The geometry accepts any chosen tree. Shortest paths here only choose a test input.
    representatives = {site: next(v for v, name in materials.items() if name == site) for site in sites}
    root = representatives[sites[0]]
    queue = deque([root])
    previous = {root: None}
    while queue:
        u = queue.popleft()
        for v, flag in graph[u]:
            if v not in previous:
                previous[v] = u, flag
                queue.append(v)
    used = {root}
    tree = []
    for destination in representatives.values():
        v = destination
        extra = []
        while v not in used:
            u, flag = previous[v]
            extra.append((v, flag))
            used.add(v)
            v = u
        tree.extend(reversed(extra))
    return [flag for _, flag in tree]


def grow_from_contacts(tri, anchor, extensions):
    tip_tet, corner = anchor
    for cell, omitted, (p, u, v) in extensions:
        old = tri.tetrahedron(cell)
        tip = tri.tetrahedron(tip_tet).vertex(corner)
        axis = old.edge(p, u)
        source = old.triangle(omitted)
        other = old.vertex(v)
        cut = None
        centre = None
        for j, emb in enumerate(axis.embeddings()):
            tet, indices = emb.simplex(), emb.vertices()
            if tet.triangle(indices[3]) == source and tet.vertex(indices[2]) == other:
                cut = j
            if tet.vertex(indices[2]) == tip:
                centre = j
        assert cut is not None and centre is not None and cut != centre
        assert tri.move02(axis, centre, cut)


def install_star(tri, tree):
    assert tree
    size = tri.size()
    tip_tet, corner = insert_cone(tri, [('p', 'u', 'v')], [tree[0]])
    grow_from_contacts(tri, (tip_tet, corner), tree[1:])
    assert tri.size() == size + 2 * len(tree)
    return tip_tet, corner


def verify(m, batches):
    tri = cycle_join(m)
    sites = [(j, 2) for j in range(2 * m)]
    pole = (0, 0)

    def current(mark):
        i, j = mark
        return tri.tetrahedron(i).vertex(j).index()

    rail = [(i, 2, 3) for i in range(2 * m)]
    old_marks = []
    lengths = []
    for chosen in batches:
        graph, material = link_table(tri, current(pole))
        tree = tree_for_sites(graph, material, [current(sites[j]) for j in chosen])
        degree = Counter()
        for i, _, (p, u, v) in tree:
            old = tri.tetrahedron(i)
            degree.update([old.edge(p, u).index(), old.edge(p, v).index()])
        old_dirs = {}
        q = tri.tetrahedron(pole[0]).vertex(pole[1])
        for e in tri.edges():
            if q in (e.vertex(0), e.vertex(1)):
                old_dirs[e.index()] = [(em.simplex().index(), em.vertices()[0], em.vertices()[1])
                                       for em in e.embeddings()]
        anchor = install_star(tri, tree)
        apex = current(anchor)
        for old_index, flags in old_dirs.items():
            copies = {tri.tetrahedron(i).edge(a, b).index() for i, a, b in flags}
            assert len(copies) == max(1, degree[old_index])
            assert all((apex in rotation(tri.edge(e))) == bool(degree[old_index]) for e in copies)
        spokes = [e for e in tri.edges() if {e.vertex(i).index() for i in (0, 1)} == {current(pole), apex}]
        assert len(spokes) == 1 and spokes[0].degree() == 2 * len(tree)
        lengths.append(len(tree))
        old_marks.append((anchor, chosen))
        assert tri.isClosed() and tri.isSphere()
        pairs = {frozenset(e.vertex(h).index() for h in (0, 1)) for e in tri.edges()}
        for tip, marked in old_marks:
            assert all(frozenset([current(tip), current(sites[j])]) in pairs for j in marked)
        for j, (i, a, b) in enumerate(rail):
            ends = {tri.tetrahedron(i).edge(a, b).vertex(h).index() for h in (0, 1)}
            assert ends == {current(sites[j]), current(sites[(j+1) % len(sites)])}
    return lengths, tri.size()


def separated_contacts():
    # Open four sectors of the old qW direction; the four second writes start
    # independently, each at a different occurrence of the same material W.
    n = 16
    tri = cycle_join(n // 2)
    q = tri.tetrahedron(0).vertex(0).index()
    graph, materials = link_table(tri, q)
    labels = [tri.tetrahedron(j).vertex(2).index() for j in range(n)]
    anchor = install_star(tri, tree_for_sites(graph, materials, labels[::4]))
    w = tri.tetrahedron(anchor[0]).vertex(anchor[1]).index()
    graph, materials = link_table(tri, q)
    root, = [v for v, name in materials.items() if name == w]
    spokes = [f for v, f in graph[root] if materials[v] in labels[::4]]
    assert len(spokes) == 4
    install_star(tri, spokes)
    graph, materials = link_table(tri, q)
    w = tri.tetrahedron(anchor[0]).vertex(anchor[1]).index()
    roots = [v for v, name in materials.items() if name == w]
    assert len(roots) == 4
    chosen = set()
    occupied = set(roots)
    extensions = []
    existing = {e.vertex(1-i).index() for e in tri.edges() for i in (0, 1)
                if e.vertex(i).index() == w}
    for root in roots:
        candidates = [(via, end, flag) for via, _ in graph[root] for end, flag in graph[via]
                      if materials[end] in labels and materials[end] not in existing | chosen
                      and not {via, end} & occupied]
        assert candidates
        via, end, flag = candidates[0]
        extensions.append(flag)
        chosen.add(materials[end])
        occupied.update((via, end))
    size = tri.size()
    grow_from_contacts(tri, anchor, extensions)
    assert tri.size() == size + 8 and tri.isSphere()
    w = tri.tetrahedron(anchor[0]).vertex(anchor[1]).index()
    adjacent = {e.vertex(1-i).index() for e in tri.edges() for i in (0, 1)
                if e.vertex(i).index() == w}
    assert existing | chosen <= adjacent
    return len(roots), tri.size()


if __name__ == '__main__':
    lengths, size = verify(8, [[0, 4, 8, 12], [1, 5, 9, 13], [2, 6, 10, 14],
                               [3, 7, 11, 15], [1, 4, 10, 15]])
    print(f'Tree edge counts {lengths}; all marked incidences survive in the {size}-tetrahedron sphere.')
    roots, final = separated_contacts()
    print(f'One existing centre acquired four new stations from {roots} disjoint roots in 8 tetrahedra ({final} total).')
