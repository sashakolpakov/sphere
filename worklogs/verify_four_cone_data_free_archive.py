"""Native relative four-cone archive, including parallel parameter edges.

This checks a move template, not a census.  All old boundary face maps are
copied literally, including pairings between removed boundary faces.
"""
import json
from collections import defaultdict

from verify_interleaved_two_hub_reset import (
    R, attach, ed, occurrence_split, pick_edge, point,
)
from verify_material_chord_reset import cycle_join, named_edges, v_link_table
from verify_disjoint_material_chord_balls import bfs, cell_table, link_graph


def fan_regions(n, chords):
    """Return a disk with fresh INTERIOR chords, even at adjacent corners.

    Each face records its parameter vertices and its three opposite edge
    identities.  Endpoint pairs alone would conflate a chord and a rim edge.
    """
    regions = [[(i, ('b', i)) for i in range(n)]]
    for number, (a, b) in enumerate(chords):
        eligible = [j for j, region in enumerate(regions)
                    if a in [v for v, _ in region]
                    and b in [v for v, _ in region]]
        assert len(eligible) == 1
        region = regions.pop(eligible[0])
        ia, ib = [next(j for j, (v, _) in enumerate(region) if v == x)
                  for x in (a, b)]
        assert ia != ib
        for start, end in ((ia, ib), (ib, ia)):
            child = []
            j = start
            while j != end:
                child.append(region[j])
                j = (j+1) % len(region)
            child.append((region[end][0], ('c', number)))
            regions.append(child)
    faces = []
    for number, region in enumerate(regions):
        centre = n+number
        for j, (a, edge) in enumerate(region):
            b = region[(j+1) % len(region)][0]
            faces.append(((centre, a, b),
                          (edge, ('r', number, b), ('r', number, a))))
    assert len(faces) == n+2*len(chords)
    return faces


def free_fan(n, root=0):
    order = [(root+i) % n for i in range(n)]
    faces = []
    for j in range(1, n-1):
        tri = (order[0], order[j], order[j+1])
        edges = []
        for omitted in range(3):
            a, b = [tri[h] for h in range(3) if h != omitted]
            if (a+1) % n == b:
                edge = ('b', a)
            elif (b+1) % n == a:
                edge = ('b', b)
            else:
                edge = ('f', min(a, b), max(a, b))
            edges.append(edge)
        faces.append((tri, tuple(edges)))
    return faces


def four_cone_archive(t, u, w, radial_pairs, free_root=None):
    """Use w*Ddata,z*Ddata,z*Dfree,U*Dfree, with fresh z.

    radial_pairs specify distinct contour corner OCCURRENCES.  The return
    metadata contains DATA-edge refs and all fresh free-disk cells.
    """
    axis = ed(t, *pick_edge(t, point(t, *u), point(t, *w)))
    first = axis.embedding(0)
    i = first.simplex().index()
    uc = next(j for j in range(4) if point(t, i, j) == point(t, *u))
    wc = next(j for j in range(4) if point(t, i, j) == point(t, *w))
    a, b = [j for j in range(4) if j not in (uc, wc)]
    cycle = []
    while True:
        cycle.append((i, (uc, wc, a, b)))
        tet = t.tetrahedron(i)
        perm = tet.adjacentGluing(a)
        i = tet.adjacentTetrahedron(a).index()
        uc, wc, a, b = perm[uc], perm[wc], perm[b], perm[a]
        if i == cycle[0][0]:
            assert (uc, wc, a, b) == cycle[0][1]
            break
    n = len(cycle)
    assert n == axis.degree() and n >= 4
    removed = {old for old, _ in cycle}
    assert len(removed) == n

    def position(ref):
        edge_id = ed(t, *ref).index()
        hits = [j for j, (old, frame) in enumerate(cycle)
                if ed(t, old, frame[0], frame[2]).index() == edge_id]
        assert len(hits) == 1
        return hits[0]

    chords = [(position(a), position(b)) for a, b in radial_pairs]
    data = fan_regions(n, chords)
    free = free_fan(n, chords[0][0] if free_root is None else free_root)
    disks = [data, data, free, free]
    out = R.Triangulation3()
    survivors = {}
    for tet in t.tetrahedra():
        if tet.index() not in removed:
            survivors[tet.index()] = out.size()
            out.newTetrahedron()
    cells = {}
    for side, disk in enumerate(disks):
        for j in range(len(disk)):
            cells[side, j] = out.size()
            out.newTetrahedron()
    for left, right in ((0, 1), (2, 3)):
        for j in range(len(disks[left])):
            attach(out, (cells[left, j], 0), (cells[right, j], 0), range(4))

    occurrences = []
    for side, disk in enumerate(disks):
        occ = defaultdict(list)
        for j, (tri, edges) in enumerate(disk):
            for f, edge in enumerate(edges, 1):
                occ[edge].append((j, f))
        occurrences.append(occ)
        for edge, incident in occ.items():
            if edge[0] == 'b':
                assert len(incident) == 1
                continue
            assert len(incident) == 2
            (j, f), (k, g) = incident
            left, right = disk[j][0], disk[k][0]
            mapping = {0: 0, f: g}
            for h, vertex in enumerate(left, 1):
                if h != f:
                    mapping[h] = right.index(vertex)+1
            attach(out, (cells[side, j], f), (cells[side, k], g),
                   [mapping[h] for h in range(4)])
    # The z cones meet only on the actual disk z*C, not on either interior.
    for p in range(n):
        (j, f), = occurrences[1]['b', p]
        (k, g), = occurrences[2]['b', p]
        left, right = data[j][0], free[k][0]
        mapping = {0: 0, f: g}
        for h, vertex in enumerate(left, 1):
            if h != f:
                mapping[h] = right.index(vertex)+1
        attach(out, (cells[1, j], f), (cells[2, k], g),
               [mapping[h] for h in range(4)])
    boundary = {}
    for p, (old, frame) in enumerate(cycle):
        for old_pole, side in ((0, 3), (1, 0)):
            (j, f), = occurrences[side]['b', p]
            tri = disks[side][j][0]
            old_facet = frame[1-old_pole]
            mapping = {frame[old_pole]: 0, old_facet: f,
                       frame[2]: tri.index(p)+1,
                       frame[3]: tri.index((p+1) % n)+1}
            boundary[old, old_facet] = (cells[side, j], f, mapping)

    def mapped(old, facet):
        if old in survivors:
            return survivors[old], facet, dict(enumerate(range(4)))
        return boundary.get((old, facet))

    for tet in t.tetrahedra():
        old = tet.index()
        for facet in range(4):
            target = tet.adjacentTetrahedron(facet).index()
            perm = tet.adjacentGluing(facet)
            other_facet = perm[facet]
            if (old, facet) > (target, other_facet):
                continue
            left, right = mapped(old, facet), mapped(target, other_facet)
            if left is None:
                assert right is None
                continue
            assert right is not None
            i, f, am = left
            j, g, bm = right
            inv = {v: k for k, v in am.items()}
            attach(out, (i, f), (j, g), [bm[perm[inv[h]]] for h in range(4)])
    assert out.isValid() and out.isSphere()
    assert out.size() == t.size()-n+2*len(data)+2*len(free)
    refs = []
    for number, (a, b) in enumerate(chords):
        j, _ = occurrences[0]['c', number][0]
        tri = data[j][0]
        refs.append((cells[0, j], tri.index(a)+1, tri.index(b)+1))
    return out, dict(u=(cells[3, 0], 0), w=(cells[0, 0], 0),
                     z=(cells[1, 0], 0), data_edges=refs, survivors=survivors,
                     free_cells={cells[side, j] for side in (2, 3)
                                 for j in range(len(free))},
                     contour=n, data_triangles=len(data), free_triangles=len(free))


def visible(t, edge, u):
    uid = point(t, *u)
    return any(any(point(t, emb.simplex().index(), j) == uid for j in range(4))
               for emb in edge.embeddings())


def write_path(t, u, a, b, via=None):
    graph, table = link_graph(t, u)
    start, end = [ed(t, *ref).index() for ref in (a, b)]
    if via is None:
        path = bfs(graph, start, end)
    else:
        middle = ed(t, *via).index()
        left = bfs(graph, start, middle, {end})
        right = bfs(graph, middle, end, set(left[:-1]))
        assert right is not None
        path = left+right[1:]
    frames = []
    for j, (x, y) in enumerate(zip(path, path[1:])):
        i, f, c, coords, _ = table[frozenset((x, y))]
        a, b = (x, y) if j % 2 == 0 else (y, x)
        frames.append((i, f, (coords[a], coords[b], c)))
    w = occurrence_split(t, [], u, face_frames=frames)
    return w, len(frames)


def check():
    m = 8
    initial = cycle_join(m)
    u, v = (0, 0), (2*m, 1)
    reference = v_link_table(initial, v, 8*m)
    outputs = []
    # A two-edge path; its DATA chord has the same endpoint names as a
    # diagonal deliberately installed on the free side.
    t = R.Triangulation3(initial)
    ends = ((0, 0, 2), (4, 0, 2))
    w, s = write_path(t, u, *ends)
    t, info = four_cone_archive(t, u, w, [ends])
    assert t.size() == initial.size()+8*s
    chords = named_edges(t, (0, 2), (4, 2))
    assert len(chords) == 2 and sum(visible(t, e, u) for e in chords) == 1
    first = ed(t, *info['data_edges'][0])
    protected_cells = {e.simplex().index() for e in first.embeddings()}
    protected = cell_table(t, protected_cells)
    assert not visible(t, first, u)
    outputs.append(dict(tree_edges=s, chords=1, tetrahedra=t.size(),
                        equal_endpoints_distinct_physical_edges=True))
    # A second full-link route must preserve all earlier DATA cells and
    # their face maps.  The new backing z is opposite U across Dfree, so it
    # is not itself an available U-link direction.
    before = t.size()
    ends2 = ((2, 0, 2), (6, 0, 2))
    w, s2 = write_path(t, u, *ends2)
    t, second = four_cone_archive(t, u, w, [ends2])
    assert t.size() == before+8*s2
    assert cell_table(t, protected_cells) == protected
    assert v_link_table(t, v, 8*m) == reference
    source_ids = {point(t, 2*i, 2) for i in range(m)}
    data = [e for e in t.edges() if all(e.vertex(j).index() in source_ids
                                     for j in (0, 1)) and not visible(t, e, u)]
    assert len(data) == 2
    outputs.append(dict(tree_edges=s2, chords=1, tetrahedra=t.size(),
                        old_data_preserved=True, exact_data_decoder=True))
    # Four star leaves, two simultaneous noncrossing pairs.
    t = R.Triangulation3(initial)
    ports = [(2*j, 2, 1) for j in range(4)]
    w = occurrence_split(t, ports, u)
    pairs = [((0, 0, 2), (2, 0, 2)), ((4, 0, 2), (6, 0, 2))]
    t, batch = four_cone_archive(t, u, w, pairs)
    assert t.size() == initial.size()+8*4+4*2-4
    assert all(not visible(t, ed(t, *ref), u) for ref in batch['data_edges'])
    assert v_link_table(t, v, 8*m) == reference
    outputs.append(dict(tree_edges=4, chords=2, tetrahedra=t.size(),
                        data_triangles=batch['data_triangles'],
                        free_triangles=batch['free_triangles']))
    # Boundary-parallel DATA edge: select the actual adjacent A/k contour
    # corners, not their equal true names on another boundary occurrence.
    t = R.Triangulation3(initial)
    w, s = write_path(t, u, *ends)
    adjacent = ((0, 0, 2), (0, 0, 1))
    t, info = four_cone_archive(t, u, w, [adjacent])
    data_edge = ed(t, *info['data_edges'][0])
    assert not visible(t, data_edge, u)
    assert len(named_edges(t, (0, 2), (0, 1))) == 2
    assert v_link_table(t, v, 8*m) == reference
    outputs.append(dict(tree_edges=s, chords=1, tetrahedra=t.size(),
                        boundary_parallel_interior_edge=True))
    return dict(sphere=True, V_link_unchanged=True, fixtures=outputs)


if __name__ == '__main__':
    print(json.dumps(check(), indent=2))
