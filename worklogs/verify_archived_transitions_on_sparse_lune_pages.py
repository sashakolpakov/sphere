"""Check a moving lune and permanent transitions on recursively selected archive edges."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from regina import engine as R

from verify_disjoint_reservoir_gate_exchange import join_cycles
from verify_interleaved_two_hub_reset import occurrence_split
from verify_two_address_four_connected_join import formal_site
from verify_pillow_slit_words import key as rooted_key


def ref_vertex(tri, ref):
    tet, corner = ref
    return tri.tetrahedron(tet).vertex(corner).index()


def joint_bank(tri, poles, sites):
    """Find all requested triangle tips on one physical edge, including split axes."""
    lookups = defaultdict(dict)
    for tet in tri.tetrahedra():
        corners = {tet.vertex(i).index(): i for i in range(4)}
        if not set(poles) <= corners.keys():
            continue
        p, q = (corners[v] for v in poles)
        physical = tet.edge(p, q).index()
        for site in set(sites) & corners.keys():
            w = corners[site]
            f = next(i for i in range(4) if i not in (p, q, w))
            lookups[physical][site] = tet.index(), f, (w, q, p)
    return next(bank for bank in lookups.values() if set(sites) <= bank.keys())


def add_gate(tri, poles, pair):
    bank = joint_bank(tri, poles, pair)
    faces = []
    for site in pair:
        i, f, (_, q, p) = bank[site]
        faces.append(formal_site(tri, (i, f, p, q)))
    n = tri.size()
    assert tri.move02(*faces[0], *faces[1])
    tet = tri.tetrahedron(n)
    outside = [f for f in range(4) if tet.adjacentTetrahedron(f).index() != n+1]
    assert len(outside) == 2 and tet.edge(*outside).degree() == 2
    return tet, tuple(outside)


def check(d, word, page_for_step, tree):
    tri = join_cycles(d)
    seed_size = tri.size()
    index = [(i, 2) for i in range(d)]
    archive = ((0, 0), (0, 1))
    working = ((d, 0), (d, 1))
    arcs = list(zip(word, word[1:]))
    supports = defaultdict(set)
    for page, pair in zip(page_for_step, arcs, strict=True):
        supports[page].update(pair)
    axes = {}

    def subtree_pages(node):
        if isinstance(node, int):
            return [node]
        return subtree_pages(node[0]) + subtree_pages(node[1])

    def prepare(node, axis):
        if isinstance(node, int) and axis != archive:
            axes[node] = axis
            return 0
        poles = tuple(ref_vertex(tri, ref) for ref in axis)
        sites = sorted(set.union(*(supports[p] for p in subtree_pages(node))))
        site_vertices = [ref_vertex(tri, index[s]) for s in sites]
        bank = joint_bank(tri, poles, site_vertices)
        frames = [bank[v] for v in site_vertices]
        new = occurrence_split(tri, (), axis[0], face_frames=frames)
        first, second = (axis[0], new), (axis[1], new)
        if isinstance(node, int):
            axes[node] = first
            return 2*len(sites)
        return 2*len(sites) + prepare(node[0], first) + prepare(node[1], second)

    size = seed_size + prepare(tree, archive)
    assert tri.size() == size
    previous = None
    for i, address in enumerate(word):
        fixed_anchor = 0 if i % 2 == 0 else d//2
        assert (0 < address < d//2) if i % 2 == 0 else (d//2 < address < d)
        live = add_gate(tri, tuple(ref_vertex(tri, ref) for ref in working),
                        [ref_vertex(tri, index[s]) for s in (fixed_anchor, address)])
        if previous is not None:
            archive_axis = axes[page_for_step[i-1]]
            add_gate(tri, tuple(ref_vertex(tri, ref) for ref in archive_axis),
                     [ref_vertex(tri, index[s]) for s in arcs[i-1]])
            assert tri.move20(previous[0].edge(*previous[1]))
        previous = live
    assert tri.move20(previous[0].edge(*previous[1]))
    assert tri.isSphere() and tri.size() == size + 2*len(arcs)

    iso = tri.randomiseLabelling(False)
    root = iso.simpImage(0), tuple(iso.facetPerm(0)[v] for v in range(4))
    quartets = Counter(tuple(sorted(t.vertex(i).index() for i in range(4)))
                       for t in tri.tetrahedra())
    singleton = [key for key, n in quartets.items() if n == 1]
    assert len(singleton) == seed_size
    # Recover the old cyclic graph independently by its simplicial seed links.
    old = set.union(*(set(key) for key in singleton))
    adj = Counter(e for key in singleton for e in combinations(key, 2))
    data = {v for v in old if sum(v in pair for pair in adj) == 5}
    first, second = (tri.tetrahedron(root[0]).vertex(v).index() for v in root[1][2:])
    order = [first, second]
    while len(order) < len(data):
        nxt, = (v for v in data if v not in order and tuple(sorted((v, order[-1]))) in adj)
        order.append(nxt)
    assert tuple(sorted((order[-1], first))) in adj and len(order) == d
    names = {vertex: i for i, vertex in enumerate(order)}
    recovered = set()
    for key, n in quartets.items():
        ends = set(key) & data
        if n > 1 and len(ends) == 2:
            assert n == 2
            recovered.add(tuple(sorted(names[v] for v in ends)))
    assert recovered == {tuple(sorted(arc)) for arc in arcs}
    neighbors = defaultdict(set)
    for a, b in recovered:
        neighbors[a].add(b)
        neighbors[b].add(a)
    endpoint = next(v for v in neighbors if len(neighbors[v]) == 1)
    path = [endpoint]
    while unseen := neighbors[path[-1]] - set(path):
        nxt, = unseen
        path.append(nxt)
    assert path in (word, word[::-1])
    return tri.size(), rooted_key(tri, *root), tri.isoSig()


def crossing(a, b):
    i, j = sorted(a)
    p, q = sorted(b)
    return i < p < j < q or p < i < q < j


def page_tree(pages):
    if len(pages) == 1:
        return pages[0]
    midpoint = len(pages) // 2
    return page_tree(pages[:midpoint]), page_tree(pages[midpoint:])


if __name__ == '__main__':
    for d, word, labels, tree in [
        (20, [1, 18, 7, 12, 5, 16], [0, 1, 0, 2, 0], (0, (1, 2))),
        (26, [3, 14, 11, 23, 9, 17, 1, 20], list(range(7)),
         (((0, 1), (2, 3)), (4, (5, 6)))),
    ]:
        size, _, _ = check(d, word, labels, tree)
        print(f'{d} sites, {len(set(labels))} archive pages, {len(labels)} transfers, '
              f'{size} final tetrahedra')
    counts = Counter()
    flags, tables = set(), set()
    for left, right in product(permutations(range(1, 5), 2), permutations(range(6, 10), 2)):
        word = [left[0], right[0], left[1], right[1]]
        pages = []
        labels = []
        for arc in zip(word, word[1:]):
            page = next((p for p in range(len(pages)) if all(not crossing(arc, old)
                         for old in pages[p])), len(pages))
            if page == len(pages):
                pages.append([])
            pages[page].append(arc)
            labels.append(page)
        size, flag, sig = check(10, word, labels, page_tree(list(range(len(pages)))))
        assert flag not in flags
        flags.add(flag)
        tables.add(sig)
        counts[len(pages), size] += 1
    assert sum(counts.values()) == 144
    print(f'All 144 four-address words round-tripped: {dict(sorted(counts.items()))}; '
          f'{len(flags)} flagged and {len(tables)} unflagged isomorphism types')
