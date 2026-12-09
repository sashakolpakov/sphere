"""Read the material multigraph of shared contour writes from a Regina isoSig."""
from collections import Counter, defaultdict
import json

from verify_disjoint_material_chord_balls import link_graph
from verify_interleaved_two_hub_reset import R, occurrence_split, point
from verify_material_chord_reset import cycle_join, named_edges, v_link_table
from verify_unrooted_partition_receipts import cyclic_partition, frames_for_tree


def edge_word(edge):
    return [emb.simplex().vertex(emb.vertices()[2]).index() for emb in edge.embeddings()]


def eligible(t, axis, x, y):
    for edge in named_edges(t, *axis):
        word = edge_word(edge)
        if x in word and y in word:
            yield edge, word.index(x), word.index(y)


def index_cycles(t, size):
    for candidate in t.vertices():
        if candidate.degree() != 2*size:
            continue
        link = defaultdict(set)
        for emb in candidate.embeddings():
            tet = emb.simplex()
            others = [tet.vertex(j).index() for j in range(4) if j != emb.vertex()]
            for i, a in enumerate(others):
                link[a].update(others[:i] + others[i+1:])
        poles = {a for a in link if len(link[a]) == size}
        if len(poles) != 2 or len(link) != size+2:
            continue
        rim = set(link) - poles
        if any(len(link[a] & rim) != 2 for a in rim):
            continue
        order = [min(rim)]
        while len(order) < size:
            options = (rim & link[order[-1]]) - set(order)
            if not options:
                break
            order.append(min(options))
        if len(order) == size and order[0] in link[order[-1]]:
            yield order


def pair_key(a, b):
    return tuple(sorted((a, b)))


def decode(t, size):
    edges = Counter(pair_key(e.vertex(0).index(), e.vertex(1).index()) for e in t.edges())
    for order in index_cycles(t, size):
        positions = {v: i for i, v in enumerate(order)}
        counts = Counter({pair_key(positions[a], positions[b]): count
                          for (a, b), count in edges.items()
                          if a in positions and b in positions})
        counts.subtract(pair_key(i, (i+1) % size) for i in range(size))
        if all(count >= 0 for count in counts.values()):
            yield cyclic_partition(list(counts.elements()), size)


def prepare(t, u, desired_edges):
    graph, table = link_graph(t, u)
    centre = point(t, *u)
    by_name = {}
    for d in graph:
        ends = {t.edge(d).vertex(j).index() for j in (0, 1)}
        other, = ends - {centre}
        assert other not in by_name
        by_name[other] = d
    tree = defaultdict(set)
    for left, right in desired_edges:
        a, b = by_name[point(t, *left)], by_name[point(t, *right)]
        assert b in graph[a]
        tree[a].add(b)
        tree[b].add(a)
    frames = frames_for_tree(tree, next(iter(tree)), table)
    return occurrence_split(t, [], u, face_frames=frames)


def trial(star):
    m = 12
    t = cycle_join(m//2)
    u, h, v = (0, 0), (0, 1), (m, 1)
    sites = [(j, 2) for j in range(m)]
    original_index = v_link_table(t, v, t.size())
    if star:
        prep = [(h, site) for site in sites]
        pages = [[(0, 5), (1, 4), (2, 3), (6, 11), (7, 10), (8, 9)],
                 [(2, 9), (3, 8), (10, 11)]]
    else:
        prep = [(sites[i], sites[i+1]) for i in range(m-1)]
        pages = [[(0, 11), (1, 10), (2, 9), (3, 8), (4, 7), (5, 6)]]
    w = prepare(t, u, prep)
    axes = [(u, w), (h, w)] if star else [(u, w)]
    records = []
    for axis, page in zip(axes, pages):
        for a, b in page:
            left, right = point(t, *sites[a]), point(t, *sites[b])
            edge, i, j = next(eligible(t, axis, left, right))
            before = t.size()
            assert t.zeroTwoMove(edge, i, j)
            assert t.size() == before + 2
            records.append((a, b))
        if star and axis == axes[0]:
            twin, = named_edges(t, *axes[1])
            assert {point(t, *s) for s in sites} <= set(edge_word(twin))
            assert not list(eligible(t, axis, point(t, *sites[2]), point(t, *sites[9])))
    # Both boundary names of the last chord survive on its daughter.
    a, b = records[-1]
    edge, i, j = next(eligible(t, axes[-1], point(t, *sites[a]), point(t, *sites[b])))
    assert t.zeroTwoMove(edge, i, j)
    records.append((a, b))

    assert t.size() == 4*m + 2*len(prep) + 2*len(records)
    assert t.isValid() and t.isSphere()
    assert v_link_table(t, v, 4*m) == original_index
    anonymous = R.Triangulation3.fromIsoSig(t.isoSig())
    assert cyclic_partition(records, m) in decode(anonymous, m)
    return dict(tree='star' if star else 'rim path', tree_edges=len(prep),
                material_pairs=len(records), tetrahedra=t.size(),
                read_from_isosig=True, sphere=True)


def site_pole_trial():
    size = 12
    t = cycle_join(size//2)
    u, h, v = (0, 0), (0, 1), (size, 1)
    sites = [(j, 2) for j in range(size)]
    reference = v_link_table(t, v, t.size())
    records = [(0, 6), (2, 4), (8, 10)]
    for left, right in records:
        x, y = sites[left], sites[right]
        edge, i, j = next(eligible(t, (u, h), point(t, *x), point(t, *y)))
        assert t.zeroTwoMove(edge, i, j)
        if left == 0:
            # The newly written x-y edge is used both as the centre of a
            # star in the original input x's link and as a later pillow rail.
            axis, = named_edges(t, x, y)
            frames = []
            for emb in axis.embeddings():
                tet, local = emb.simplex(), emb.vertices()
                x_corner = next(j for j in range(4) if tet.vertex(j).index() == point(t, *x))
                y_corner = next(j for j in range(4) if tet.vertex(j).index() == point(t, *y))
                frames.append((tet.index(), local[3], (y_corner, local[2], x_corner)))
            assert len(frames) == 2
            occurrence_split(t, [], x, face_frames=frames)
            assert len(named_edges(t, x, y)) == 2
            axis, i, j = next(eligible(t, (x, y), point(t, *u), point(t, *h)))
            assert t.zeroTwoMove(axis, i, j)
            assert len(named_edges(t, x, y)) == 3
    assert t.isValid() and t.isSphere() and t.size() == 60
    assert v_link_table(t, v, 4*size) == reference
    anonymous = R.Triangulation3.fromIsoSig(t.isoSig())
    adj = {pair_key(e.vertex(0).index(), e.vertex(1).index()) for e in anonymous.edges()}
    for order in index_cycles(anonymous, size):
        for start in range(size):
            rotated = order[start:] + order[:start]
            pairs = [(a, b) for a in range(0, size, 4) for b in range(2, size, 4)
                     if pair_key(rotated[a], rotated[b]) in adj]
            if cyclic_partition(pairs, size) == cyclic_partition(records, size):
                return dict(tetrahedra=t.size(), material_pairs=len(pairs),
                            physical_copies_first_pair=3, read_from_isosig=True, sphere=True)
    raise AssertionError("indexed bipartite graph missing from unmarked triangulation")


if __name__ == '__main__':
    print(json.dumps([trial(False), trial(True), site_pole_trial()], indent=2))
