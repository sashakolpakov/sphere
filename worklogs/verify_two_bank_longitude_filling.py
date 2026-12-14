"""Slit a two-bank firing annulus and refill its torus with both clocks marked."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import pairwise, product
from random import Random

import verify_shaved_epoch_disks as shaved
from slit_boundary_tools import boundary, extract
from verify_earlier_time_packet_pointers import product_cells
from verify_folding_an_embedded_bigon import join_cone_sides
from verify_mirrored_ear_unlink import q, true_edges
from verify_paired_packet_suffix_disks import construct
from verify_repeated_radial_splices import R, bisect_map
from verify_retiring_shaved_guard_sites import faces, red_rank
from verify_synchronised_target_midpoints import (
    directions,
    join_banks,
    numerical_targets,
)


def one(roles, key):
    return shaved.reset.one(roles, key)


def notch(tri, edge, role_sets):
    for tet in tri.tetrahedra():
        tet.setDescription('')
    new, images, midpoint = bisect_map(tri, edge)
    for roles in role_sets:
        for name, values in roles.items():
            roles[name] = {images[v] for v in values}
    return new, midpoint


def replace_product(tri, roles, spatial, temporal, spent):
    """Retriangulate P*Q with a red chord joining the two ends of P."""
    a, b, c, d = spatial
    x, y = temporal[0], temporal[-1]
    assert len(temporal) >= 3
    region = product_cells(tri, spatial, temporal)
    box, _ = extract(tri, region, set())
    assert box.isBall()
    outside, kept = extract(tri, set(range(tri.size())) - region, set())
    exterior = {}
    for i in region:
        tet = tri.tetrahedron(i)
        for k in range(4):
            mate = tet.adjacentTetrahedron(k).index()
            if mate in kept:
                key = tuple(sorted(shaved.vertices(tet.triangle(k), 2)))
                assert key not in exterior
                exterior[key] = mate, tet.adjacentGluing(k)[k]
    rows = [[a, d, u, v] for u, v in pairwise(temporal)]
    if spent:
        rows.extend([v, *face] for v in (x, y) for face in ((a, b, c), (a, c, d)))
    else:
        rows.extend([x, y, u, v] for u, v in pairwise([*spatial, a]))
    cells = [outside.newTetrahedron() for _ in rows]
    slots = defaultdict(list)
    for i, row in enumerate(rows):
        for k in range(4):
            slots[tuple(sorted(row[:k] + row[k + 1:]))].append((i, k))
    for face, entries in slots.items():
        i, k = entries[0]
        if face in exterior:
            oi, h = exterior.pop(face)
            assert len(entries) == 1
            mate, other = kept[oi], shaved.vertices(tri.tetrahedron(oi), 3)
        else:
            (j, h), = entries[1:]
            mate, other = cells[j], rows[j]
        perm = R.Perm4(*(h if z == k else other.index(v) for z, v in enumerate(rows[i])))
        cells[i].join(k, mate, perm)
    assert not exterior and outside.isValid() and outside.isClosed()
    carry(tri, kept, roles, split=False)
    return outside


def carry(old, kept, roles, split):
    images = defaultdict(set)
    for i, cell in kept.items():
        for k, v in enumerate(shaved.vertices(old.tetrahedron(i), 3)):
            images[v].add(cell.vertex(k).index())
    assert split or all(len(vs) == 1 for vs in images.values())
    for key, values in roles.items():
        roles[key] = set.union(*(images[v] for v in values))


def prepare(order):
    tri, roles, guards, history = construct(order)
    for j, rec in enumerate(history):
        if 2 <= j < len(order) - 1:
            for spent in (False, True):
                spatial = [one(roles, 'belt_' + q(rt + k)) for rt in rec[:2] for k in (0, 2)]
                times = [one(roles, 'H'), *[one(roles, f'archived{i}') for i in range(len(order))],
                         one(roles, 't')]
                interval = times[j + 1:] if spent else times[:j + 1]
                tri = replace_product(tri, roles, spatial, interval, spent)
        for site, rt in enumerate(rec[:2]):
            a, b = [one(roles, 'belt_' + q(rt + k)) for k in (0, 2)]
            hub = one(roles, 'H')
            seed, = faces(tri, (hub, a, b))
            edge = tri.edge(shaved.base_edge(seed, hub))
            if 2 <= j < len(order) - 1:
                assert edge.degree() <= 12
            tri, mid = notch(tri, edge, [roles])
            if site == 1:
                roles[f'targetMid{j}'] = {mid}
    return tri, roles, guards, history


def outer_times(tri, bank):
    roles, guards, history = bank
    ends = [one(roles, 'belt_' + s) for s in guards[-3:-1]]
    spare, = true_edges(tri, *ends)
    ring = set(directions(spare))
    return [next(v for v in roles[f'archived{i}'] if v in ring) for i in range(len(history))]


def slit_firing(tri, banks, j):
    times = outer_times(tri, banks[0])
    before, current = times[j - 1:j + 1]
    edge, = true_edges(tri, before, current)
    mids = [one(n, f'targetMid{j}') for n, _, _ in banks]
    ring = directions(edge)
    prev = R.Triangulation3(tri)
    assert all(ring.count(v) == 1 for v in mids)
    assert tri.move02(edge, *(ring.index(v) for v in mids))
    for n, _, _ in banks:
        shaved.reset.transport(prev, tri, n)
    times = outer_times(tri, banks[0])
    before, current = times[j - 1:j + 1]
    rails = {e.index() for e in true_edges(tri, before, current)}
    assert len(rails) == 2
    triangle_table = defaultdict(list)
    for face in tri.triangles():
        triangle_table[tuple(sorted(shaved.vertices(face, 2)))].append(face)
    alternatives = []
    rim = set()
    for roles, _, history in banks:
        a, d = [one(roles, 'belt_' + q(history[j][k] + off)) for k, off in ((0, 0), (1, 2))]
        rim.update(e.index() for e in true_edges(tri, a, d))
        triples = ((a, d, before), (a, d, current), (a, before, current), (d, before, current))
        choices = product(*(triangle_table[tuple(sorted(vs))] for vs in triples))
        alternatives.append([fs for fs in choices if {shaved.base_edge(fs[2], a),
                                                       shaved.base_edge(fs[3], d)} == rails])
    assert len(rim) == 4
    for pieces in product(*alternatives):
        eight = [f for piece in pieces for f in piece]
        counts = Counter(f.edge(k).index() for f in eight for k in range(3))
        if max(counts.values()) != 2 or {i for i, n in counts.items() if n == 1} != rim:
            continue
        cut = {(em.simplex().index(), em.face()) for f in eight for em in f.embeddings()}
        assert len(cut) == 16
        ext, kept = extract(tri, set(range(tri.size())), cut)
        if not ext.isValid() or ext.countBoundaryComponents() != 1:
            continue
        torus = ext.boundaryComponent(0)
        if torus.eulerChar() == 0 and torus.isOrientable() and torus.countTriangles() == 16:
            for n, _, _ in banks:
                carry(tri, kept, n, split=True)
            return ext
    raise AssertionError('No embedded eight-face firing annulus')


def fill(ext, banks, j):
    """Cone the meridian-cut boundary sphere and pair the two four-triangle caps."""
    kept = {c.index(): c for c in ext.tetrahedra()}
    facets, edges, _ = boundary(ext, kept, defaultdict(lambda: ['corner'] * 4))
    assert len(facets) == 16
    red = set.union(*({one(n, 'belt_' + key) for key in g} for n, g, _ in banks))
    rim_pairs = {tuple(sorted(one(n, 'belt_' + q(h[j][k] + off)) for k, off in ((0, 0), (1, 2))))
                 for n, _, h in banks}
    rim_edges = Counter(tuple(sorted(shaved.vertices(e, 1))) for e in ext.edges()
                        if e.isBoundary() and set(shaved.vertices(e, 1)) <= red)
    assert rim_edges == Counter({pair: 2 for pair in rim_pairs})
    assert not any(f.isBoundary() and set(shaved.vertices(f, 2)) <= red for f in ext.triangles())
    ends = [one(n, 'belt_' + q(h[j][0])) for n, _, h in banks]
    poles = [p for p in banks[0][0][f'archived{j - 1}']
             if all(any(e.isBoundary() for e in true_edges(ext, p, a)) for a in ends)]
    assert len(poles) == 2
    transverse = [ends[0], poles[0], ends[1], poles[1]]
    slit = set()
    for a, b in pairwise([*transverse, transverse[0]]):
        edge, = [e for e in true_edges(ext, a, b) if e.isBoundary()]
        slit.add(edge.index())
    sphere = R.Triangulation2()
    tris = [sphere.newTriangle() for _ in facets]
    for ei, ((i, k, a), (h, l, b)) in edges.items():
        if ei not in slit:
            perm = [l if z == k else b[a.index(z)] for z in range(3)]
            tris[i].join(k, tris[h], R.Perm3(*perm))
    assert sphere.isValid() and sphere.isConnected()
    assert sphere.countBoundaryComponents() == 2 and sphere.eulerChar() == 0
    cap_edges = defaultdict(list)
    for ei in sorted(slit):
        for i, k, _ in edges[ei]:
            oi, _, local = facets[i]
            corners = [z for z in range(3) if z != k]
            labels = [kept[oi].vertex(local[z]).index() for z in corners]
            if (transverse.index(labels[1]) - transverse.index(labels[0])) % 4 == 3:
                corners.reverse()
            cap = sphere.newTriangle()
            tris.append(cap)
            tris[i].join(k, cap, R.Perm3(*(2 if z == k else corners.index(z) for z in range(3))))
            cap_edges[ei].append(cap.index())
    caps = [idx for pair in cap_edges.values() for idx in pair]
    for i in caps:
        for side in (0, 1):
            if tris[i].adjacentTriangle(side) is not None:
                continue
            vertex = tris[i].vertex(1 - side)
            (ii, opposite), = [(ii, 1 - k) for ii in caps if ii != i for k in (0, 1)
                                if tris[ii].vertex(k) == vertex and tris[ii].adjacentTriangle(1 - k) is None]
            perm = [0, 0, 2]
            perm[side], perm[1 - side] = opposite, 1 - opposite
            tris[i].join(side, tris[ii], R.Perm3(*perm))
    assert sphere.isValid() and sphere.isClosed() and sphere.eulerChar() == 2
    old = R.Triangulation3(ext)
    cones = [ext.newTetrahedron() for _ in tris]
    join_cone_sides(sphere, cones)
    for co, (oi, f, ids) in zip(cones, facets):
        co.join(3, kept[oi], R.Perm4(*ids, f))
    for l, r in cap_edges.values():
        cones[l].join(3, cones[r], R.Perm4())
    assert ext.isValid() and ext.isClosed() and len(cones) == 24
    for n, _, _ in banks:
        carry(old, kept, n, split=False)
        n[f'center{j}'] = {cones[0].vertex(3).index()}
        n[f'cap{j}'] = {cones[caps[0]].vertex(2).index()}


def independent_rims(tri, banks, red, indices):
    basis = {}

    def reduce_chain(chain):
        while chain and chain.bit_length() in basis:
            chain ^= basis[chain.bit_length()]
        return chain

    for face in tri.triangles():
        if set(shaved.vertices(face, 2)) <= red:
            vector = 0
            for k in range(3):
                vector ^= 1 << face.edge(k).index()
            vector = reduce_chain(vector)
            if vector:
                basis[vector.bit_length()] = vector
    for j in indices:
        for n, _, h in banks:
            a, d = [one(n, 'belt_' + q(h[j][k] + off)) for k, off in ((0, 0), (1, 2))]
            left, right = true_edges(tri, a, d)
            vector = reduce_chain((1 << left.index()) ^ (1 << right.index()))
            assert vector
            basis[vector.bit_length()] = vector


def check(orders, recognise):
    tri, banks = join_banks([prepare(order) for order in orders])
    n, g, h = banks[0]
    gap, = true_edges(tri, *[one(n, 'belt_' + s) for s in g[:2]])
    tri, _ = notch(tri, gap, [bank[0] for bank in banks])
    intervals = range(2, len(h) - 1)
    for j in intervals:
        tri = slit_firing(tri, banks, j)
        fill(tri, banks, j)
    red = set.union(*({one(n, 'belt_' + key) for key in g} for n, g, _ in banks))
    assert red_rank(tri, red) == 2 * len(intervals)
    independent_rims(tri, banks, red, intervals)
    times = outer_times(tri, banks[0])
    assert all(true_edges(tri, x, y) for x, y in pairwise(times))
    adjacency = defaultdict(set)
    for e in tri.edges():
        x, y = shaved.vertices(e, 1)
        adjacency[x].add(y)
        adjacency[y].add(x)
    targets = [numerical_targets(tri, bank) for bank in banks]
    marks = defaultdict(lambda: defaultdict(set))

    def mark(kind, x, y):
        assert y in adjacency[x]
        marks[kind][x].add(y)
        marks[kind][y].add(x)

    for j in intervals:
        center = one(banks[0][0], f'center{j}')
        assert center in adjacency[times[j - 1]]
        candidates = banks[0][0][f'archived{j}'] & adjacency[center]
        inside, = [z for z in candidates if all(adjacency[z] & n[f'receipt{j}'] for n, _, _ in banks)]
        assert inside != times[j]
        mark('clock-center', times[j], center)
        mark('center-inner', center, inside)
        for i, ((n, _, _), row) in enumerate(zip(banks, targets)):
            mid = one(n, f'targetMid{j}')
            w, = adjacency[mid] & n[f'receipt{j}']
            tip, = adjacency[w] & set(row)
            mark(('inner-receipt', i), inside, w)
            mark(('receipt-tip', i), w, tip)
    # Read each position using just the oriented rails and the fixed palette.
    for i, (row, order) in enumerate(zip(targets, orders)):
        decoded = []
        for j in intervals:
            vertex = times[j]
            for kind in ('clock-center', 'center-inner', ('inner-receipt', i), ('receipt-tip', i)):
                vertex, = marks[kind][vertex]
            decoded.append(row.index(vertex))
        assert decoded == [order[j] for j in intervals]
    assert tri.isClosed() and tri.isValid() and tri.isOrientable()
    if recognise:
        sm = R.Triangulation3(tri)
        sm.simplify()
        assert sm.isSphere()
    print(f'{len(intervals)} inverse fillings of 24 tetrahedra each, recovered both ordered '
          f'bank subsequences, red rank {2 * len(intervals)}, {tri.size()} ambient tetrahedra.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--width', type=int, default=5)
    parser.add_argument('--seeds', type=int, nargs=2, default=[3, 11])
    parser.add_argument('--recognise', action='store_true')
    args = parser.parse_args()
    if args.width < 4:
        parser.error('width must be at least four')
    permutations = []
    for key in args.seeds:
        perm = list(range(args.width))
        Random(key).shuffle(perm)
        permutations.append(perm)
    check(permutations, args.recognise)
